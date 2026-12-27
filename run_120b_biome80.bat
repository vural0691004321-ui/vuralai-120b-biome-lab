@echo off
title VuralAI 120B Biome-80 (37.69 GB - Yuksek Muhakeme)
echo ============================================================
echo  VuralAI 120B (gpt-oss-120b-biome80-MXFP4) Baslatiliyor...
echo  API: http://127.0.0.1:8090/v1
echo  Web UI: http://127.0.0.1:8090
echo ============================================================
start "" http://127.0.0.1:8090
"C:\model_lab\llama_cpp\llama-server.exe" ^
  -m "C:\model_lab\gpt-oss-120b\gpt-oss-120b-biome80-MXFP4.gguf" ^
  --host 127.0.0.1 --port 8090 ^
  -ngl 37 -cmoe --moe-cache-fit ^
  -b 1024 -ub 1024 -ctk q8_0 -ctv q8_0 ^
  -fa on -c 4096 -t 8
pause
