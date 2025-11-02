@echo off
chcp 65001 >nul
echo ========================================
echo 中国象棋游戏 - 问题诊断工具
echo Chinese Chess Game - Diagnostic Tool
echo ========================================
echo.

echo 正在运行诊断测试...
echo Running diagnostic tests...
echo.

python test_game.py

if errorlevel 1 (
    echo.
    echo ========================================
    echo 诊断脚本运行失败
    echo Diagnostic script failed
    echo ========================================
    pause
)

