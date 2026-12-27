"""Faz 1: Yunus / Kis Uykusu — Goreve Ozel Dinamik Expert Hibernasyonu.

imatrix_120b.gguf icindeki katman bazli expert ateslenme sayilarini (counts)
kullanarak, her katmanda en aktif Top-K expert'i orijinal MXFP4 hassasiyetinde
korur; geri kalan soguk/olu expert'leri hibernasyona alarak GGUF'i kucultur.
Bellek dostu streaming yazim ile ~300 MB RAM kullanarak 31 GB GGUF uretir.
"""

import argparse
import re
import time
from pathlib import Path

import numpy as np
from gguf import GGUFReader, GGUFValueType, GGUFWriter


LAYER_RE = re.compile(r"^blk\.(\d+)\.(.+)$")
EXPERT_TENSOR_SUFFIXES = {
    "ffn_gate_exps.weight",
    "ffn_up_exps.weight",
    "ffn_down_exps.weight",
    "ffn_gate_exps.bias",
    "ffn_up_exps.bias",
    "ffn_down_exps.bias",
    "ffn_gate_inp.weight",
    "ffn_gate_inp.bias",
}


def load_active_expert_indices(imatrix_path: str, keep_k: int) -> dict[int, np.ndarray]:
    """Her katman icin en cok ateslenen Top-K expert indekslerini dondurur."""
    reader = GGUFReader(imatrix_path)
    indices: dict[int, np.ndarray] = {}
    for tensor in reader.tensors:
        m = re.match(r"^blk\.(\d+)\.ffn_gate_exps\.weight\.counts$", tensor.name)
        if not m:
            continue
        layer_idx = int(m.group(1))
        counts = tensor.data.reshape(-1)
        top_k = np.argsort(counts)[::-1][:keep_k]
        indices[layer_idx] = np.sort(top_k)
    return indices


def copy_metadata(reader: GGUFReader, writer: GGUFWriter, keep_k: int) -> None:
    """GGUF metadata alanlarini kopyalar ve expert_count degerini gunceller."""
    for key, field in reader.fields.items():
        if key.startswith("GGUF.") or key == "general.architecture":
            continue
        if key == "gpt-oss.expert_count":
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
    parser = argparse.ArgumentParser(description="Create Biome-Hibernated 120B GGUF")
    parser.add_argument("--src", default=r"C:\model_lab\gpt-oss-120b\gpt-oss-120b-MXFP4.gguf")
    parser.add_argument("--imatrix", default=r"C:\model_lab\imatrix_120b.gguf")
    parser.add_argument("--dst", default=r"C:\model_lab\gpt-oss-120b\gpt-oss-120b-biome64-MXFP4.gguf")
    parser.add_argument("--keep-experts", type=int, default=64)
    args = parser.parse_args()

    t0 = time.time()
    print(f"[1/4] Loading expert activation profile from {args.imatrix}...")
    keep_map = load_active_expert_indices(args.imatrix, args.keep_experts)
    print(f"      Loaded top-{args.keep_experts} indices for {len(keep_map)} layers.")

    print(f"[2/4] Reading source GGUF header: {args.src}...")
    reader = GGUFReader(args.src)
    writer = GGUFWriter(args.dst, arch="gpt-oss", use_temp_file=False)

    print("[3/4] Registering metadata and tensor descriptors (0-copy)...")
    copy_metadata(reader, writer, args.keep_experts)

    tensor_plan: list[tuple[object, np.ndarray | None]] = []
    for tensor in reader.tensors:
        m = LAYER_RE.match(tensor.name)
        if m and m.group(2) in EXPERT_TENSOR_SUFFIXES:
            keep_idx = keep_map[int(m.group(1))]
            new_byte_shape = (len(keep_idx),) + tensor.data.shape[1:]
            new_nbytes = int(np.prod(new_byte_shape)) * tensor.data.dtype.itemsize
            writer.add_tensor_info(
                tensor.name,
                new_byte_shape,
                tensor.data.dtype,
                new_nbytes,
                raw_dtype=tensor.tensor_type,
            )
            tensor_plan.append((tensor, keep_idx))
        else:
            writer.add_tensor_info(
                tensor.name,
                tensor.data.shape,
                tensor.data.dtype,
                tensor.data.nbytes,
                raw_dtype=tensor.tensor_type,
            )
            tensor_plan.append((tensor, None))

    print(f"[4/4] Streaming tensors to {args.dst}...")
    writer.write_header_to_file()
    writer.write_kv_data_to_file()
    writer.write_ti_data_to_file()

    fout = writer.fout[0]
    align = writer.data_alignment
    total = len(tensor_plan)
    for idx, (tensor, keep_idx) in enumerate(tensor_plan, 1):
        writer.write_padding(fout, fout.tell(), align)
        if keep_idx is not None:
            chunk = np.ascontiguousarray(tensor.data[keep_idx])
            chunk.tofile(fout)
            del chunk
        else:
            tensor.data.tofile(fout)
        if idx % 50 == 0 or idx == total:
            print(f"      Written {idx}/{total} tensors ({fout.tell() / (1024**3):.2f} GB)...")

    writer.close()
    out_gb = Path(args.dst).stat().st_size / (1024 ** 3)
    print(f"Done in {time.time() - t0:.1f}s! Output size: {out_gb:.2f} GB")


if __name__ == "__main__":
    main()
