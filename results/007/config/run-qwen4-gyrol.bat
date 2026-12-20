@echo off
title Strata qwen4-gyrol
cd /d "C:\llm\Strata\terminal"
"C:\llm\Strata\terminal\.venv\Scripts\python.exe" "C:\llm\Strata\terminal\serve\server.py" "--engine" "strata" "--config" "C:\llm\Strata\terminal\strata-qwen4-gyrol.json" "--port" "18099"
