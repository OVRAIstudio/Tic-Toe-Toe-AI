import pygame
import sys
import random
import math

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 600, 700  # Increased height for difficulty selection
BOARD_ROWS, BOARD_COLS = 3, 3
SQUARE_SIZE = WIDTH // BOARD_COLS
LINE_WIDTH = 15
CIRCLE_RADIUS = SQUARE_SIZE // 3
CIRCLE_WIDTH = 15
CROSS_WIDTH = 25
SPACE = SQUARE_SIZE // 4
ANIMATION_SPEED = 10  # New constant for animations

# Colors
BG_COLOR = (28, 170, 156)
BG_COLOR2 = (20, 120, 110)
LINE_COLOR = (23, 145, 135)
CIRCLE_COLOR = (239, 231, 200)
CROSS_COLOR = (66, 66, 66)
TEXT_COLOR = (255, 255, 255)
HIGHLIGHT_COLOR = (255, 255, 0, 128)  # Semi-transparent yellow for hover effect

# Screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
title_font = pygame.font.SysFont(None, 48, bold=True)
small_font = pygame.font.SysFont(None, 28)
pygame.display.set_caption("Tic-Tac-Toe")
screen.fill(BG_COLOR)

# Fonts
font = pygame.font.Font(None, 36)

# Board
board = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

# Game state variables
game_over = False
difficulty = "Easy" # Default difficulty
player_choice = "X" # Default player choice
ai_player = 1
human_player = 2
winner = None

# Difficulty levels
difficulty_levels = ["Easy", "Intermediate", "Hard"]
current_difficulty_index = 0

# Difficulty selection rectangle
difficulty_rect = pygame.Rect(0, 600, WIDTH, 50)
player_select_rect = pygame.Rect(0, 650, WIDTH, 50) # Rectangle for player selection

# Functions
def draw_difficulty_selection():
    # Draw rounded rectangle for the difficulty bar
    s = pygame.Surface((difficulty_rect.width, difficulty_rect.height), pygame.SRCALPHA)
    s.fill((255, 255, 255, 0))
    pygame.draw.rect(s, (30, 40, 40, 160), s.get_rect(), border_radius=8)
    screen.blit(s, difficulty_rect.topleft)
    text = small_font.render(f"Difficulty: {difficulty}", True, TEXT_COLOR)
    text_rect = text.get_rect(center=difficulty_rect.center)
    screen.blit(text, text_rect)

def draw_lines():
    # Horizontal lines
    pygame.draw.line(screen, LINE_COLOR, (0, SQUARE_SIZE), (WIDTH, SQUARE_SIZE), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (0, 2 * SQUARE_SIZE), (WIDTH, 2 * SQUARE_SIZE), LINE_WIDTH)

    # Vertical lines
    pygame.draw.line(screen, LINE_COLOR, (SQUARE_SIZE, 0), (SQUARE_SIZE, HEIGHT - 100), LINE_WIDTH)  # Reduced height
    pygame.draw.line(screen, LINE_COLOR, (2 * SQUARE_SIZE, 0), (2 * SQUARE_SIZE, HEIGHT - 100), LINE_WIDTH)  # Reduced height


