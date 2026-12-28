"""20-Task Real Benchmark: gpt-oss-120b-biome48-MXFP4 (23.45 GB, Zero Disk Paging)."""

import json
import subprocess
import time
import urllib.request

from benchmark_20 import TASKS

LLAMA_SERVER = r"C:\model_lab\llama_cpp\llama-server.exe"
PORT = 8101
BASE_URL = f"http://127.0.0.1:{PORT}"
MODEL_PATH = r"C:\model_lab\gpt-oss-120b\gpt-oss-120b-biome48-MXFP4.gguf"


def wait_for_server(timeout_s: int = 180) -> float:
    t0 = time.time()
    while time.time() - t0 < timeout_s:
        try:
            with urllib.request.urlopen(f"{BASE_URL}/health", timeout=2) as resp:
                if resp.status == 200:
                    return round(time.time() - t0, 2)
        except Exception:
            time.sleep(0.5)
    raise RuntimeError("llama-server failed to start")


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
    with urllib.request.urlopen(req, timeout=180) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    timings = data.get("timings", {})
    msg = data["choices"][0]["message"]
    return {
        "prompt_tps": round(timings.get("prompt_per_second", 0.0), 2),
        "eval_tps": round(timings.get("predicted_per_second", 0.0), 2),
        "content": (msg.get("content") or "").strip(),
    }


def main() -> None:
    cmd = [
        LLAMA_SERVER, "-m", MODEL_PATH, "--port", str(PORT),
        "-ngl", "37", "-cmoe", "--moe-cache-fit",
        "-b", "1024", "-ub", "1024", "-ctk", "q8_0", "-ctv", "q8_0",
        "-fa", "on", "-c", "4096", "-t", "8", "--reasoning-budget", "0",
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    rows = []
    try:
        load_s = wait_for_server()
        print(f"Biome-48 (23.45 GB) Loaded in {load_s}s", flush=True)
        for idx, (name, prompt) in enumerate(TASKS, 1):
            r = run_chat(prompt)
            rows.append((name, r))
            print(f"  [{idx:02d}/20] {name}: PP={r['prompt_tps']} t/s | TG={r['eval_tps']} t/s", flush=True)
    finally:
        proc.terminate()
        proc.wait(timeout=15)

    lines = [
        "# 20-Task Real Benchmark: gpt-oss-120b Biome-48 (23.45 GB, Zero Disk Paging)\n",
        f"- **Load Time:** `{load_s}s`\n",
        "| # | Task | Prompt (t/s) | Gen (t/s) |",
        "| :--- | :--- | ---: | ---: |",
    ]
    p_sum = g_sum = 0.0
    for i, (name, r) in enumerate(rows, 1):
        p_sum += r["prompt_tps"]
        g_sum += r["eval_tps"]
        lines.append(f"| {i} | {name} | {r['prompt_tps']} | **{r['eval_tps']}** |")
    n = len(TASKS)
    lines.append(f"| **AVG** | **20-Task Average** | **{p_sum/n:.2f}** | **{g_sum/n:.2f}** |")
    lines.append("\n## 20 Gorev Cikti Kalitesi\n")
    for name, r in rows:
        lines.append(f"### {name} (`{r['eval_tps']} t/s`)\n```\n{r['content']}\n```\n")
    out_path = r"C:\model_lab\benchmark_120b_biome48_20_results.md"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Saved {out_path}", flush=True)


if __name__ == "__main__":
    main()
