"""Faz 1 Kalite ve Hiz Kiyaslamasi: Original 59GB vs Biome-64 30.6GB."""

import json
import subprocess
import time
import urllib.request

LLAMA_SERVER = r"C:\model_lab\llama_cpp\llama-server.exe"
PORT = 8092
BASE_URL = f"http://127.0.0.1:{PORT}"

MODELS = [
    {
        "name": "Original MXFP4 (59.03 GB)",
        "path": r"C:\model_lab\gpt-oss-120b\gpt-oss-120b-MXFP4.gguf",
    },
    {
        "name": "Faz 1 Biome-64 (30.57 GB)",
        "path": r"C:\model_lab\gpt-oss-120b\gpt-oss-120b-biome64-MXFP4.gguf",
    },
]

TASKS = [
    ("01. Python FastAPI", "Python FastAPI ile /health ve /users/{id} GET endpointi yaz, kisa tut."),
    ("02. PostgreSQL Window", "PostgreSQL icin her musterinin son 3 siparisini ROW_NUMBER() ile getiren kisa SQL yaz."),
    ("07. Python Bug Fix", "Su Python kodundaki iki hatayi bul ve duzelt: def add_item(x, lst=[]): lst.append(x); return lst"),
    ("15. Logic Puzzle", "Bir ciftlikte tavuklar ve inekler var. Toplam 14 bas ve 40 ayak olduguna gore kac tavuk ve kac inek vardir?"),
    ("17. Turkish Summary", "Asagidaki metni 3 kisa maddede ozetle: MoE modelleri her token icin yalnizca birkac uzmani aktif ederek 120B parametreyi ~5B aktif hesaplamayla calistirir. Hibrit VRAM+RAM paylasimi sayesinde 12 GB GPU'larda calisabilir."),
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


def run_chat(prompt: str) -> dict:
    payload = json.dumps(
        {
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 180,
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
    content = (msg.get("content") or "").strip()
    reasoning = (msg.get("reasoning_content") or "").strip()
    return {
        "prompt_tps": round(timings.get("prompt_per_second", 0.0), 2),
        "eval_tps": round(timings.get("predicted_per_second", 0.0), 2),
        "eval_n": timings.get("predicted_n", 0),
        "content": content,
        "reasoning": reasoning[:200],
    }


def main() -> None:
    results = {}
    for m in MODELS:
        print(f"\n=== Testing: {m['name']} ===", flush=True)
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
        ]
        proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            load_s = wait_for_server()
            print(f"Loaded in {load_s}s", flush=True)
            rows = []
            for name, prompt in TASKS:
                res = run_chat(prompt)
                rows.append((name, res))
                print(f"  {name}: prompt={res['prompt_tps']} t/s, gen={res['eval_tps']} t/s | {res['content'][:80]}", flush=True)
            results[m["name"]] = {"load_s": load_s, "rows": rows}
        finally:
            proc.terminate()
            proc.wait(timeout=15)
            time.sleep(2)

    lines = ["# Faz 1 Kalite ve Hiz Kiyaslamasi: Original vs Biome-64\n"]
    orig_rows = results[MODELS[0]["name"]]["rows"]
    bio_rows = results[MODELS[1]["name"]]["rows"]
    lines.append(f"- **Original Load:** {results[MODELS[0]['name']]['load_s']}s")
    lines.append(f"- **Biome-64 Load:** {results[MODELS[1]['name']]['load_s']}s\n")
    lines.append("| Task | Orig Gen (t/s) | Biome-64 Gen (t/s) | Speedup |")
    lines.append("| :--- | ---: | ---: | ---: |")
    for (name, r1), (_, r2) in zip(orig_rows, bio_rows):
        sp = round(r2["eval_tps"] / r1["eval_tps"], 2) if r1["eval_tps"] else 0
        lines.append(f"| {name} | {r1['eval_tps']} | {r2['eval_tps']} | **{sp}x** |")

    lines.append("\n## Cikti Kalitesi Kiyaslamasi\n")
    for (name, r1), (_, r2) in zip(orig_rows, bio_rows):
        lines.append(f"### {name}")
        lines.append(f"**Original:**\n```\n{r1['content']}\n```\n")
        lines.append(f"**Biome-64:**\n```\n{r2['content']}\n```\n")

    with open(r"C:\model_lab\faz1_compare_results.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("\nSaved C:\\model_lab\\faz1_compare_results.md")


if __name__ == "__main__":
    main()
