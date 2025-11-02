#!/bin/bash
# 中国象棋游戏启动脚本
# Chinese Chess Game Startup Script

echo "正在启动中国象棋游戏..."
echo "Starting Chinese Chess Game..."

python3 chess_gui.py

if [ $? -ne 0 ]; then
    echo ""
    echo "错误：无法运行游戏"
    echo "Error: Unable to run the game"
    echo "请确保已安装Python 3.6或更高版本"
    echo "Please make sure Python 3.6 or higher is installed"
    read -p "按回车键退出..."
fi

