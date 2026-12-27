"""Bukalemun Biome-48 (23.45 GB) Kodlama & Turkce Hiz/Kalite Testi."""

import json
import subprocess
import time
import urllib.request

LLAMA_SERVER = r"C:\model_lab\llama_cpp\llama-server.exe"
PORT = 8098
BASE_URL = f"http://127.0.0.1:{PORT}"
MODEL_PATH = r"C:\model_lab\gpt-oss-120b\gpt-oss-120b-biome48-MXFP4.gguf"

TASKS = [
    ("01. Python FastAPI", "Python FastAPI ile /health ve /users/{id} GET endpointi yaz, kisa tut."),
    ("02. PostgreSQL Window", "PostgreSQL icin her musterinin son 3 siparisini ROW_NUMBER() ile getiren kisa SQL yaz."),
    ("07. Python Bug Fix", "Su Python kodundaki iki hatayi bul ve duzelt: def add_item(x, lst=[]): lst.append(x); return lst"),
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
    with urllib.request.urlopen(req, timeout=120) as resp:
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
        for name, prompt in TASKS:
            r = run_chat(prompt)
            rows.append((name, r))
            print(f"  {name}: prompt={r['prompt_tps']} t/s, gen={r['eval_tps']} t/s | {r['content'][:80].replace(chr(10), ' ')}", flush=True)
    finally:
        proc.terminate()
        proc.wait(timeout=15)

    lines = [f"# Bukalemun Biome-48 (23.45 GB) Sonuclari\n\n- **Load:** {load_s}s\n"]
    lines.append("| Task | Prompt (t/s) | Gen (t/s) |")
    lines.append("| :--- | ---: | ---: |")
    for name, r in rows:
        lines.append(f"| {name} | {r['prompt_tps']} | {r['eval_tps']} |")
    lines.append("\n## Ciktilar\n")
    for name, r in rows:
        lines.append(f"### {name}\n```\n{r['content']}\n```\n")
    with open(r"C:\model_lab\faz2_biome48_results.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("Saved C:\\model_lab\\faz2_biome48_results.md", flush=True)


if __name__ == "__main__":
    main()
