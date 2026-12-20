@echo off
rem Mistral 5 Nano Preview (NemoChonk 95B-A7B) MXFP4 on a llama.cpp build with PR #35028. One RTX 3090.
rem 18 Dec 2026 evening settings: -cmoe, 11700 MiB MoE expert cache, cpu-share 0.9, DirectIO, 14 threads, ub/b 6144.
rem Earlier flags: -ncmoe 28 -lm none -t 6
set LLAMA=C:\llm\llama-nemochonk\build\bin
set MODELS=C:\llm\modeller\nemochonk
set TEMPLATES=C:\llm\llama-nemochonk\models\templates
set CUDA_VISIBLE_DEVICES=0
set PATH=C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.8\bin;%PATH%
"%LLAMA%\llama-server.exe" -m "%MODELS%\NemoChonk-Nano-95B-A7B-Preview-MXFP4_MOE-00001-of-00002.gguf" --host 127.0.0.1 --port 8099 --metrics -cmoe --moe-cache-mib 11700 --moe-cache-cpu-share 0.9 -lm dio -t 14 -tb 14 -ub 6144 -b 6144 -c 131072 -np 1 --jinja --chat-template-file "%TEMPLATES%\mistralai-NemoChonk.jinja" --temp 1.0 --top-p 1.0 --min-p 0.005 --top-k 0
