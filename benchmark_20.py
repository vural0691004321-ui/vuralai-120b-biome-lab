"""20-Task Benchmark: Original Q4_K_M vs VuralAI Mod IQ3_XS Hybrid via llama-server."""

import json
import os
import subprocess
import time
import urllib.error
import urllib.request

LLAMA_SERVER = r"C:\model_lab\llama_cpp\llama-server.exe"
PORT = 8091
BASE_URL = f"http://127.0.0.1:{PORT}"

MODELS = [
    {
        "name": "Original Q4_K_M (20.23 GB)",
        "path": r"C:\model_lab\qwen36_35b_q4km_copy.gguf",
        "ot": r".ffn_.*_exps.=CPU",
        "extra": [],
    },
    {
        "name": "VuralAI Mod IQ3_XS Hybrid (13.48 GB)",
        "path": r"C:\model_lab\qwen36_35b_iq3xs.gguf",
        "ot": r"blk\.(2[0-9]|3[0-9])\.ffn_.*_exps\.=CPU",
        "extra": ["--override-kv", "qwen35moe.nextn_predict_layers=int:0"],
    },
]

TASKS = [
    ("01. Python FastAPI", "Python FastAPI ile /health ve /users/{id} GET endpointi yaz, kisa tut."),
    ("02. PostgreSQL Window", "PostgreSQL icin her musterinin son 3 siparisini ROW_NUMBER() ile getiren kisa SQL yaz."),
    ("03. TypeScript Generic", "TypeScript ile generic bir debounce(fn, delayMs) fonksiyonu yaz."),
    ("04. Rust Result", "Rust ile bir dosyayi okuyup satir sayisini Result<usize, std::io::Error> donduren kisa fonksiyon yaz."),
    ("05. C++ Move", "C++17 ile std::vector kullanarak iki sirali diziyi kopyalamadan birlestiren kisa bir fonksiyon yaz."),
    ("06. PowerShell Log", "PowerShell ile bir log dosyasinda 'ERROR' gecen son 10 satiri filtreleyen tek satirlik komut yaz."),
    ("07. Python Bug Fix", "Su Python kodundaki iki hatayi bul ve duzelt: def add_item(x, lst=[]): lst.append(x); return lst"),
    ("08. Code Refactor", "Ic ice 3 if blogu iceren bir kullanici dogrulama fonksiyonunu early-return ile temiz Python koduna cevir."),
    ("09. Algorithm", "Python ile tekrar eden elemanli sirali dizide hedefin ilk indeksini bulan O(log n) binary search yaz."),
    ("10. Regex", "Turkiye cep telefonu numaralarini (+90 5xx xxx xx xx veya 05xx) eslestiren kisa bir regex yaz ve acikla."),
    ("11. Pytest Unit Test", "Python'da divide(a, b) fonksiyonu icin normal ve ZeroDivisionError durumlarini test eden pytest kodu yaz."),
    ("12. JSON Extraction", "Su metinden ad, sehir ve yasi sadece gecerli JSON olarak cikar: 'Ahmet Yilmaz, 34 yasinda, Ankara ikametli.'"),
    ("13. System Design", "Yuksek trafikli bir API icin Redis tabanli Token Bucket rate limiter mimarisini 4 kisa maddede acikla."),
    ("14. Security Review", "Su SQL sorgusundaki guvenlik acigini acikla ve Python psycopg2 ile guvenli halini yaz: f'SELECT * FROM users WHERE name={u}'"),
    ("15. Logic Puzzle", "Bir ciftlikte tavuklar ve inekler var. Toplam 14 bas ve 40 ayak olduguna gore kac tavuk ve kac inek vardir?"),
    ("16. Probability", "Hilesiz iki zar atildiginda toplamlarinin 9 gelme olasiligi nedir? Kisa adimlarla hesapla."),
    ("17. Turkish Summary", "Asagidaki metni 3 kisa maddede ozetle: MoE modelleri her token icin yalnizca birkaç uzmani aktif ederek 35B parametreyi ~3B aktif hesaplamayla calistirir. Imatrix destekli 3-bit nicemleme ve hibrit VRAM+RAM paylasimi sayesinde 12 GB GPU'larda yuksek hiz ve dogruluk elde edilir."),
    ("18. Tech Translation", "Translate to clear Turkish: 'Quantization reduces memory bandwidth pressure by representing weights in lower bit-widths while preserving critical attention heads.'"),
    ("19. Edge Cases", "Bir e-ticaret sepet toplamini hesaplayan fonksiyon icin dikkat edilmesi gereken 5 kritik edge-case yaz."),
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
    raise RuntimeError("llama-server failed to become healthy in time")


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
        "prompt_n": timings.get("prompt_n", 0),
        "prompt_tps": round(timings.get("prompt_per_second", 0.0), 2),
        "eval_n": timings.get("predicted_n", 0),
        "eval_tps": round(timings.get("predicted_per_second", 0.0), 2),
        "stopped_eos": data.get("stopped_eos", False),
        "content": data.get("content", "").strip(),
    }


