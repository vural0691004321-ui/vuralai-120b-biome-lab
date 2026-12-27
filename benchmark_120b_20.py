"""20-Task Real Comparison: Original 120B MXFP4 (59.03 GB) vs Biome-80 + 7.5G Cache (37.69 GB)."""

import json
import subprocess
import time
import urllib.request

from benchmark_20 import TASKS

LLAMA_SERVER = r"C:\model_lab\llama_cpp\llama-server.exe"
PORT = 8096
BASE_URL = f"http://127.0.0.1:{PORT}"

MODELS = [
    {
        "name": "Original MXFP4 (59.03 GB)",
        "path": r"C:\model_lab\gpt-oss-120b\gpt-oss-120b-MXFP4.gguf",
        "extra": [],
    },
    {
        "name": "Biome-80 + 7.5G Cache (37.69 GB)",
        "path": r"C:\model_lab\gpt-oss-120b\gpt-oss-120b-biome80-MXFP4.gguf",
        "extra": ["-b", "1024", "-ub", "1024", "-ctk", "q8_0", "-ctv", "q8_0"],
    },
]


def wait_for_server(timeout_s: int = 180) -> float:
    t0 = time.time()
    while time.time() - t0 < timeout_s:
        try:
            with urllib.request.urlopen(f"{BASE_URL}/health", timeout=2) as resp:
                if resp.status == 200:
                    return round(time.time() - t0, 2)
        except Exception:
            time.sleep(0.5)
    raise RuntimeError("llama-server failed to start in time")


def run_chat(prompt: str) -> dict:
    payload = json.dumps(
        {
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 200,
            "temperature": 0.0,
            "cache_prompt": False,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        f"{BASE_URL}/v1/chat/completions",
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=240) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    timings = data.get("timings", {})
    msg = data["choices"][0]["message"]
    return {
        "prompt_tps": round(timings.get("prompt_per_second", 0.0), 2),
        "eval_tps": round(timings.get("predicted_per_second", 0.0), 2),
        "eval_n": timings.get("predicted_n", 0),
        "content": (msg.get("content") or "").strip(),
    }


def main() -> None:
    results = {}
    load_times = {}

    for m in MODELS:
        print(f"\n>>> Starting server for: {m['name']}", flush=True)
        cmd = [
            LLAMA_SERVER,
            "-m", m["path"],
            "--port", str(PORT),
            "-ngl", "37",
            "-cmoe",
            "--moe-cache-fit",
            "-fa", "on",
            "-c", "4096",
            "-t", "8",
            "--reasoning-budget", "0",
        ] + m["extra"]
        proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            load_s = wait_for_server()
            load_times[m["name"]] = load_s
            print(f"    Loaded in {load_s}s", flush=True)
            rows = []
            for idx, (name, prompt) in enumerate(TASKS, 1):
                res = run_chat(prompt)
                rows.append((name, res))
                print(
                    f"    [{idx:02d}/20] {name}: prompt={res['prompt_tps']} t/s | gen={res['eval_tps']} t/s",
                    flush=True,
                )
            results[m["name"]] = rows
        finally:
            proc.terminate()
            proc.wait(timeout=20)
            time.sleep(3)

    orig_name = MODELS[0]["name"]
    new_name = MODELS[1]["name"]
    orig_rows = results[orig_name]
    new_rows = results[new_name]

    lines = [
        "# 20-Task Real Benchmark: Original 120B MXFP4 vs Biome-80 + 7.5G Cache\n",
        f"- **{orig_name} Load Time:** `{load_times[orig_name]}s`",
        f"- **{new_name} Load Time:** `{load_times[new_name]}s`\n",
        "| # | Task | Orig Prompt (t/s) | New Prompt (t/s) | Prompt Speedup | Orig Gen (t/s) | New Gen (t/s) | Gen Speedup |",
        "| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]

    p_orig_sum = p_new_sum = g_orig_sum = g_new_sum = 0.0
    for i, ((tname, r1), (_, r2)) in enumerate(zip(orig_rows, new_rows), 1):
        p_sp = round(r2["prompt_tps"] / r1["prompt_tps"], 2) if r1["prompt_tps"] else 0
        g_sp = round(r2["eval_tps"] / r1["eval_tps"], 2) if r1["eval_tps"] else 0
        p_orig_sum += r1["prompt_tps"]
        p_new_sum += r2["prompt_tps"]
        g_orig_sum += r1["eval_tps"]
        g_new_sum += r2["eval_tps"]
        lines.append(
            f"| {i} | {tname} | {r1['prompt_tps']} | {r2['prompt_tps']} | **{p_sp}x** | {r1['eval_tps']} | {r2['eval_tps']} | **{g_sp}x** |"
        )

    n = len(TASKS)
    avg_p1, avg_p2 = round(p_orig_sum / n, 2), round(p_new_sum / n, 2)
    avg_g1, avg_g2 = round(g_orig_sum / n, 2), round(g_new_sum / n, 2)
    lines.append(
        f"| **AVG** | **20-Task Average** | **{avg_p1}** | **{avg_p2}** | **{round(avg_p2/avg_p1, 2)}x** | **{avg_g1}** | **{avg_g2}** | **{round(avg_g2/avg_g1, 2)}x** |"
    )

    lines.append("\n## 20 Gorev Yan Yana Cikti Kalitesi\n")
    for (tname, r1), (_, r2) in zip(orig_rows, new_rows):
        lines.append(f"### {tname}")
        lines.append(f"**Original (`{r1['eval_tps']} t/s`):**\n```\n{r1['content']}\n```\n")
        lines.append(f"**Biome-80 (`{r2['eval_tps']} t/s`):**\n```\n{r2['content']}\n```\n")

    out_path = r"C:\model_lab\benchmark_120b_20_results.md"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"\nSaved {out_path}", flush=True)


if __name__ == "__main__":
    main()