def draw_figures():
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 1:
                pygame.draw.circle(screen, CIRCLE_COLOR, (int(col * SQUARE_SIZE + SQUARE_SIZE // 2), int(row * SQUARE_SIZE + SQUARE_SIZE // 2)), CIRCLE_RADIUS, CIRCLE_WIDTH)
            elif board[row][col] == 2:
                pygame.draw.line(screen, CROSS_COLOR, (col * SQUARE_SIZE + SPACE, row * SQUARE_SIZE + SQUARE_SIZE - SPACE), (col * SQUARE_SIZE + SQUARE_SIZE - SPACE, row * SQUARE_SIZE + SPACE), CROSS_WIDTH)
                pygame.draw.line(screen, CROSS_COLOR, (col * SQUARE_SIZE + SPACE, row * SQUARE_SIZE + SPACE), (col * SQUARE_SIZE + SQUARE_SIZE - SPACE, row * SQUARE_SIZE + SQUARE_SIZE - SPACE), CROSS_WIDTH)


def mark_square(row, col, player):
    board[row][col] = player


def available_square(row, col):
    return board[row][col] == 0


def is_board_full():
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 0:
                return False
    return True


def check_win(player):
    global winner
    # Vertical win check
    for col in range(BOARD_COLS):
        if board[0][col] == player and board[1][col] == player and board[2][col] == player:
            draw_vertical_winning_line(col, player)
            winner = player
            return True

    # Horizontal win check
    for row in range(BOARD_ROWS):
        if board[row][0] == player and board[row][1] == player and board[row][2] == player:
            draw_horizontal_winning_line(row, player)
            winner = player
            return True

    # Asc diagonal win check
    if board[2][0] == player and board[1][1] == player and board[0][2] == player:
        draw_asc_diagonal(player)
        winner = player
        return True

    # Desc diagonal win check
    if board[0][0] == player and board[1][1] == player and board[2][2] == player:
        draw_desc_diagonal(player)
        winner = player
        return True

    return False


def has_winning_line(player):
    """Pure check for whether the given player has a winning line.
    Does not mutate global state or draw anything. Safe for AI simulations.
    """
    # Vertical check
    for col in range(BOARD_COLS):
        if board[0][col] == player and board[1][col] == player and board[2][col] == player:
            return True

    # Horizontal check
    for row in range(BOARD_ROWS):
        if board[row][0] == player and board[row][1] == player and board[row][2] == player:
            return True

    # Diagonals
    if board[2][0] == player and board[1][1] == player and board[0][2] == player:
        return True
    if board[0][0] == player and board[1][1] == player and board[2][2] == player:
        return True

    return False


def draw_vertical_winning_line(col, player):
    posx = col * SQUARE_SIZE + SQUARE_SIZE // 2

    if player == 1:
        color = CIRCLE_COLOR
    else:
        color = CROSS_COLOR

    pygame.draw.line(screen, color, (posx, 15), (posx, HEIGHT - 115), 15)  # Reduced height


def draw_horizontal_winning_line(row, player):
    posy = row * SQUARE_SIZE + SQUARE_SIZE // 2

    if player == 1:
        color = CIRCLE_COLOR
    else:
        color = CROSS_COLOR

    pygame.draw.line(screen, color, (15, posy), (WIDTH - 15, posy), 15)


def draw_asc_diagonal(player):
    if player == 1:
        color = CIRCLE_COLOR
    else:
        color = CROSS_COLOR

    pygame.draw.line(screen, color, (15, HEIGHT - 115), (WIDTH - 15, 15), 15)  # Reduced height


def draw_desc_diagonal(player):
    if player == 1:
        color = CIRCLE_COLOR
    else:
        color = CROSS_COLOR
        
    pygame.draw.line(screen, color, (15, 15), (WIDTH - 15, HEIGHT - 115), 15)  # Reduced height


def restart():
    global game_over, board, winner
    screen.fill(BG_COLOR)
    draw_lines()
    board = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    game_over = False
    winner = None
    
    # Draw difficulty selection
    draw_difficulty_selection()
    
    # Draw player selection
    s = pygame.Surface((player_select_rect.width, player_select_rect.height), pygame.SRCALPHA)
    pygame.draw.rect(s, (30, 40, 40, 160), s.get_rect(), border_radius=8)
    screen.blit(s, player_select_rect.topleft)
    
    # Draw small X/O icon next to text
    icon_x = player_select_rect.left + 40
    icon_y = player_select_rect.centery
    if player_choice == "X":
        pygame.draw.line(screen, CROSS_COLOR, (icon_x - 10, icon_y - 10), (icon_x + 10, icon_y + 10), 6)
        pygame.draw.line(screen, CROSS_COLOR, (icon_x - 10, icon_y + 10), (icon_x + 10, icon_y - 10), 6)
    else:
        pygame.draw.circle(screen, CIRCLE_COLOR, (icon_x, icon_y), 12, 6)
    
    text = small_font.render(f"Play as: {player_choice}", True, TEXT_COLOR)
    text_rect = text.get_rect(midleft=(icon_x + 30, player_select_rect.centery))
    screen.blit(text, text_rect)
    
    # Difficulty is manual only; no toggle to draw


def draw_player_selection():
    s = pygame.Surface((player_select_rect.width, player_select_rect.height), pygame.SRCALPHA)
    pygame.draw.rect(s, (30, 40, 40, 160), s.get_rect(), border_radius=8)
    screen.blit(s, player_select_rect.topleft)
    
    # Draw small X/O icon next to text
    icon_x = player_select_rect.left + 40
    icon_y = player_select_rect.centery
    if player_choice == "X":
        pygame.draw.line(screen, CROSS_COLOR, (icon_x - 10, icon_y - 10), (icon_x + 10, icon_y + 10), 6)
        pygame.draw.line(screen, CROSS_COLOR, (icon_x - 10, icon_y + 10), (icon_x + 10, icon_y - 10), 6)
    else:
        pygame.draw.circle(screen, CIRCLE_COLOR, (icon_x, icon_y), 12, 6)
    
    text = small_font.render(f"Play as: {player_choice}", True, TEXT_COLOR)
    text_rect = text.get_rect(midleft=(icon_x + 30, player_select_rect.centery))
    screen.blit(text, text_rect)


def ai_move(difficulty):
    if difficulty == "Easy":
        ai_move_easy()
    elif difficulty == "Intermediate":
        ai_move_intermediate()
    elif difficulty == "Hard":
        ai_move_hard()


def ai_move_easy():
    while True:
        row = random.randint(0, BOARD_ROWS - 1)
        col = random.randint(0, BOARD_COLS - 1)
        if available_square(row, col):
            mark_square(row, col, ai_player)
            return


def ai_move_intermediate():
    # Try to win
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if available_square(row, col):
                mark_square(row, col, ai_player)
                if has_winning_line(ai_player):
                    return
                board[row][col] = 0  # Undo

    # Try to block player
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if available_square(row, col):
                mark_square(row, col, human_player)
                if has_winning_line(human_player):
                    board[row][col] = ai_player
                    return
                board[row][col] = 0  # Undo

    # Make a random move
    ai_move_easy()


def ai_move_hard():
    # This is a placeholder. A proper "hard" AI would require a minimax algorithm.
    ai_move_intermediate()

# Draw initial lines and difficulty selection
draw_lines()
draw_difficulty_selection()
draw_player_selection()

# Main loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            mouseX = event.pos[0]
            mouseY = event.pos[1]

            if difficulty_rect.collidepoint(mouseX, mouseY):  # Manual Difficulty always enabled
                current_difficulty_index = (current_difficulty_index + 1) % len(difficulty_levels)
                difficulty = difficulty_levels[current_difficulty_index]
                draw_difficulty_selection()
                restart()
            elif player_select_rect.collidepoint(mouseX, mouseY):
                # Cycle through player choices
                if player_choice == "X":
                    player_choice = "O"
                    human_player = 1
                    ai_player = 2
                else:
                    player_choice = "X"
                    human_player = 2
                    ai_player = 1
                draw_player_selection()
                restart()
            else:
                clicked_row = int(mouseY // SQUARE_SIZE)
                clicked_col = int(mouseX // SQUARE_SIZE)

                if clicked_row < 3 and clicked_col < 3 and available_square(clicked_row, clicked_col):
                    mark_square(clicked_row, clicked_col, human_player)
                    draw_figures()
                    if check_win(human_player):
                        game_over = True
                    else:
                        if is_board_full():
                            game_over = True
                        else:
                            ai_move(difficulty)
                            draw_figures()
                            if check_win(ai_player):
                                game_over = True

        if game_over:

            if winner:
                if winner == human_player:
                    message = "You win!"
                else:
                    message = "AI wins!"
            else:
                message = "It's a draw!"

            # Create semi-transparent overlay
            s = pygame.Surface((WIDTH, 100), pygame.SRCALPHA)
            s.fill((0, 0, 0, 128))
            screen.blit(s, (0, HEIGHT//2 - 50))
            
            text = font.render(message, True, TEXT_COLOR)
            text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            screen.blit(text, text_rect)

            pygame.display.update()
            pygame.time.delay(2000)  # Wait 2 seconds
            restart()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                restart()
                game_over = False

    pygame.display.update()