def main() -> int:
    all_results = {}
    load_times = {}

    for m in MODELS:
        print(f"\n>>> Starting server for: {m['name']}")
        cmd = [
            LLAMA_SERVER,
            "-m",
            m["path"],
            "-ngl",
            "99",
            "--load-mode",
            "none",
            "-ot",
            m["ot"],
            "-c",
            "2048",
            "-t",
            "16",
            "-ctk",
            "q8_0",
            "-ctv",
            "q8_0",
            "--host",
            "127.0.0.1",
            "--port",
            str(PORT),
            *m["extra"],
        ]
        proc = subprocess.Popen(
            cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
        try:
            load_s = wait_for_server(180)
            load_times[m["name"]] = load_s
            print(f"    Loaded in {load_s}s")
            results = []
            for title, prompt in TASKS:
                r = run_completion(prompt)
                results.append((title, r))
                print(
                    f"    {title:<24} | PP: {r['prompt_tps']:>6.2f} t/s | TG: {r['eval_tps']:>5.2f} t/s | Tokens: {r['eval_n']}"
                )
            all_results[m["name"]] = results
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proc.kill()
            time.sleep(2)

    m1 = MODELS[0]["name"]
    m2 = MODELS[1]["name"]
    r1 = all_results[m1]
    r2 = all_results[m2]

    lines = [
        "# 20-Task Benchmark: Original Q4_K_M vs VuralAI Mod IQ3_XS Hybrid\n",
        f"- **{m1} Load Time:** `{load_times[m1]}s`\n",
        f"- **{m2} Load Time:** `{load_times[m2]}s`\n\n",
        "| # | Task | Q4_K_M Prompt (t/s) | IQ3_XS Prompt (t/s) | Prompt Speedup | Q4_K_M Gen (t/s) | IQ3_XS Gen (t/s) | Gen Speedup |\n",
        "| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |\n",
    ]
    pp1_sum = pp2_sum = tg1_sum = tg2_sum = 0.0
    for idx, ((title, a), (_, b)) in enumerate(zip(r1, r2), 1):
        pp_sp = b["prompt_tps"] / a["prompt_tps"] if a["prompt_tps"] else 0.0
        tg_sp = b["eval_tps"] / a["eval_tps"] if a["eval_tps"] else 0.0
        pp1_sum += a["prompt_tps"]
        pp2_sum += b["prompt_tps"]
        tg1_sum += a["eval_tps"]
        tg2_sum += b["eval_tps"]
        lines.append(
            f"| {idx} | {title} | {a['prompt_tps']:.2f} | {b['prompt_tps']:.2f} | **{pp_sp:.2f}x** | {a['eval_tps']:.2f} | {b['eval_tps']:.2f} | **{tg_sp:.2f}x** |\n"
        )

    n = len(TASKS)
    lines.append(
        f"| **AVG** | **20-Task Average** | **{pp1_sum/n:.2f}** | **{pp2_sum/n:.2f}** | **{(pp2_sum/pp1_sum):.2f}x** | **{tg1_sum/n:.2f}** | **{tg2_sum/n:.2f}** | **{(tg2_sum/tg1_sum):.2f}x** |\n"
    )

    out_path = r"C:\model_lab\benchmark_20_results.md"
    with open(out_path, "w", encoding="utf-8") as f:
        f.writelines(lines)
    print(f"\nSaved full report to {out_path}")
    print(
        f"AVERAGE -> Q4_K_M: PP={pp1_sum/n:.2f} t/s, TG={tg1_sum/n:.2f} t/s | "
        f"IQ3_XS: PP={pp2_sum/n:.2f} t/s, TG={tg2_sum/n:.2f} t/s"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
