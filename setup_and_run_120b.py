"""One-Click Auto-Setup & Launcher for VuralAI 120B Biome (No Ollama Required)."""

import json
import os
import shutil
import subprocess
import sys
import urllib.request
import zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
RUNTIME_DIR = os.path.join(ROOT, "llama_cpp")
MODEL_DIR = os.path.join(ROOT, "gpt-oss-120b")

USE_BIOME80 = "--biome80" in sys.argv
MODEL_NAME = (
    "gpt-oss-120b-biome80-MXFP4.gguf"
    if USE_BIOME80
    else "gpt-oss-120b-biome48-MXFP4.gguf"
)
MODEL_URL = f"https://huggingface.co/vural6634/gpt-oss-120b-biome-hibernation/resolve/main/{MODEL_NAME}"


def find_llama_server() -> str | None:
    for c in [
        os.path.join(RUNTIME_DIR, "llama-server.exe"),
        shutil.which("llama-server.exe") or "",
        shutil.which("llama-server") or "",
    ]:
        if c and os.path.isfile(c):
            return c
    return None


def download_llama_cpp_cuda() -> str:
    os.makedirs(RUNTIME_DIR, exist_ok=True)
    print("[1/2] Downloading llama.cpp CUDA 12.4 runtime...")
    req = urllib.request.Request(
        "https://api.github.com/repos/ggml-org/llama.cpp/releases?per_page=5",
        headers={"User-Agent": "VuralAI-120B-Installer"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        releases = json.loads(resp.read().decode("utf-8"))
    target_rel = next(
        (r for r in releases if any("win-cuda-12.4-x64.zip" in a["name"] for a in r.get("assets", []))),
        None,
    )
    if not target_rel:
        raise RuntimeError("Windows CUDA 12.4 release not found")
    for asset in target_rel["assets"]:
        if "win-cuda-12.4-x64.zip" in asset["name"]:
            zpath = os.path.join(RUNTIME_DIR, asset["name"])
            subprocess.check_call(["curl.exe", "-L", "-C", "-", "-o", zpath, asset["browser_download_url"]])
            with zipfile.ZipFile(zpath, "r") as zf:
                zf.extractall(RUNTIME_DIR)
            os.remove(zpath)
    exe = find_llama_server()
    if not exe:
        raise RuntimeError("llama-server.exe not found after extraction")
    return exe


def ensure_model() -> str:
    dest = os.path.join(MODEL_DIR, MODEL_NAME)
    min_bytes = 35_000_000_000 if USE_BIOME80 else 20_000_000_000
    if os.path.isfile(dest) and os.path.getsize(dest) > min_bytes:
        return dest
    os.makedirs(MODEL_DIR, exist_ok=True)
    size_label = "37.69 GB" if USE_BIOME80 else "23.45 GB"
    print(f"[2/2] Downloading {MODEL_NAME} ({size_label}, resumable)...")
    subprocess.check_call(["curl.exe", "-L", "-C", "-", "-o", dest, MODEL_URL])
    return dest


def main() -> int:
    label = "Biome-80 (37.69 GB)" if USE_BIOME80 else "Biome-48 (23.45 GB)"
    print(f"=== VuralAI 120B Standalone Launcher [{label}] (No Ollama Required) ===")
    llama_bin = find_llama_server() or download_llama_cpp_cuda()
    gguf_path = ensure_model()
    print(f"Engine Binary : {llama_bin}")
    print(f"Model Weights : {gguf_path}")
    print("Starting OpenAI-compatible server & Web UI on http://127.0.0.1:8090 ...")
    cmd = [
        llama_bin, "-m", gguf_path, "--host", "127.0.0.1", "--port", "8090",
        "-ngl", "37", "-cmoe", "--moe-cache-fit",
        "-b", "1024", "-ub", "1024", "-ctk", "q8_0", "-ctv", "q8_0",
        "-fa", "on", "-c", "4096", "-t", "8",
    ]
    return subprocess.call(cmd)


if __name__ == "__main__":
    raise SystemExit(main())
