@echo off
chcp 65001 >nul
echo ========================================
echo 正在启动中国象棋游戏...
echo Starting Chinese Chess Game...
echo ========================================
echo.

REM 自动查找Python可执行文件
set PYTHON_CMD=
REM 首先尝试直接使用python命令
python --version >nul 2>&1
if not errorlevel 1 (
    set PYTHON_CMD=python
    goto :found_python
)

REM 尝试python3
python3 --version >nul 2>&1
if not errorlevel 1 (
    set PYTHON_CMD=python3
    goto :found_python
)

REM 尝试py启动器（Windows Python Launcher）
py --version >nul 2>&1
if not errorlevel 1 (
    set PYTHON_CMD=py
    goto :found_python
)

REM 尝试从注册表查找Python路径
for /f "tokens=*" %%i in ('reg query "HKLM\SOFTWARE\Python\PythonCore" /s /v "ExecutablePath" 2^>nul ^| findstr /i "ExecutablePath"') do (
    for /f "tokens=3" %%j in ("%%i") do (
        if exist "%%j" (
            set PYTHON_CMD=%%j
            goto :found_python
        )
    )
)

REM 尝试从环境变量PATH中查找
for %%P in (python.exe python3.exe py.exe) do (
    where %%P >nul 2>&1
    if not errorlevel 1 (
        for /f "delims=" %%I in ('where %%P') do (
            set PYTHON_CMD=%%I
            goto :found_python
        )
    )
)

REM 尝试常见安装路径
set COMMON_PATHS=^
"C:\Python39\python.exe"^
"C:\Python38\python.exe"^
"C:\Python37\python.exe"^
"C:\Python36\python.exe"^
"C:\Python310\python.exe"^
"C:\Python311\python.exe"^
"C:\Python312\python.exe"^
"C:\Program Files\Python39\python.exe"^
"C:\Program Files\Python38\python.exe"^
"C:\Program Files (x86)\Python39\python.exe"^
"C:\Program Files (x86)\Python38\python.exe"^
"C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python39\python.exe"^
"C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python38\python.exe"^
"C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python37\python.exe"

for %%P in (%COMMON_PATHS%) do (
    if exist %%P (
        set PYTHON_CMD=%%P
        goto :found_python
    )
)

REM 如果都没找到，显示错误
echo [错误] 未找到Python，请先安装Python 3.6或更高版本
echo [Error] Python not found. Please install Python 3.6 or higher
echo.
echo 下载地址：https://www.python.org/downloads/
echo Download: https://www.python.org/downloads/
echo.
echo 提示：安装时请勾选"Add Python to PATH"
echo Tip: Check "Add Python to PATH" during installation
pause
exit /b 1

:found_python
echo 找到Python: %PYTHON_CMD%
echo Found Python: %PYTHON_CMD%
echo 检查Python版本...
echo Checking Python version...
%PYTHON_CMD% --version
if errorlevel 1 (
    echo [错误] Python无法正常运行
    echo [Error] Python cannot run properly
    pause
    exit /b 1
)
echo.

REM 检查tkinter
echo 检查Tkinter模块...
echo Checking Tkinter module...
%PYTHON_CMD% -c "import tkinter" >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Tkinter模块
    echo [Error] Tkinter module not found
    echo 请重新安装Python并确保包含Tkinter
    echo Please reinstall Python with Tkinter support
    pause
    exit /b 1
)
echo [OK] Tkinter可用
echo [OK] Tkinter available
echo.

echo 检查游戏文件...
echo Checking game files...
if not exist "chess_gui.py" (
    echo [错误] 未找到 chess_gui.py 文件
    echo [Error] chess_gui.py not found
    pause
    exit /b 1
)

if not exist "chinese_chess.py" (
    echo [错误] 未找到 chinese_chess.py 文件
    echo [Error] chinese_chess.py not found
    pause
    exit /b 1
)

echo 所有检查通过，正在启动游戏...
echo All checks passed, starting game...
echo.

REM 运行游戏
%PYTHON_CMD% chess_gui.py
set exit_code=%errorlevel%

if %exit_code% neq 0 (
    echo.
    echo ========================================
    echo [错误] 游戏运行出错，错误代码：%exit_code%
    echo [Error] Game failed to run, error code: %exit_code%
    echo ========================================
    echo.
    echo 可能的原因：
    echo Possible reasons:
    echo 1. Python版本太低（需要3.6+）
    echo 2. Tkinter未正确安装
    echo 3. 文件编码问题
    echo 4. 其他运行时错误
    echo.
    echo 请查看上方的错误信息以获取更多详情
    echo.
    echo 请检查上述文件是否存在错误信息
    echo.
    pause
)
