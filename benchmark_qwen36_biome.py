"""20-Task Benchmark: Qwen3.6-35B IQ3_XS (13.48 GB) vs Biome-160 (8.89 GB, 100% VRAM) vs Biome-160 + Top-6."""

import json
import subprocess
import time
import urllib.request

from benchmark_20 import TASKS

LLAMA_SERVER = r"C:\model_lab\llama_cpp\llama-server.exe"
PORT = 8099
BASE_URL = f"http://127.0.0.1:{PORT}"

MODELS = [
    {
        "name": "VuralAI IQ3_XS (13.48 GB, Hybrid)",
        "path": r"C:\model_lab\qwen36_35b_iq3xs.gguf",
        "extra": ["-ot", r"blk\.(2[0-9]|3[0-9])\.ffn_.*_exps\.=CPU", "--override-kv", "qwen35moe.nextn_predict_layers=int:0"],
    },
    {
        "name": "Biome-160 IQ3_XS (8.89 GB, 100% VRAM)",
        "path": r"C:\model_lab\qwen36_35b_biome160_iq3xs.gguf",
        "extra": ["--override-kv", "qwen35moe.nextn_predict_layers=int:0"],
    },
    {
        "name": "Biome-160 + Ari Kovani Top-6 (100% VRAM)",
        "path": r"C:\model_lab\qwen36_35b_biome160_iq3xs.gguf",
        "extra": ["--override-kv", "qwen35moe.nextn_predict_layers=int:0,qwen35moe.expert_used_count=int:6"],
    },
]


def wait_for_server(timeout_s: int = 120) -> float:
    t0 = time.time()
    while time.time() - t0 < timeout_s:
        try:
            with urllib.request.urlopen(f"{BASE_URL}/health", timeout=2) as resp:
                if resp.status == 200:
                    return round(time.time() - t0, 2)
        except Exception:
            time.sleep(0.3)
    raise RuntimeError("llama-server failed to start")


def run_completion(prompt: str) -> dict:
    payload = json.dumps(
        {
            "prompt": prompt,
            "n_predict": 160,
            "temperature": 0.2,
            "top_k": 40,
            "top_p": 0.95,
            "min_p": 0.05,
            "cache_prompt": False,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        f"{BASE_URL}/completion",
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    timings = data.get("timings", {})
    return {
        "prompt_tps": round(timings.get("prompt_per_second", 0.0), 2),
        "eval_tps": round(timings.get("predicted_per_second", 0.0), 2),
        "eval_n": timings.get("predicted_n", 0),
        "content": data.get("content", "").strip(),
    }


def main() -> None:
    all_results = {}
    load_times = {}

    for m in MODELS:
        print(f"\n>>> Starting server for: {m['name']}", flush=True)
        cmd = [
            LLAMA_SERVER, "-m", m["path"], "-ngl", "99", "--load-mode", "none",
            "-c", "2048", "-t", "16", "-ctk", "q8_0", "-ctv", "q8_0",
            "--host", "127.0.0.1", "--port", str(PORT), *m["extra"],
        ]
        proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            load_s = wait_for_server()
            load_times[m["name"]] = load_s
            print(f"    Loaded in {load_s}s", flush=True)
            rows = []
            for title, prompt in TASKS:
                r = run_completion(prompt)
                rows.append((title, r))
                print(f"    {title:<24} | PP: {r['prompt_tps']:>6.2f} t/s | TG: {r['eval_tps']:>5.2f} t/s", flush=True)
            all_results[m["name"]] = rows
        finally:
            proc.terminate()
            proc.wait(timeout=10)
            time.sleep(2)

    m1, m2, m3 = [m["name"] for m in MODELS]
    r1, r2, r3 = all_results[m1], all_results[m2], all_results[m3]

    lines = [
        "# Qwen3.6-35B Biome-160 (100% VRAM) 20-Task Benchmark\n",
        f"- **{m1} Load:** `{load_times[m1]}s`",
        f"- **{m2} Load:** `{load_times[m2]}s`",
        f"- **{m3} Load:** `{load_times[m3]}s`\n",
        "| # | Task | IQ3_XS Gen (t/s) | Biome-160 Gen (t/s) | Speedup | Biome-160+Top6 Gen (t/s) | Speedup |",
        "| :--- | :--- | ---: | ---: | ---: | ---: | ---: |",
    ]
    s1 = s2 = s3 = p1 = p2 = p3 = 0.0
    for idx, ((t, a), (_, b), (_, c)) in enumerate(zip(r1, r2, r3), 1):
        s1 += a["eval_tps"]; s2 += b["eval_tps"]; s3 += c["eval_tps"]
        p1 += a["prompt_tps"]; p2 += b["prompt_tps"]; p3 += c["prompt_tps"]
        sp2 = round(b["eval_tps"] / a["eval_tps"], 2) if a["eval_tps"] else 0
        sp3 = round(c["eval_tps"] / a["eval_tps"], 2) if a["eval_tps"] else 0
        lines.append(f"| {idx} | {t} | {a['eval_tps']:.2f} | **{b['eval_tps']:.2f}** | **{sp2:.2f}x** | **{c['eval_tps']:.2f}** | **{sp3:.2f}x** |")

    n = len(TASKS)
    lines.append(
        f"| **AVG** | **20-Task Average** | **{s1/n:.2f}** | **{s2/n:.2f}** | **{s2/s1:.2f}x** | **{s3/n:.2f}** | **{s3/s1:.2f}x** |"
    )
    lines.append(f"\n**Prompt Average:** IQ3_XS=`{p1/n:.2f} t/s` | Biome-160=`{p2/n:.2f} t/s` | Biome-160+Top6=`{p3/n:.2f} t/s`\n")

    lines.append("\n## Kalite Ornekleri (Ilk 5 + Mantik + Turkce)\n")
    for idx in (0, 1, 6, 14, 15, 16):
        t, a = r1[idx]
        _, b = r2[idx]
        _, c = r3[idx]
        lines.append(f"### {t}")
        lines.append(f"**IQ3_XS:**\n```\n{a['content'][:350]}\n```\n")
        lines.append(f"**Biome-160:**\n```\n{b['content'][:350]}\n```\n")
        lines.append(f"**Biome-160 + Top-6:**\n```\n{c['content'][:350]}\n```\n")

    out_path = r"C:\model_lab\benchmark_qwen36_biome_results.md"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"\nSaved {out_path}", flush=True)


if __name__ == "__main__":
    main()
