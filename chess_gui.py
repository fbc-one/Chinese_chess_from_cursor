#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
中国象棋游戏GUI界面
Chinese Chess Game GUI
"""

import sys
import io

# 修复Windows控制台编码问题（如果从命令行启动）
if sys.platform == 'win32':
    try:
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')
    except:
        pass

import tkinter as tk
from tkinter import messagebox, ttk
from chinese_chess import ChineseChess, Piece
from typing import Optional, Tuple


class ChessGUI:
    """中国象棋GUI界面类"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("中国象棋 Chinese Chess")
        self.root.geometry("700x800")
        self.root.resizable(False, False)
        
        self.game = ChineseChess()
        # 棋盘边距（padding），确保棋子不贴边
        self.padding = 30
        # 棋盘实际大小（不包含边距）
        self.board_size = 540
        self.cell_size = self.board_size // 9
        # canvas总大小 = 棋盘 + 两边边距
        self.canvas_size = self.board_size + 2 * self.padding
        self.selected_pos = None
        self.valid_moves = []
        
        # 调试输出
        print("正在初始化游戏界面...")
        print("Initializing game interface...")
        
        self.setup_ui()
        print("界面设置完成，开始绘制...")
        print("UI setup complete, drawing...")
        self.draw_board()
        
        # 调试：检查棋子初始化
        red_count = 0
        black_count = 0
        for row in range(10):
            for col in range(9):
                piece = self.game.board[row][col]
                if piece:
                    if piece.color == 'red':
                        red_count += 1
                        print(f"红方棋子: {piece.name} @ ({row}, {col})")
                    else:
                        black_count += 1
        print(f"红方棋子总数: {red_count}, 黑方棋子总数: {black_count}")
        
        self.draw_pieces()
        
        # 在内容绘制完成后居中显示窗口
        self.root.update_idletasks()
        self.center_window()
        
        # 确保窗口显示在最前面
        self.root.lift()
        self.root.attributes('-topmost', True)
        self.root.after_idle(lambda: self.root.attributes('-topmost', False))
        
        print("绘制完成，窗口应该已显示")
        print("Drawing complete, window should be visible")
        
    def setup_ui(self):
        """设置UI界面"""
        # 主框架
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 顶部信息栏
        info_frame = tk.Frame(main_frame, bg='#f0f0f0')
        info_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.status_label = tk.Label(
            info_frame,
            text="红方回合 (Red's Turn)",
            font=('Arial', 14, 'bold'),
            bg='#f0f0f0',
            fg='#d32f2f'
        )
        self.status_label.pack(side=tk.LEFT)
        
        # 新游戏按钮
        new_game_btn = tk.Button(
            info_frame,
            text="新游戏",
            command=self.new_game,
            font=('Arial', 10),
            bg='#4caf50',
            fg='white',
            relief=tk.RAISED,
            padx=10,
            pady=5
        )
        new_game_btn.pack(side=tk.RIGHT)
        
        # 棋盘画布（居中显示）
        canvas_frame = tk.Frame(main_frame, bg='#fff')
        # 使用pack并居中，添加左右边距使其居中
        canvas_frame.pack(expand=True, fill=tk.BOTH)
        
        # 创建一个容器框架来实现真正的居中
        center_frame = tk.Frame(canvas_frame, bg='#fff')
        center_frame.pack(expand=True)
        
        self.canvas = tk.Canvas(
            center_frame,
            width=self.canvas_size,
            height=self.canvas_size,  # 标准棋盘高度
            bg='#f5e6d3',
            highlightthickness=2,
            highlightbackground='#8b4513'
        )
        # 居中显示canvas
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.on_canvas_click)
        
        # 底部提示栏
        hint_frame = tk.Frame(main_frame, bg='#f0f0f0')
        hint_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.hint_label = tk.Label(
            hint_frame,
            text="点击棋子选择，再点击目标位置移动",
            font=('Arial', 10),
            bg='#f0f0f0',
            fg='#666'
        )
        self.hint_label.pack()
    
    def center_window(self):
        """窗口居中显示"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
    def draw_board(self):
        """绘制棋盘"""
        self.canvas.delete("all")
        
        cell_size = self.cell_size
        padding = self.padding
        
        # 绘制横线（10条横线），加上边距偏移
        for i in range(10):
            y = padding + i * cell_size
            # 横线从左边距到右边距，只到第8列的交点（最后一列），不超出
            x_start = padding
            x_end = padding + 8 * cell_size  # 只到最后一列的交点，不超出
            self.canvas.create_line(
                x_start, y, x_end, y,
                fill='#000', width=2 if i in [0, 9] else 1
            )
        
        # 绘制竖线（只画9条竖线，对应9列）
        for i in range(9):
            x = padding + i * cell_size
            y_top = padding
            y_bottom_top = padding + 4 * cell_size
            y_bottom_bottom = padding + 9 * cell_size
            
            # 上半部分（0-4行）
            if i == 0 or i == 8:
                self.canvas.create_line(
                    x, y_top, x, y_bottom_top,
                    fill='#000', width=2
                )
            else:
                self.canvas.create_line(
                    x, y_top, x, y_bottom_top,
                    fill='#000', width=1
                )
            # 下半部分（5-9行）
            if i == 0 or i == 8:
                self.canvas.create_line(
                    x, padding + 5 * cell_size, x, y_bottom_bottom,
                    fill='#000', width=2
                )
            else:
                self.canvas.create_line(
                    x, padding + 5 * cell_size, x, y_bottom_bottom,
                    fill='#000', width=1
                )
        
        # 绘制九宫格斜线
        # 上方九宫格（从左上到右下，从左下到右上）
        self.canvas.create_line(
            padding + 3 * cell_size, padding,
            padding + 5 * cell_size, padding + 2 * cell_size,
            fill='#000', width=1
        )
        self.canvas.create_line(
            padding + 5 * cell_size, padding,
            padding + 3 * cell_size, padding + 2 * cell_size,
            fill='#000', width=1
        )
        
        # 下方九宫格（从左上到右下，从左下到右上）
        self.canvas.create_line(
            padding + 3 * cell_size, padding + 7 * cell_size,
            padding + 5 * cell_size, padding + 9 * cell_size,
            fill='#000', width=1
        )
        self.canvas.create_line(
            padding + 5 * cell_size, padding + 7 * cell_size,
            padding + 3 * cell_size, padding + 9 * cell_size,
            fill='#000', width=1
        )
        
        # 绘制楚河汉界文字（在河界位置）
        self.canvas.create_text(
            padding + self.board_size // 4,
            padding + 4.5 * cell_size,
            text="楚河",
            font=('Arial', 14, 'bold'),
            fill='#8b4513'
        )
        self.canvas.create_text(
            padding + 3 * self.board_size // 4,
            padding + 4.5 * cell_size,
            text="汉界",
            font=('Arial', 14, 'bold'),
            fill='#8b4513'
        )
        
        # 绘制河界横线（第5条横线，索引4）
        self.canvas.create_line(
            padding, padding + 5 * cell_size,
            padding + 8 * cell_size, padding + 5 * cell_size,
            fill='#000', width=2
        )
        
    def draw_pieces(self):
        """绘制棋子"""
        cell_size = self.cell_size
        padding = self.padding
        
        # 删除之前的棋子和标记（只删除这两个标签，不影响棋盘）
        self.canvas.delete("piece")
        self.canvas.delete("valid_move")
        
        for row in range(10):
            for col in range(9):
                piece = self.game.board[row][col]
                if piece:
                    # 棋子应该在线的交点上，加上边距偏移
                    x = padding + col * cell_size
                    y = padding + row * cell_size
                    
                    # 绘制棋子圆形背景
                    color = '#d32f2f' if piece.color == 'red' else '#212121'
                    outline_color = '#b71c1c' if piece.color == 'red' else '#000'
                    
                    radius = cell_size // 2 - 8
                    self.canvas.create_oval(
                        x - radius, y - radius,
                        x + radius, y + radius,
                        fill=color,
                        outline=outline_color,
                        width=2,
                        tags="piece"
                    )
                    
                    # 绘制棋子文字
                    text_color = '#fff'
                    self.canvas.create_text(
                        x, y,
                        text=piece.name,
                        font=('Arial', 16, 'bold'),
                        fill=text_color,
                        tags="piece"
                    )
                    
                    # 如果被选中，高亮显示
                    if self.selected_pos and self.selected_pos == (row, col):
                        self.canvas.create_oval(
                            x - radius - 3, y - radius - 3,
                            x + radius + 3, y + radius + 3,
                            outline='#ffeb3b',
                            width=3,
                            tags="piece"
                        )
        
        # 绘制合法走法标记
        for move in self.valid_moves:
            row, col = move
            # 标记也在交点上，加上边距偏移
            x = padding + col * cell_size
            y = padding + row * cell_size
            
            # 检查目标位置是否有棋子
            target = self.game.board[row][col]
            if target:
                # 有棋子，绘制红色圆圈表示可以吃
                radius = cell_size // 2 - 5
                self.canvas.create_oval(
                    x - radius, y - radius,
                    x + radius, y + radius,
                    outline='#f44336',
                    width=3,
                    tags="valid_move"
                )
            else:
                # 无棋子，绘制绿色圆点
                self.canvas.create_oval(
                    x - 5, y - 5,
                    x + 5, y + 5,
                    fill='#4caf50',
                    outline='#4caf50',
                    tags="valid_move"
                )
    
    def update_pieces_display(self):
        """只更新棋子显示，不重新绘制棋盘（提高性能）"""
        self.draw_pieces()
    
    def on_canvas_click(self, event):
        """处理棋盘点击事件"""
        if self.game.game_over:
            return
        
        # 将点击坐标转换为棋盘坐标（考虑边距）
        click_x = event.x - self.padding
        click_y = event.y - self.padding
        
        # 边界检查：只针对最右侧边界特殊处理
        # 棋盘有9列（索引0-8），最后一列的交点在 8 * cell_size
        max_col_x = 8 * self.cell_size
        
        # 如果点击超出有效范围，忽略（但给最右侧一些容差）
        if click_x < -self.cell_size/2 or click_x > max_col_x + self.cell_size/2:
            return
        if click_y < -self.cell_size/2 or click_y > 9 * self.cell_size + self.cell_size/2:
            return
        
        # 找到最近的交点
        col = round(click_x / self.cell_size)
        row = round(click_y / self.cell_size)
        
        # 严格限制在有效范围内（0-8列，0-9行）
        col = max(0, min(8, col))
        row = max(0, min(9, row))
        
        # 最终验证
        if not (0 <= row <= 9 and 0 <= col <= 8):
            return
        
        clicked_piece = self.game.board[row][col]
        
        # 如果已经选中了棋子
        if self.selected_pos:
            selected_row, selected_col = self.selected_pos
            selected_piece = self.game.board[selected_row][selected_col]
            
            # 如果点击的是目标位置
            if (row, col) in self.valid_moves:
                # 执行移动
                success = self.game.move_piece(
                    (selected_row, selected_col),
                    (row, col)
                )
                
                if success:
                    self.selected_pos = None
                    self.valid_moves = []
                    # 移动后更新显示
                    self.update_pieces_display()
                    
                    # 检查游戏结束
                    if self.game.game_over:
                        winner = "红方" if self.game.current_player == 'red' else "黑方"
                        messagebox.showinfo(
                            "游戏结束",
                            f"{winner}获胜！\n{winner} wins!"
                        )
                        self.new_game()
                    else:
                        # 更新状态标签（注意：current_player已经在move_piece中切换了）
                        player = "红方" if self.game.current_player == 'red' else "黑方"
                        player_en = "Red" if self.game.current_player == 'red' else "Black"
                        self.status_label.config(
                            text=f"{player}回合 ({player_en}'s Turn)",
                            fg='#d32f2f' if self.game.current_player == 'red' else '#212121'
                        )
                        
                        # 检查是否被将军
                        if self.game.is_in_check(self.game.current_player):
                            self.hint_label.config(
                                text="警告：你被将军了！(Warning: You are in check!)",
                                fg='#f44336'
                            )
                        else:
                            self.hint_label.config(
                                text="点击棋子选择，再点击目标位置移动",
                                fg='#666'
                            )
                else:
                    messagebox.showwarning("错误", "非法走法！")
            
            # 如果点击的是己方其他棋子，切换选择
            elif clicked_piece and clicked_piece.color == self.game.current_player:
                self.selected_pos = (row, col)
                self.valid_moves = self.game.get_valid_moves(clicked_piece)
                self.update_pieces_display()
            
            # 如果点击空白或对方棋子但不在合法走法中，取消选择
            else:
                self.selected_pos = None
                self.valid_moves = []
                self.update_pieces_display()
        
        # 如果还没有选中棋子
        else:
            # 如果点击的是己方棋子，选中它
            if clicked_piece and clicked_piece.color == self.game.current_player:
                self.selected_pos = (row, col)
                self.valid_moves = self.game.get_valid_moves(clicked_piece)
                self.update_pieces_display()
    
    def new_game(self):
        """开始新游戏"""
        self.game = ChineseChess()
        self.selected_pos = None
        self.valid_moves = []
        self.status_label.config(
            text="红方回合 (Red's Turn)",
            fg='#d32f2f'
        )
        self.hint_label.config(
            text="点击棋子选择，再点击目标位置移动",
            fg='#666'
        )
        self.draw_pieces()


def main():
    """主函数"""
    try:
        print("=" * 50)
        print("正在启动中国象棋游戏...")
        print("Starting Chinese Chess Game...")
        print("=" * 50)
        
        root = tk.Tk()
        print("窗口已创建 Window created")
        
        app = ChessGUI(root)
        print("游戏界面已初始化 Game interface initialized")
        
        # 确保窗口可见
        root.update()
        root.deiconify()
        root.focus_force()
        print("窗口应该已显示 Window should be visible now")
        print("=" * 50)
        
        root.mainloop()
        
    except Exception as e:
        print("=" * 50)
        print("游戏启动失败！Game startup failed!")
        print("=" * 50)
        print(f"错误信息 Error: {e}")
        import traceback
        traceback.print_exc()
        print("=" * 50)
        try:
            input("按回车键退出... Press Enter to exit...")
        except:
            pass


if __name__ == "__main__":
    main()

