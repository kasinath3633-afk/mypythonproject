import pygame
import random
import sys
import time

# -----------------------------
# Step 1: Initialize pygame
# -----------------------------
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Memory Match Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (150, 150, 150)
GREEN = (50, 200, 50)
RED = (200, 50, 50)
BLUE = (50, 100, 200)

# Fonts
font = pygame.font.SysFont("Arial", 40)
small_font = pygame.font.SysFont("Arial", 28)

# Clock
clock = pygame.time.Clock()

# -----------------------------
# Step 2: Card setup
# -----------------------------
# Use emojis or letters as symbols
SYMBOLS = ['🍎', '🍌', '🍓', '🍒', '🍍', '🥝', '🍇', '🍑']

def generate_board(level):
    """Generate card symbols and shuffle for given level."""
    grid_size = 2 + (level - 1) * 2  # 2x2, 4x4, 6x6
    num_pairs = (grid_size ** 2) // 2
    symbols = SYMBOLS[:num_pairs] * 2
    random.shuffle(symbols)
    return symbols, grid_size

# -----------------------------
# Step 3: Draw the grid
# -----------------------------
def draw_board(cards, revealed, grid_size, moves, level):
    screen.fill(BLUE)
    spacing = 10
    card_size = min(WIDTH // grid_size - spacing*2, HEIGHT // grid_size - spacing*2)

    # Title and stats
    title = font.render(f"Level {level}", True, WHITE)
    screen.blit(title, (20, 10))
    move_text = small_font.render(f"Moves: {moves}", True, WHITE)
    screen.blit(move_text, (WIDTH - 160, 20))

    # Draw each card
    for i, symbol in enumerate(cards):
        row, col = divmod(i, grid_size)
        x = col * (card_size + spacing*2) + spacing
        y = row * (card_size + spacing*2) + 80

        rect = pygame.Rect(x, y, card_size, card_size)
        pygame.draw.rect(screen, WHITE, rect)

        if revealed[i]:
            text = font.render(symbol, True, BLACK)
            text_rect = text.get_rect(center=rect.center)
            screen.blit(text, text_rect)
        else:
            pygame.draw.rect(screen, GRAY, rect)
            pygame.draw.rect(screen, BLACK, rect, 2)

    pygame.display.flip()

# -----------------------------
# Step 4: Game loop
# -----------------------------
def play_level(level):
    cards, grid_size = generate_board(level)
    revealed = [False] * len(cards)
    selected = []
    moves = 0
    matched = 0
    running = True

    while running:
        draw_board(cards, revealed, grid_size, moves, level)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx, my = event.pos
                spacing = 10
                card_size = min(WIDTH // grid_size - spacing*2, HEIGHT // grid_size - spacing*2)

                # Check which card was clicked
                for i in range(len(cards)):
                    row, col = divmod(i, grid_size)
                    x = col * (card_size + spacing*2) + spacing
                    y = row * (card_size + spacing*2) + 80
                    rect = pygame.Rect(x, y, card_size, card_size)
                    if rect.collidepoint(mx, my) and not revealed[i]:
                        revealed[i] = True
                        selected.append(i)
                        if len(selected) == 2:
                            moves += 1
                            draw_board(cards, revealed, grid_size, moves, level)
                            pygame.display.flip()
                            pygame.time.wait(700)  # pause before checking
                            if cards[selected[0]] == cards[selected[1]]:
                                matched += 2
                            else:
                                revealed[selected[0]] = False
                                revealed[selected[1]] = False
                            selected = []

                        if matched == len(cards):
                            win_text = font.render(f"Level {level} Complete!", True, GREEN)
                            screen.blit(win_text, (WIDTH//2 - 200, HEIGHT//2 - 20))
                            pygame.display.flip()
                            time.sleep(1.5)
                            return True  # level complete

        clock.tick(30)

# -----------------------------
# Step 5: Main game loop
# -----------------------------
def main():
    level = 1
    max_level = 3
    while level <= max_level:
        completed = play_level(level)
        if completed:
            level += 1

    # Game finished
    screen.fill(BLUE)
    end_text = font.render("🎉 You Finished All Levels!", True, WHITE)
    screen.blit(end_text, (WIDTH//2 - 300, HEIGHT//2 - 20))
    pygame.display.flip()
    time.sleep(2)
    pygame.quit()

# -----------------------------
# Step 6: Run the game
# -----------------------------
if __name__ == "__main__":
    main()
