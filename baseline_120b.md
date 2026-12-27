# Faz 0: 120B (gpt-oss-120b-MXFP4) Baseline Sonuçları

- **Tarih:** 2026-12-27
- **Donanım:** NVIDIA RTX 3060 (12 GB VRAM) + 32 GB RAM + AMD Ryzen 7 5700X (8 çekirdek / 16 iş parçacığı)
- **Model:** `C:\model_lab\gpt-oss-120b\gpt-oss-120b-MXFP4.gguf` (59.03 GB, MXFP4)
- **Mevcut Draft Model:** `C:\model_lab\gpt-oss-120b\eagle3-gpt-oss-120b-Q8_0.gguf` (0.79 GB)
- **Motor:** `llama-completion.exe` (`1.2.0-dev`, build 13718, commit `5595b906d`)

## Komut
```powershell
C:\model_lab\llama_cpp\llama-completion.exe `
  -m C:\model_lab\gpt-oss-120b\gpt-oss-120b-MXFP4.gguf `
  -ngl 37 -cmoe --moe-cache-fit -fa on -c 4096 -t 8 -n 64 -no-cnv `
  -p "Python ile hizli bir hello world yaz:"
```

## Ölçüm Sonuçları
- **Otomatik Seçilen MoE Cache:** `--moe-cache-mib 4907` (VRAM: 1607 MiB model + 288 MiB context + 3354 MiB compute + 4907 MiB MoE cache)
- **RAM Pinning:** `11833.59 / 58092.19 MiB` (kalan ~46.2 GB `mmap` üzerinden taşınıyor)
- **Load Time:** `5462.84 ms` (~5.46 s)
- **Prompt Eval:** `2.38 tokens/s` (`3774.08 ms` / 9 token)
- **Generation (Eval):** `3.30 tokens/s` (`19102.91 ms` / 63 token, `303.22 ms/token`)
