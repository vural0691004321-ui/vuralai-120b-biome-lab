"""Qwen3.6-35B (qwen35moe) Biome Hibernation: 256 -> Top-K experts (100% 12GB VRAM fit)."""

import argparse
import re
import time
from pathlib import Path

import numpy as np
from gguf import GGUFReader, GGUFValueType, GGUFWriter


LAYER_RE = re.compile(r"^blk\.(\d+)\.(.+)$")


def load_active_expert_indices(imatrix_path: str, keep_k: int) -> dict[int, np.ndarray]:
    reader = GGUFReader(imatrix_path)
    indices: dict[int, np.ndarray] = {}
    for tensor in reader.tensors:
        m = re.match(r"^blk\.(\d+)\.ffn_gate_exps\.weight\.counts$", tensor.name)
        if not m:
            continue
        layer_idx = int(m.group(1))
        counts = tensor.data.reshape(-1)
        indices[layer_idx] = np.sort(np.argsort(counts)[::-1][:keep_k])
    return indices


def copy_metadata(reader: GGUFReader, writer: GGUFWriter, arch: str, keep_k: int) -> None:
    for key, field in reader.fields.items():
        if key.startswith("GGUF.") or key == "general.architecture":
            continue
        if key == f"{arch}.expert_count":
            writer.add_uint32(key, keep_k)
            continue
        vtype = field.types[0]
        sub_type = field.types[1] if len(field.types) > 1 else None
        val = field.contents()
        if vtype == GGUFValueType.ARRAY and sub_type is not None:
            writer.add_key_value(key, val, vtype, sub_type)
        else:
            writer.add_key_value(key, val, vtype)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", default=r"C:\model_lab\qwen36_35b_iq3xs.gguf")
    parser.add_argument("--imatrix", default=r"C:\model_lab\imatrix_qwen36_rich.gguf")
    parser.add_argument("--dst", default=r"C:\model_lab\qwen36_35b_biome160_iq3xs.gguf")
    parser.add_argument("--keep-experts", type=int, default=160)
    args = parser.parse_args()

    t0 = time.time()
    keep_map = load_active_expert_indices(args.imatrix, args.keep_experts)
    reader = GGUFReader(args.src)
    arch = "qwen35moe"
    writer = GGUFWriter(args.dst, arch=arch, use_temp_file=False)
    copy_metadata(reader, writer, arch, args.keep_experts)

    plan = []
    for tensor in reader.tensors:
        m = LAYER_RE.match(tensor.name)
        suffix = m.group(2) if m else ""
        if m and suffix in ("ffn_gate_exps.weight", "ffn_up_exps.weight", "ffn_down_exps.weight"):
            idx = keep_map.get(int(m.group(1)), np.arange(args.keep_experts))
            s = tensor.data.shape
            new_shape = (s[0], len(idx), s[2], s[3])
            nbytes = int(np.prod(new_shape)) * tensor.data.dtype.itemsize
            writer.add_tensor_info(tensor.name, new_shape, tensor.data.dtype, nbytes, raw_dtype=tensor.tensor_type)
            plan.append((tensor, 1, idx))
        elif m and suffix == "ffn_gate_inp.weight":
            idx = keep_map.get(int(m.group(1)), np.arange(args.keep_experts))
            s = tensor.data.shape
            new_shape = (s[0], s[1], len(idx), s[3])
            nbytes = int(np.prod(new_shape)) * tensor.data.dtype.itemsize
            writer.add_tensor_info(tensor.name, new_shape, tensor.data.dtype, nbytes, raw_dtype=tensor.tensor_type)
            plan.append((tensor, 2, idx))
        else:
            writer.add_tensor_info(tensor.name, tensor.data.shape, tensor.data.dtype, tensor.data.nbytes, raw_dtype=tensor.tensor_type)
            plan.append((tensor, None, None))

    writer.write_header_to_file()
    writer.write_kv_data_to_file()
    writer.write_ti_data_to_file()

    fout = writer.fout[0]
    align = writer.data_alignment
    for i, (tensor, axis, idx) in enumerate(plan, 1):
        writer.write_padding(fout, fout.tell(), align)
        if axis == 1:
            np.ascontiguousarray(tensor.data[:, idx, :, :]).tofile(fout)
        elif axis == 2:
            np.ascontiguousarray(tensor.data[:, :, idx, :]).tofile(fout)
        else:
            tensor.data.tofile(fout)
        if i % 100 == 0 or i == len(plan):
            print(f"  Written {i}/{len(plan)} ({fout.tell()/(1024**3):.2f} GB)", flush=True)

    writer.close()
    print(f"Done in {time.time() - t0:.1f}s! Size: {Path(args.dst).stat().st_size / (1024**3):.2f} GB")


if __name__ == "__main__":
    main()
