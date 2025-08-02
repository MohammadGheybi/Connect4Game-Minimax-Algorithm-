import pygame
from time import sleep

# UI Constants
ROW_COUNT = 6
COLUMN_COUNT = 7
SQUARESIZE = 100
RADIUS = int(SQUARESIZE / 2 - 5)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)

# Game Constants
AI = 1
CPU = -1
EMPTY = 0
AI_PIECE = 1
CPU_PIECE = -1
USER_PIECE = 2

class Connect4UI:
    def __init__(self, width=COLUMN_COUNT*SQUARESIZE, height=(ROW_COUNT+1)*SQUARESIZE):
        pygame.init()
        self.width = width
        self.height = height
        self.size = (self.width, self.height)
        self.screen = pygame.display.set_mode(self.size)
        self.font = pygame.font.SysFont("monospace", 75)
        self.small_font = pygame.font.SysFont("monospace", 25)

    def draw_board(self, board):
        for c in range(COLUMN_COUNT):
            for r in range(ROW_COUNT):
                pygame.draw.rect(self.screen, BLUE, (c * SQUARESIZE, r * SQUARESIZE + SQUARESIZE, SQUARESIZE, SQUARESIZE))
                pygame.draw.circle(self.screen, BLACK, (int(c * SQUARESIZE + SQUARESIZE / 2), int(r * SQUARESIZE + SQUARESIZE + SQUARESIZE / 2)), RADIUS)

        for c in range(COLUMN_COUNT):
            for r in range(ROW_COUNT):
                if board[r][c] == AI_PIECE:
                    pygame.draw.circle(self.screen, RED, (int(c * SQUARESIZE + SQUARESIZE / 2), self.height - int(r * SQUARESIZE + SQUARESIZE / 2)), RADIUS)
                elif board[r][c] == CPU_PIECE:
                    pygame.draw.circle(self.screen, YELLOW, (int(c * SQUARESIZE + SQUARESIZE / 2), self.height - int(r * SQUARESIZE + SQUARESIZE / 2)), RADIUS)
                elif board[r][c] == USER_PIECE:
                    pygame.draw.circle(self.screen, GREEN, (int(c * SQUARESIZE + SQUARESIZE / 2), self.height - int(r * SQUARESIZE + SQUARESIZE / 2)), RADIUS)

        pygame.display.update()
        sleep(0.01)

    def display_winner(self, winner):
        # Clear the entire top area first
        pygame.draw.rect(self.screen, BLUE, (0, 0, self.width, SQUARESIZE))
        
        if winner == AI:
            label = self.font.render("AI wins!!", 1, RED)
        elif winner == CPU:
            label = self.font.render("Computer wins!!", 1, YELLOW)
        elif winner == USER_PIECE:
            label = self.font.render("You win!!", 1, GREEN)
        else:
            label = self.font.render("It's a draw!!", 1, BLUE)
        
        # Center the text horizontally and position it in the middle of the top area
        text_rect = label.get_rect()
        text_rect.centerx = self.width // 2
        text_rect.centery = SQUARESIZE // 2
        self.screen.blit(label, text_rect)
        pygame.display.update()
        sleep(2.0)  # Increased delay to make winner more visible

    def get_user_move(self):
        """Get user move from mouse click"""
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return None
                if event.type == pygame.MOUSEBUTTONDOWN:
                    posx = event.pos[0]
                    col = int(posx // SQUARESIZE)
                    return col
        return None

    def display_turn(self, current_turn):
        """Display whose turn it is"""
        # Clear the entire top area (first SQUARESIZE pixels) by drawing a blue rectangle
        pygame.draw.rect(self.screen, BLUE, (0, 0, self.width, SQUARESIZE))
        
        if current_turn == AI:
            label = self.small_font.render("AI's turn", 1, RED)
        elif current_turn == CPU:
            label = self.small_font.render("Computer's turn", 1, YELLOW)
        else:
            label = self.small_font.render("Your turn", 1, GREEN)
        
        # Center the text horizontally and position it in the middle of the top area
        text_rect = label.get_rect()
        text_rect.centerx = self.width // 2
        text_rect.centery = SQUARESIZE // 2
        self.screen.blit(label, text_rect)
        pygame.display.update()

    def display_settings(self, depth, pruning):
        """Display current game settings"""
        pruning_text = "Enabled" if pruning else "Disabled"
        settings_text = f"Depth: {depth} | Pruning: {pruning_text}"
        label = self.small_font.render(settings_text, 1, WHITE)
        self.screen.blit(label, (10, self.height - 30))
        pygame.display.update()

    def quit(self):
        """Clean up pygame"""
        pygame.quit()
