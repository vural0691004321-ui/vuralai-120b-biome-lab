"""Faz 2: Ahtapot + Karinca Feromonu + EAGLE-3 Spekulatif Akis Testi (Biome-80)."""

import json
import subprocess
import time
import urllib.request

LLAMA_SERVER = r"C:\model_lab\llama_cpp\llama-server.exe"
PORT = 8094
BASE_URL = f"http://127.0.0.1:{PORT}"
MODEL_PATH = r"C:\model_lab\gpt-oss-120b\gpt-oss-120b-biome80-MXFP4.gguf"
DRAFT_PATH = r"C:\model_lab\gpt-oss-120b\eagle3-gpt-oss-120b-Q8_0.gguf"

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
    return {
        "prompt_tps": round(timings.get("prompt_per_second", 0.0), 2),
        "eval_tps": round(timings.get("predicted_per_second", 0.0), 2),
        "draft_n": timings.get("draft_n", 0),
        "draft_accepted": timings.get("draft_n_accepted", 0),
        "content": (msg.get("content") or "").strip(),
    }


def main() -> None:
    cmd = [
        LLAMA_SERVER,
        "-m", MODEL_PATH,
        "-md", DRAFT_PATH,
        "--spec-type", "draft-eagle3",
        "-ngld", "99",
        "--spec-draft-n-max", "5",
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
    rows = []
    try:
        load_s = wait_for_server()
        print(f"Faz 2 Biome-80 + EAGLE-3 Loaded in {load_s}s", flush=True)
        for name, prompt in TASKS:
            res = run_chat(prompt)
            rows.append((name, res))
            acc = f"{res['draft_accepted']}/{res['draft_n']}" if res["draft_n"] else "-"
            print(f"  {name}: prompt={res['prompt_tps']} t/s, gen={res['eval_tps']} t/s (accept={acc})", flush=True)
    finally:
        proc.terminate()
        proc.wait(timeout=15)

    lines = [f"# Faz 2: Biome-80 + EAGLE-3 + MoE Cache Sonuclari\n\n- **Load:** {load_s}s\n"]
    lines.append("| Task | Prompt (t/s) | Gen (t/s) | Draft Accept |")
    lines.append("| :--- | ---: | ---: | :---: |")
    for name, r in rows:
        acc = f"{r['draft_accepted']}/{r['draft_n']}" if r["draft_n"] else "-"
        lines.append(f"| {name} | {r['prompt_tps']} | {r['eval_tps']} | {acc} |")
    lines.append("\n## Ciktilar\n")
    for name, r in rows:
        lines.append(f"### {name}\n```\n{r['content']}\n```\n")
    with open(r"C:\model_lab\faz2_eagle3_results.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("Saved C:\\model_lab\\faz2_eagle3_results.md")


if __name__ == "__main__":
    main()
