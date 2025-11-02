@echo off
chcp 65001
echo 正在启动游戏...
python chess_gui.py
if errorlevel 1 (
    echo.
    echo 发生错误，请查看上方的错误信息
    pause
)

