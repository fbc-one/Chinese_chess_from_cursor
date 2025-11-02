#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
中国象棋游戏
Chinese Chess Game
"""

import tkinter as tk
from tkinter import messagebox
from typing import Optional, List, Tuple, Set


class Piece:
    """棋子类"""
    def __init__(self, name: str, color: str, position: Tuple[int, int]):
        self.name = name  # 棋子名称：将/帅、士、象、马、车、炮、兵/卒
        self.color = color  # 'red' 或 'black'
        self.position = position  # (row, col)
        
    def __repr__(self):
        return f"{self.color}_{self.name}@{self.position}"


class ChineseChess:
    """中国象棋游戏主类"""
    
    def __init__(self):
        self.board = [[None for _ in range(9)] for _ in range(10)]
        self.current_player = 'red'  # 'red' 先手
        self.selected_piece = None
        self.selected_pos = None
        self.game_over = False
        self.init_board()
        
    def init_board(self):
        """初始化棋盘"""
        # 红方（下方，row 7-9）
        # 黑方（上方，row 0-2）
        
        # 初始化红方
        self.board[9][0] = Piece('车', 'red', (9, 0))
        self.board[9][1] = Piece('马', 'red', (9, 1))
        self.board[9][2] = Piece('象', 'red', (9, 2))
        self.board[9][3] = Piece('士', 'red', (9, 3))
        self.board[9][4] = Piece('帅', 'red', (9, 4))
        self.board[9][5] = Piece('士', 'red', (9, 5))
        self.board[9][6] = Piece('象', 'red', (9, 6))
        self.board[9][7] = Piece('马', 'red', (9, 7))
        self.board[9][8] = Piece('车', 'red', (9, 8))
        self.board[7][1] = Piece('炮', 'red', (7, 1))
        self.board[7][7] = Piece('炮', 'red', (7, 7))
        self.board[6][0] = Piece('兵', 'red', (6, 0))
        self.board[6][2] = Piece('兵', 'red', (6, 2))
        self.board[6][4] = Piece('兵', 'red', (6, 4))
        self.board[6][6] = Piece('兵', 'red', (6, 6))
        self.board[6][8] = Piece('兵', 'red', (6, 8))
        
        # 初始化黑方
        self.board[0][0] = Piece('车', 'black', (0, 0))
        self.board[0][1] = Piece('马', 'black', (0, 1))
        self.board[0][2] = Piece('象', 'black', (0, 2))
        self.board[0][3] = Piece('士', 'black', (0, 3))
        self.board[0][4] = Piece('将', 'black', (0, 4))
        self.board[0][5] = Piece('士', 'black', (0, 5))
        self.board[0][6] = Piece('象', 'black', (0, 6))
        self.board[0][7] = Piece('马', 'black', (0, 7))
        self.board[0][8] = Piece('车', 'black', (0, 8))
        self.board[2][1] = Piece('炮', 'black', (2, 1))
        self.board[2][7] = Piece('炮', 'black', (2, 7))
        self.board[3][0] = Piece('卒', 'black', (3, 0))
        self.board[3][2] = Piece('卒', 'black', (3, 2))
        self.board[3][4] = Piece('卒', 'black', (3, 4))
        self.board[3][6] = Piece('卒', 'black', (3, 6))
        self.board[3][8] = Piece('卒', 'black', (3, 8))
        
    def get_valid_moves(self, piece: Piece) -> List[Tuple[int, int]]:
        """获取棋子的所有合法走法"""
        if not piece:
            return []
        
        # 确保piece的position和board中的位置一致
        if piece.position:
            row, col = piece.position
            # 验证位置是否有效
            if not (0 <= row <= 9 and 0 <= col <= 8):
                return []
            # 验证棋盘上的棋子确实是这个piece
            if self.board[row][col] != piece:
                return []
        else:
            return []
            
        row, col = piece.position
        valid_moves = []
        
        if piece.name == '帅' or piece.name == '将':
            valid_moves = self._get_king_moves(piece)
        elif piece.name == '士':
            valid_moves = self._get_advisor_moves(piece)
        elif piece.name == '象':
            valid_moves = self._get_elephant_moves(piece)
        elif piece.name == '马':
            valid_moves = self._get_horse_moves(piece)
        elif piece.name == '车':
            valid_moves = self._get_rook_moves(piece)
        elif piece.name == '炮':
            valid_moves = self._get_cannon_moves(piece)
        elif piece.name == '兵' or piece.name == '卒':
            valid_moves = self._get_pawn_moves(piece)
            
        # 过滤掉会让自己被将军的走法
        safe_moves = []
        for move in valid_moves:
            if self._is_safe_move(piece, move):
                safe_moves.append(move)
                
        return safe_moves
    
    def _get_king_moves(self, piece: Piece) -> List[Tuple[int, int]]:
        """将/帅的走法"""
        row, col = piece.position
        moves = []
        
        # 九宫格范围：红方在下方(7-9行，3-5列)，黑方在上方(0-2行，3-5列)
        if piece.color == 'red':
            palace_rows = [7, 8, 9]
            palace_cols = [3, 4, 5]
        else:
            palace_rows = [0, 1, 2]
            palace_cols = [3, 4, 5]
        
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]  # 上下左右
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if new_row in palace_rows and new_col in palace_cols:
                if self.board[new_row][new_col] is None or \
                   self.board[new_row][new_col].color != piece.color:
                    moves.append((new_row, new_col))
        
        # 将帅面对面（同列且中间无棋子）- 可以直接吃掉对方将/帅
        # 检查同一列上是否有对方的将/帅，且中间无棋子
        if piece.color == 'red':
            # 红方在下，向上检查黑将
            for r in range(row - 1, -1, -1):
                target = self.board[r][col]
                if target:
                    # 如果找到对方的将，且中间没有其他棋子阻挡，可以吃
                    if target.name == '将' and target.color == 'black':
                        moves.append((r, col))
                    # 如果找到任何棋子（不管是己方还是对方），都停止搜索
                    break
        else:  # black
            # 黑方在上，向下检查红帅
            for r in range(row + 1, 10):
                target = self.board[r][col]
                if target:
                    # 如果找到对方的帅，且中间没有其他棋子阻挡，可以吃
                    if target.name == '帅' and target.color == 'red':
                        moves.append((r, col))
                    # 如果找到任何棋子（不管是己方还是对方），都停止搜索
                    break
        
        return moves
    
    def _get_advisor_moves(self, piece: Piece) -> List[Tuple[int, int]]:
        """士的走法：斜着走，不能出九宫格"""
        row, col = piece.position
        moves = []
        
        if piece.color == 'red':
            palace_rows = [7, 8, 9]
            palace_cols = [3, 4, 5]
        else:
            palace_rows = [0, 1, 2]
            palace_cols = [3, 4, 5]
        
        directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]  # 四个斜方向
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if new_row in palace_rows and new_col in palace_cols:
                if self.board[new_row][new_col] is None or \
                   self.board[new_row][new_col].color != piece.color:
                    moves.append((new_row, new_col))
        
        return moves
    
    def _get_elephant_moves(self, piece: Piece) -> List[Tuple[int, int]]:
        """象的走法：田字，不能过河，塞象眼"""
        row, col = piece.position
        moves = []
        
        # 红方不能过河（row >= 5），黑方不能过河（row <= 4）
        if piece.color == 'red':
            max_row = 9
            min_row = 5
        else:
            max_row = 4
            min_row = 0
        
        directions = [(2, 2), (2, -2), (-2, 2), (-2, -2)]  # 四个田字方向
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if min_row <= new_row <= max_row and 0 <= new_col <= 8:
                # 检查塞象眼（中间位置是否有棋子）
                mid_row, mid_col = row + dr // 2, col + dc // 2
                if self.board[mid_row][mid_col] is None:
                    if self.board[new_row][new_col] is None or \
                       self.board[new_row][new_col].color != piece.color:
                        moves.append((new_row, new_col))
        
        return moves
    
    def _get_horse_moves(self, piece: Piece) -> List[Tuple[int, int]]:
        """马的走法：日字，蹩马腿"""
        row, col = piece.position
        moves = []
        
        # 马的8个方向：先横竖走一格，再斜走一格
        horse_moves = [
            (2, 1), (2, -1), (-2, 1), (-2, -1),  # 先竖后横
            (1, 2), (1, -2), (-1, 2), (-1, -2)   # 先横后竖
        ]
        block_positions = [
            (1, 0), (1, 0), (-1, 0), (-1, 0),    # 对应的蹩腿位置
            (0, 1), (0, -1), (0, 1), (0, -1)
        ]
        
        for i, (dr, dc) in enumerate(horse_moves):
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row <= 9 and 0 <= new_col <= 8:
                # 检查蹩马腿
                block_row, block_col = row + block_positions[i][0], col + block_positions[i][1]
                if self.board[block_row][block_col] is None:
                    if self.board[new_row][new_col] is None or \
                       self.board[new_row][new_col].color != piece.color:
                        moves.append((new_row, new_col))
        
        return moves
    
    def _get_rook_moves(self, piece: Piece) -> List[Tuple[int, int]]:
        """车的走法：横竖任意格，不能越子"""
        row, col = piece.position
        moves = []
        
        # 四个方向：上、下、左、右
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dr, dc in directions:
            for step in range(1, 10):
                new_row, new_col = row + dr * step, col + dc * step
                if not (0 <= new_row <= 9 and 0 <= new_col <= 8):
                    break
                
                target = self.board[new_row][new_col]
                if target is None:
                    moves.append((new_row, new_col))
                elif target.color != piece.color:
                    moves.append((new_row, new_col))
                    break
                else:
                    break
        
        return moves
    
    def _get_cannon_moves(self, piece: Piece) -> List[Tuple[int, int]]:
        """炮的走法：横竖任意格，吃子需要隔山打牛"""
        row, col = piece.position
        moves = []
        
        # 四个方向：上、下、左、右
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dr, dc in directions:
            found_piece = False
            for step in range(1, 10):
                new_row, new_col = row + dr * step, col + dc * step
                if not (0 <= new_row <= 9 and 0 <= new_col <= 8):
                    break
                
                target = self.board[new_row][new_col]
                if not found_piece:
                    if target is None:
                        moves.append((new_row, new_col))
                    else:
                        found_piece = True  # 找到了一个棋子，这是炮架
                else:
                    # 已经有炮架了，只能吃子
                    if target is None:
                        continue
                    elif target.color != piece.color:
                        moves.append((new_row, new_col))
                        break
                    else:
                        break
        
        return moves
    
    def _get_pawn_moves(self, piece: Piece) -> List[Tuple[int, int]]:
        """兵/卒的走法：过河前只能向前，过河后可以左右前"""
        row, col = piece.position
        moves = []
        
        if piece.color == 'red':
            # 红方在下，向前是向上（row减小）
            if row > 4:  # 未过河
                # 只能向前
                new_row = row - 1
                if self.board[new_row][col] is None or \
                   self.board[new_row][col].color != piece.color:
                    moves.append((new_row, col))
            else:  # 已过河
                # 可以向前、左、右
                directions = [(-1, 0), (0, -1), (0, 1)]
                for dr, dc in directions:
                    new_row, new_col = row + dr, col + dc
                    if 0 <= new_row <= 9 and 0 <= new_col <= 8:
                        if self.board[new_row][new_col] is None or \
                           self.board[new_row][new_col].color != piece.color:
                            moves.append((new_row, new_col))
        else:  # black
            # 黑方在上，向前是向下（row增大）
            if row < 5:  # 未过河
                # 只能向前
                new_row = row + 1
                if self.board[new_row][col] is None or \
                   self.board[new_row][col].color != piece.color:
                    moves.append((new_row, col))
            else:  # 已过河
                # 可以向前、左、右
                directions = [(1, 0), (0, -1), (0, 1)]
                for dr, dc in directions:
                    new_row, new_col = row + dr, col + dc
                    if 0 <= new_row <= 9 and 0 <= new_col <= 8:
                        if self.board[new_row][new_col] is None or \
                           self.board[new_row][new_col].color != piece.color:
                            moves.append((new_row, new_col))
        
        return moves
    
    def _is_safe_move(self, piece: Piece, move: Tuple[int, int]) -> bool:
        """检查走这步棋后，己方是否会被将军"""
        # 临时移动棋子
        old_row, old_col = piece.position
        new_row, new_col = move
        captured = self.board[new_row][new_col]
        
        # 执行临时移动
        self.board[old_row][old_col] = None
        self.board[new_row][new_col] = piece
        old_position = piece.position  # 保存原始位置
        piece.position = (new_row, new_col)
        
        # 检查是否被将军
        is_check = self.is_in_check(piece.color)
        
        # 恢复棋盘状态（必须完全恢复）
        self.board[old_row][old_col] = piece
        self.board[new_row][new_col] = captured
        piece.position = old_position  # 恢复原始位置
        if captured:
            captured.position = (new_row, new_col)
        
        return not is_check
    
    def is_in_check(self, color: str) -> bool:
        """检查指定颜色是否被将军"""
        # 找到将/帅的位置
        king_pos = None
        king_row = None
        king_col = None
        for row in range(10):
            for col in range(9):
                piece = self.board[row][col]
                if piece and piece.color == color:
                    if piece.name == '帅' or piece.name == '将':
                        king_pos = (row, col)
                        king_row = row
                        king_col = col
                        break
            if king_pos:
                break
        
        if not king_pos:
            return False
        
        # 检查将帅面对面（同列且中间无棋子）
        # 这是特殊的将军情况
        opponent_color = 'black' if color == 'red' else 'red'
        opponent_king_name = '将' if opponent_color == 'black' else '帅'
        
        # 向上或向下检查是否有对方将/帅在同一列且中间无棋子
        if color == 'red':
            # 红方在下，向上检查黑将
            for r in range(king_row - 1, -1, -1):
                target = self.board[r][king_col]
                if target:
                    if target.name == opponent_king_name and target.color == opponent_color:
                        # 将帅面对面，被将军
                        return True
                    # 中间有棋子阻挡，不算见面
                    break
        else:  # black
            # 黑方在上，向下检查红帅
            for r in range(king_row + 1, 10):
                target = self.board[r][king_col]
                if target:
                    if target.name == opponent_king_name and target.color == opponent_color:
                        # 将帅面对面，被将军
                        return True
                    # 中间有棋子阻挡，不算见面
                    break
        
        # 检查对方所有棋子是否能攻击到将/帅
        for row in range(10):
            for col in range(9):
                piece = self.board[row][col]
                if piece and piece.color == opponent_color:
                    moves = []
                    if piece.name == '帅' or piece.name == '将':
                        moves = self._get_king_moves(piece)
                    elif piece.name == '士':
                        moves = self._get_advisor_moves(piece)
                    elif piece.name == '象':
                        moves = self._get_elephant_moves(piece)
                    elif piece.name == '马':
                        moves = self._get_horse_moves(piece)
                    elif piece.name == '车':
                        moves = self._get_rook_moves(piece)
                    elif piece.name == '炮':
                        moves = self._get_cannon_moves(piece)
                    elif piece.name == '兵' or piece.name == '卒':
                        moves = self._get_pawn_moves(piece)
                    
                    if king_pos in moves:
                        return True
        
        return False
    
    def move_piece(self, from_pos: Tuple[int, int], to_pos: Tuple[int, int]) -> bool:
        """移动棋子"""
        from_row, from_col = from_pos
        to_row, to_col = to_pos
        
        piece = self.board[from_row][from_col]
        if not piece or piece.color != self.current_player:
            return False
        
        # 检查是否为合法走法
        valid_moves = self.get_valid_moves(piece)
        if to_pos not in valid_moves:
            return False
        
        # 执行移动
        captured = self.board[to_row][to_col]
        self.board[from_row][from_col] = None
        self.board[to_row][to_col] = piece
        piece.position = (to_row, to_col)
        
        # 检查对手是否被将死（在切换玩家之前检查）
        # current_player是刚才走棋的一方，检查对手是否被将死
        opponent_color = 'black' if self.current_player == 'red' else 'red'
        if self.is_checkmate(opponent_color):
            # 对手被将死，走棋的一方（current_player）获胜
            # 不切换玩家，让current_player保持为获胜的一方
            self.game_over = True
            return True
        
        # 没有将死，切换玩家
        self.current_player = opponent_color
        return True
    
    def is_checkmate(self, color: str) -> bool:
        """检查是否被将死"""
        if not self.is_in_check(color):
            return False
        
        # 检查是否有任何合法走法
        for row in range(10):
            for col in range(9):
                piece = self.board[row][col]
                if piece and piece.color == color:
                    moves = self.get_valid_moves(piece)
                    if moves:
                        return False
        
        return True
    
    def is_stalemate(self, color: str) -> bool:
        """检查是否困毙（无子可动但未被将军）"""
        if self.is_in_check(color):
            return False
        
        # 检查是否有任何合法走法
        for row in range(10):
            for col in range(9):
                piece = self.board[row][col]
                if piece and piece.color == color:
                    moves = self.get_valid_moves(piece)
                    if moves:
                        return False
        
        return True

