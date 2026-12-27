"""Ari Kovani (Top-3 Routing) + Kalite Kaybi Cozumu (Task 15 & 20) Testi."""

import json
import subprocess
import time
import urllib.request

LLAMA_SERVER = r"C:\model_lab\llama_cpp\llama-server.exe"
PORT = 8097
BASE_URL = f"http://127.0.0.1:{PORT}"
MODEL_PATH = r"C:\model_lab\gpt-oss-120b\gpt-oss-120b-biome80-MXFP4.gguf"

TASKS_TOP3 = [
    ("01. Python FastAPI", "Python FastAPI ile /health ve /users/{id} GET endpointi yaz, kisa tut."),
    ("02. PostgreSQL Window", "PostgreSQL icin her musterinin son 3 siparisini ROW_NUMBER() ile getiren kisa SQL yaz."),
    ("15. Logic Puzzle", "Bir ciftlikte tavuklar ve inekler var. Toplam 14 bas ve 40 ayak olduguna gore kac tavuk ve kac inek vardir?"),
    ("20. Docker Multi-Stage", "Python FastAPI uygulamasi icin kucuk boyutlu bir multi-stage Dockerfile ornegi yaz."),
]


def wait_for_server(timeout_s: int = 120) -> float:
    t0 = time.time()
    while time.time() - t0 < timeout_s:
        try:
            with urllib.request.urlopen(f"{BASE_URL}/health", timeout=2) as resp:
                if resp.status == 200:
                    return round(time.time() - t0, 2)
        except Exception:
            time.sleep(0.5)
    raise RuntimeError("llama-server failed to start")


def run_chat(prompt: str, max_tokens: int = 250) -> dict:
    payload = json.dumps(
        {
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens,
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


def run_suite(label: str, extra: list[str], tasks: list[tuple[str, str]], max_tokens: int = 200) -> list:
    print(f"\n=== {label} ===", flush=True)
    cmd = [
        LLAMA_SERVER, "-m", MODEL_PATH, "--port", str(PORT),
        "-ngl", "37", "-cmoe", "--moe-cache-fit",
        "-b", "1024", "-ub", "1024", "-ctk", "q8_0", "-ctv", "q8_0",
        "-fa", "on", "-c", "4096", "-t", "8",
    ] + extra
    proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    out = []
    try:
        load_s = wait_for_server()
        print(f"Loaded in {load_s}s", flush=True)
        for name, prompt in tasks:
            r = run_chat(prompt, max_tokens=max_tokens)
            out.append((name, r))
            print(f"  {name}: gen={r['eval_tps']} t/s | {r['content'][:90].replace(chr(10), ' ')}", flush=True)
    finally:
        proc.terminate()
        proc.wait(timeout=15)
        time.sleep(2)
    return out


def main() -> None:
    res_top3 = run_suite(
        "Exp A: Ari Kovani (Top-3 Experts, reasoning=0)",
        ["--override-kv", "gpt-oss.expert_used_count=int:3", "--reasoning-budget", "0"],
        TASKS_TOP3,
        max_tokens=200,
    )
    res_reason = run_suite(
        "Exp B: Biome-80 Top-4 (Reasoning Acik - Task 15 & 20 Fix)",
        [],
        TASKS_TOP3[2:],
        max_tokens=400,
    )
    lines = ["# Ari Kovani (Top-3) ve Kalite Cozumu Sonuclari\n"]
    lines.append("## Exp A: Ari Kovani (Top-3 Experts)\n")
    for name, r in res_top3:
        lines.append(f"### {name} (`{r['eval_tps']} t/s`)\n```\n{r['content']}\n```\n")
    lines.append("## Exp B: Biome-80 Top-4 (Reasoning Acik)\n")
    for name, r in res_reason:
        lines.append(f"### {name} (`{r['eval_tps']} t/s`)\n```\n{r['content']}\n```\n")
    with open(r"C:\model_lab\faz2_beehive_fix_results.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("\nSaved C:\\model_lab\\faz2_beehive_fix_results.md", flush=True)


if __name__ == "__main__":
    main()
