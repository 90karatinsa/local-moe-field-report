@echo off
rem q4g_build.bat (15 Ara 2026): Xolotl tqp-cpu2 (cd70655f) + Qwen4-35B-A3B geometrisi -> C:\llm\xolotl-q4g\build-win\strata.exe
set "VCVARS=C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat"
set "CUDA_PATH=C:\strata-build\cuda"
set "CUDAToolkit_ROOT=C:\strata-build\cuda"
set "CL=/Zc:preprocessor"
set "PATH=C:\strata-build\tools;C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\Common7\IDE\CommonExtensions\Microsoft\CMake\CMake\bin;%PATH%"
set "LOG=C:\llm\q4gwork\build.log"
if not exist C:\llm\q4gwork mkdir C:\llm\q4gwork
echo START %date% %time% >> %LOG%
if not exist C:\llm\xolotl-q4g\CMakeLists.txt (
  git -C C:\llm\xolotl-g1 worktree add --detach C:\llm\xolotl-q4g cd70655f >> %LOG% 2>&1
  if errorlevel 1 (echo WORKTREE_FAIL >> %LOG% & exit /b 1)
)
if not exist C:\llm\xolotl-q4g\third_party\llama.cpp\CMakeLists.txt (
  robocopy C:\llm\xolotl-g1\third_party\llama.cpp C:\llm\xolotl-q4g\third_party\llama.cpp /E /XD .git build build-win /NFL /NDL /NJH /NP >> %LOG% 2>&1
)
echo TREE_OK %time% >> %LOG%
call "%VCVARS%" >nul
set "PATH=%CUDA_PATH%\bin;%PATH%"
chcp 65001 >nul
cd /d C:\llm\xolotl-q4g
if not exist build-win\build.ninja (
  cmake -S . -B build-win -G Ninja -DCMAKE_BUILD_TYPE=Release -DSTRATA_ENABLE_CUDA=ON -DSTRATA_GGML_CUDA=ON -DSTRATA_MMQ_KQUANTS=ON -DCMAKE_CUDA_ARCHITECTURES=86 "-DCMAKE_CUDA_COMPILER=C:/strata-build/cuda/bin/nvcc.exe" -DSTRATA_GGML_DIR=C:/llm/xolotl-q4g/third_party/llama.cpp -DSTRATA_DSV41_FQ_OP=ON -DSTRATA_DSV41_HC_MIX=ON -DSTRATA_BUILD_TESTS=OFF -DSTRATA_GEOMETRY_PROFILE=C:/llm/xolotl-q4g/cmake/geometry/qwen4-35b-a3b.cmake >> %LOG% 2>&1
  if errorlevel 1 (echo CONFIGURE_FAIL %time% >> %LOG% & exit /b 1)
  echo CONFIGURE_OK %time% >> %LOG%
)
ninja -C build-win -k 0 -j 8 strata >> %LOG% 2>&1
if errorlevel 1 (echo BUILD_FAIL %time% >> %LOG% & exit /b 1)
echo BUILD_OK %time% >> %LOG%
