#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试脚本 - 检查游戏是否能正常运行
Test script - Check if the game can run properly
"""

import sys
import os
import io

# 修复Windows控制台编码问题
if sys.platform == 'win32':
    try:
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')
    except:
        pass

def test_python_version():
    """测试Python版本"""
    print("=" * 50)
    print("检查Python版本...")
    print("Checking Python version...")
    version = sys.version_info
    print(f"Python版本: {version.major}.{version.minor}.{version.micro}")
    if version.major < 3 or (version.major == 3 and version.minor < 6):
        print("[错误] Python版本太低，需要3.6或更高版本")
        print("[Error] Python version too low, need 3.6 or higher")
        return False
    print("[OK] Python版本正确")
    print("[OK] Python version OK")
    return True

def test_tkinter():
    """测试Tkinter"""
    print("\n检查Tkinter模块...")
    print("Checking Tkinter module...")
    try:
        import tkinter as tk
        print("[OK] Tkinter模块可用")
        print("[OK] Tkinter module available")
        
        # 测试是否能创建窗口
        root = tk.Tk()
        root.withdraw()  # 隐藏测试窗口
        root.destroy()
        print("[OK] Tkinter窗口创建成功")
        print("[OK] Tkinter window creation OK")
        return True
    except ImportError as e:
        print(f"[错误] Tkinter未安装: {e}")
        print(f"[Error] Tkinter not installed: {e}")
        print("\n安装方法:")
        print("Installation methods:")
        print("Windows: 重新安装Python，确保勾选Tkinter选项")
        print("Ubuntu/Debian: sudo apt-get install python3-tk")
        print("Mac: brew install python-tk")
        return False
    except Exception as e:
        print(f"[错误] Tkinter测试失败: {e}")
        print(f"[Error] Tkinter test failed: {e}")
        return False

def test_game_files():
    """测试游戏文件"""
    print("\n检查游戏文件...")
    print("Checking game files...")
    
    files = ['chinese_chess.py', 'chess_gui.py']
    all_ok = True
    
    for file in files:
        if os.path.exists(file):
            print(f"[OK] {file} 存在")
            print(f"[OK] {file} exists")
            # 尝试导入检查语法
            try:
                if file == 'chinese_chess.py':
                    import chinese_chess
                elif file == 'chess_gui.py':
                    # 不实际导入gui，因为会打开窗口
                    with open(file, 'r', encoding='utf-8') as f:
                        compile(f.read(), file, 'exec')
                    print(f"[OK] {file} 语法正确")
                    print(f"[OK] {file} syntax OK")
            except SyntaxError as e:
                print(f"[错误] {file} 语法错误: {e}")
                print(f"[Error] {file} syntax error: {e}")
                all_ok = False
            except Exception as e:
                print(f"[警告] {file} 导入时出现问题: {e}")
                print(f"[Warning] {file} issue on import: {e}")
        else:
            print(f"[错误] {file} 不存在")
            print(f"[Error] {file} not found")
            all_ok = False
    
    return all_ok

def test_game_import():
    """测试游戏模块导入"""
    print("\n测试游戏模块导入...")
    print("Testing game module import...")
    try:
        from chinese_chess import ChineseChess, Piece
        print("[OK] 游戏模块导入成功")
        print("[OK] Game module imported successfully")
        
        # 测试创建游戏实例
        game = ChineseChess()
        print("[OK] 游戏实例创建成功")
        print("[OK] Game instance created successfully")
        return True
    except Exception as e:
        print(f"[错误] 游戏模块导入失败: {e}")
        print(f"[Error] Game module import failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主测试函数"""
    print("\n" + "=" * 50)
    print("中国象棋游戏 - 环境检查")
    print("Chinese Chess Game - Environment Check")
    print("=" * 50)
    
    all_ok = True
    
    # 执行各项测试
    if not test_python_version():
        all_ok = False
    
    if not test_tkinter():
        all_ok = False
    
    if not test_game_files():
        all_ok = False
    
    if not test_game_import():
        all_ok = False
    
    print("\n" + "=" * 50)
    if all_ok:
        print("[OK] 所有检查通过！可以运行游戏")
        print("[OK] All checks passed! You can run the game")
        print("\n运行命令: python chess_gui.py")
        print("Run command: python chess_gui.py")
    else:
        print("[FAIL] 部分检查未通过，请解决上述问题后重试")
        print("[FAIL] Some checks failed, please fix the issues above")
    print("=" * 50)
    
    try:
        input("\n按回车键退出...\nPress Enter to exit...")
    except (EOFError, KeyboardInterrupt):
        pass

if __name__ == "__main__":
    main()

