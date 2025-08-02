import numpy as np
import random
import math
from time import time
from ui import Connect4UI, ROW_COUNT, COLUMN_COUNT, AI, CPU, EMPTY, AI_PIECE, CPU_PIECE, USER_PIECE

# Game Constants
WINDOW_LENGTH = 4
WINNING_SCORE = 10000000000000

class Connect4Game:
    def __init__(self, ui=True, minimax_depth=1, prune=True, game_mode="ai_vs_cpu"):
        self.board = np.zeros((ROW_COUNT, COLUMN_COUNT))
        self.ui = Connect4UI() if ui else None
        self.minimax_depth = minimax_depth
        self.prune = prune
        self.current_turn = random.choice([1, -1])
        self.game_mode = game_mode  # "ai_vs_cpu", "user_vs_ai", "user_vs_cpu"
        
    def drop_piece(self, board, row, col, piece):
        board[row][col] = piece

    def get_next_open_row(self, board, col):
        for r in range(ROW_COUNT):
            if board[r][col] == 0:
                return r
        return None

    def print_board(self, board):
        print(np.flip(board, 0))

    def winning_move(self, board, piece):
        # Horizontal
        for c in range(COLUMN_COUNT - 3):
            for r in range(ROW_COUNT):
                if all(board[r][c+i] == piece for i in range(WINDOW_LENGTH)):
                    return True

        # Vertical
        for c in range(COLUMN_COUNT):
            for r in range(ROW_COUNT - 3):
                if all(board[r+i][c] == piece for i in range(WINDOW_LENGTH)):
                    return True

        # Diagonal (positive slope)
        for c in range(COLUMN_COUNT - 3):
            for r in range(ROW_COUNT - 3):
                if all(board[r+i][c+i] == piece for i in range(WINDOW_LENGTH)):
                    return True

        # Diagonal (negative slope)
        for c in range(COLUMN_COUNT - 3):
            for r in range(3, ROW_COUNT):
                if all(board[r-i][c+i] == piece for i in range(WINDOW_LENGTH)):
                    return True

        return False
    
    def evaluate_window(self, window, piece):
        score = 0
        opp_piece = AI_PIECE
        if piece == AI_PIECE:
            opp_piece = CPU_PIECE
        
        if window.count(piece) == 4:
            score += 100
        elif window.count(piece) == 3 and window.count(EMPTY) == 1:
            score += 5
        elif window.count(piece) == 2 and window.count(EMPTY) == 2:
            score += 2
        if window.count(opp_piece) == 3 and window.count(EMPTY) == 1:
            score -= 4
        
        return score
    
    def score_position(self, board, piece):
        score = 0  
        center_array = [int(i) for i in list(board[:, COLUMN_COUNT//2])]
        center_count = center_array.count(piece)
        score += center_count * 3
    
        # Horizontal
        for r in range(ROW_COUNT):
            row_array = [int(i) for i in list(board[r,:])]
            for c in range(COLUMN_COUNT-3):
                window = row_array[c:c+WINDOW_LENGTH]
                score += self.evaluate_window(window, piece)

        # Vertical
        for c in range(COLUMN_COUNT):
            col_array = [int(i) for i in list(board[:,c])]
            for r in range(ROW_COUNT-3):
                window = col_array[r:r+WINDOW_LENGTH]
                score += self.evaluate_window(window, piece)

        # Diagonal (positive slope)
        for r in range(ROW_COUNT-3):
            for c in range(COLUMN_COUNT-3):
                window = [board[r+i][c+i] for i in range(WINDOW_LENGTH)]
                score += self.evaluate_window(window, piece)
                
        # Diagonal (negative slope)
        for r in range(ROW_COUNT-3):
            for c in range(COLUMN_COUNT-3):
                window = [board[r+3-i][c+i] for i in range(WINDOW_LENGTH)]
                score += self.evaluate_window(window, piece)
    
        return score
    
    def is_terminal_node(self, board):
        return self.winning_move(board, AI_PIECE) or self.winning_move(board, CPU_PIECE) or len(self.get_valid_locations(board)) == 0
    
    def get_valid_locations(self, board):
        valid_locations = []
        for col in range(COLUMN_COUNT):
            if board[ROW_COUNT-1][col] == 0:
                valid_locations.append(col)
        return valid_locations
    
    def best_cpu_score(self, board, moves):
        move = None
        max_score = -math.inf
        for col in moves:
            row = self.get_next_open_row(board, col)
            if row is not None:
                b_copy = board.copy()
                self.drop_piece(b_copy, row, col, CPU_PIECE)
                score = self.heuristic(b_copy, CPU_PIECE)
                if score > max_score:
                    max_score = score
                    move = col
        return move
    
    def heuristic(self, board, piece):
        if self.is_terminal_node(board):
            if self.winning_move(board, piece):
                return WINNING_SCORE
            elif self.winning_move(board, -piece):
                return -WINNING_SCORE
            else:
                return 0
        else:
            return self.score_position(board, piece) - self.score_position(board, -piece)
        
    def minimax(self, board, depth, maximizing_player, alpha=-math.inf, beta=math.inf, z=0):
        valid_locations = self.get_valid_locations(board)
        is_terminal = self.is_terminal_node(board)
        
        if depth == 0 or is_terminal:
            z += 1
            if is_terminal:
                if self.winning_move(board, CPU_PIECE):
                    return (None, 1000000, z)
                elif self.winning_move(board, AI_PIECE):
                    return (None, -1000000, z)
                else: 
                    return (None, 0, z)
            else:  
                return (None, self.heuristic(board, CPU_PIECE), z)
        
        if maximizing_player:
            value = -math.inf
            best_column = valid_locations[0] if valid_locations else None
            for col in valid_locations:
                row = self.get_next_open_row(board, col)
                if row is not None:
                    b_copy = board.copy()
                    self.drop_piece(b_copy, row, col, CPU_PIECE)
                    _, new_score, child_z = self.minimax(b_copy, depth - 1, False, alpha, beta, z)
                    z = child_z  
                    if new_score > value:
                        value = new_score
                        best_column = col
                    if self.prune and value >= beta:  
                        break
                    alpha = max(alpha, value)

            return best_column, value, z + 1  
        else:  
            value = math.inf
            best_column = valid_locations[0] if valid_locations else None
            for col in valid_locations:
                row = self.get_next_open_row(board, col)
                if row is not None:
                    b_copy = board.copy()
                    self.drop_piece(b_copy, row, col, AI_PIECE)
                    _, new_score, child_z = self.minimax(b_copy, depth - 1, True, alpha, beta, z)
                    z = child_z 
                    if new_score < value:
                        value = new_score
                        best_column = col
                    if self.prune and alpha >= value: 
                        break
                    beta = min(beta, value)

            return best_column, value, z + 1 
       
    def get_cpu_move(self, board, randomness_percent=10):
        moves = self.get_valid_locations(board)
        if len(moves) == 0:
            return None, None
        random_move = random.choice(moves)
        score_move = self.best_cpu_score(board, moves)
        move = random.choice([score_move] * (100 - randomness_percent) + [random_move] * randomness_percent)
        return move, self.get_next_open_row(board, move)

    def get_AI_move(self, board, depth=1):
        col = self.minimax(board, depth, self.current_turn, -math.inf, math.inf)[0]
        if col is not None:
            return col, self.get_next_open_row(board, col)
        return None, None

    def get_user_move(self):
        """Get user move from UI"""
        if self.ui:
            return self.ui.get_user_move()
        return None

    def play(self):
        winner = None
        while not self.is_terminal_node(self.board):
            if self.ui:
                self.ui.draw_board(self.board)
                self.ui.display_turn(self.current_turn)
                # Only show settings if AI is involved
                if self.game_mode in ["ai_vs_cpu", "user_vs_ai"]:
                    self.ui.display_settings(self.minimax_depth, self.prune)
            
            if self.game_mode == "ai_vs_cpu":
                if self.current_turn == AI:
                    col, row = self.get_AI_move(self.board, self.minimax_depth)
                    if col is not None and row is not None:
                        self.drop_piece(self.board, row, col, AI_PIECE)
                        if self.winning_move(self.board, AI_PIECE):
                            winner = AI
                        self.current_turn = CPU
                else:
                    col, row = self.get_cpu_move(self.board)
                    if col is not None and row is not None:
                        self.drop_piece(self.board, row, col, CPU_PIECE)
                        if self.winning_move(self.board, CPU_PIECE):
                            winner = CPU
                        self.current_turn = AI
            
            elif self.game_mode == "user_vs_ai":
                if self.current_turn == USER_PIECE:
                    col = self.get_user_move()
                    if col is not None:
                        row = self.get_next_open_row(self.board, col)
                        if row is not None:
                            self.drop_piece(self.board, row, col, USER_PIECE)
                            if self.winning_move(self.board, USER_PIECE):
                                winner = USER_PIECE
                            self.current_turn = AI
                else:
                    col, row = self.get_AI_move(self.board, self.minimax_depth)
                    if col is not None and row is not None:
                        self.drop_piece(self.board, row, col, AI_PIECE)
                        if self.winning_move(self.board, AI_PIECE):
                            winner = AI
                        self.current_turn = USER_PIECE
            
            elif self.game_mode == "user_vs_cpu":
                if self.current_turn == USER_PIECE:
                    col = self.get_user_move()
                    if col is not None:
                        row = self.get_next_open_row(self.board, col)
                        if row is not None:
                            self.drop_piece(self.board, row, col, USER_PIECE)
                            if self.winning_move(self.board, USER_PIECE):
                                winner = USER_PIECE
                            self.current_turn = CPU
                else:
                    col, row = self.get_cpu_move(self.board)
                    if col is not None and row is not None:
                        self.drop_piece(self.board, row, col, CPU_PIECE)
                        if self.winning_move(self.board, CPU_PIECE):
                            winner = CPU
                        self.current_turn = USER_PIECE
            
            if self.ui and winner is not None:
                self.ui.draw_board(self.board)
                self.ui.display_winner(winner)
                break  # Exit the game loop when there's a winner
                            
        if winner is None:
            winner = 0
        return winner

    def reset_game(self):
        """Reset the game board"""
        self.board = np.zeros((ROW_COUNT, COLUMN_COUNT))
        self.current_turn = random.choice([1, -1])

    def set_game_mode(self, mode):
        """Set the game mode"""
        self.game_mode = mode
        if mode == "user_vs_ai" or mode == "user_vs_cpu":
            self.current_turn = USER_PIECE
        else:
            self.current_turn = random.choice([1, -1])

    def set_depth(self, depth):
        """Set the minimax depth"""
        self.minimax_depth = depth

    def set_pruning(self, pruning):
        """Set whether to use alpha-beta pruning"""
        self.prune = pruning
