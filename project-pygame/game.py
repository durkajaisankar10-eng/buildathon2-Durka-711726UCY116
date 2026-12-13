import pygame

# --- Setup ---
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze Runner - Buildathon")
clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 32)
small_font = pygame.font.SysFont(None, 24)
big_font = pygame.font.SysFont(None, 72)

# --- Colours (R, G, B) ---
BG = (20, 24, 34)
WALL_COLOR = (55, 95, 165)
WALL_BORDER = (100, 150, 230)
WHITE = (245, 245, 250)
PLAYER_COLOR = (80, 210, 255)
GOLD = (255, 210, 0)
EXIT_COLOR = (50, 220, 120)
ENEMY_COLOR = (240, 75, 85)
ALERT_RED = (255, 85, 85)

TILE = 40
PLAYER_SPEED = 4
ROUND_TIME = 75.0  # 1.15 timer in seconds

# 20 columns x 15 rows = 800 x 600
# '#' = Wall, '.' = Gold Orb, 'E' = Exit, ' ' = Empty path
LEVEL_MAP = [
    "####################",
    "#P..#......#...#...#",
    "#.#.#.####.#.#.#.###",
    "#.#...#....#.#.....#",
    "#.###..###.#..#.##.#",
    "#......#...#...#...#",
    "###.#.####.###.###.#",
    "#...#....#.....#...#",
    "#.######.#####.#.###",
    "#.#......#...#.#...#",
    "#.#.######.#.#.###.#",
    "#...#......#.#.#...#",
    "#.###.######.#.###.#",
    "#.....#........#..E#",
    "####################",
]

walls = []
golds = []
exit_rect = None
enemies = []
player = pygame.Rect(TILE + 9, TILE + 9, 22, 22)
score = 0
lives = 3
time_left = ROUND_TIME
game_over_reason = ""
won = False
state = "start"


def build_level():
    global walls, golds, exit_rect, enemies, player, won
    walls = []
    golds = []
    enemies = []
    exit_rect = None
    won = False

    for row_idx, row in enumerate(LEVEL_MAP):
        for col_idx, cell in enumerate(row):
            x = col_idx * TILE
            y = row_idx * TILE
            if cell == "#":
                walls.append(pygame.Rect(x, y, TILE, TILE))
            elif cell == "P":
                player = pygame.Rect(x + 9, y + 9, 22, 22)
            elif cell == ".":
                golds.append(pygame.Rect(x + TILE // 2 - 6, y + TILE // 2 - 6, 12, 12))
            elif cell == "E":
                exit_rect = pygame.Rect(x + 6, y + 6, TILE - 12, TILE - 12)

    # 1st & 2nd guards patrol horizontally; 3rd guard patrols vertically in the arrow-marked corridor
    enemies = [
        {"rect": pygame.Rect(5 * TILE + 9, 3 * TILE + 9, 22, 22), "vx": 2, "vy": 0},
        {"rect": pygame.Rect(7 * TILE + 9, 7 * TILE + 9, 22, 22), "vx": 2, "vy": 0},
        {"rect": pygame.Rect(15 * TILE + 9, 5 * TILE + 9, 22, 22), "vx": 0, "vy": 2},
    ]


def reset_game():
    """Reset every game variable back to starting state."""
    global score, lives, time_left, game_over_reason
    score = 0
    lives = 3
    time_left = ROUND_TIME
    game_over_reason = ""
    build_level()


def draw_text(text, current_font, color, center_y):
    surface = current_font.render(text, True, color)
    screen.blit(surface, surface.get_rect(center=(WIDTH // 2, center_y)))


def move_and_collide(rect, dx, dy):
    rect.x += dx
    for wall in walls:
        if rect.colliderect(wall):
            if dx > 0:
                rect.right = wall.left
            elif dx < 0:
                rect.left = wall.right

    rect.y += dy
    for wall in walls:
        if rect.colliderect(wall):
            if dy > 0:
                rect.bottom = wall.top
            elif dy < 0:
                rect.top = wall.bottom


reset_game()
running = True

# --- Game Loop ---
while running:
    dt = clock.tick(60) / 1000.0

    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if state in ("start", "game_over"):
                reset_game()
                state = "playing"

    # 2. UPDATE
    if state == "playing":
        time_left = max(0.0, time_left - dt)
        if time_left <= 0.0:
            game_over_reason = "Time's Up!"
            state = "game_over"

        if state == "playing":
            keys = pygame.key.get_pressed()
            dx = 0
            dy = 0
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                dx -= PLAYER_SPEED
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                dx += PLAYER_SPEED
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                dy -= PLAYER_SPEED
            if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                dy += PLAYER_SPEED

            move_and_collide(player, dx, dy)
            player.clamp_ip(screen.get_rect())

            # Collect gold orbs
            for gold in golds[:]:
                if player.colliderect(gold):
                    golds.remove(gold)
                    score += 10

            # Move patrolling guards (horizontal or vertical)
            for enemy in enemies:
                er = enemy["rect"]

                if enemy["vx"] != 0:
                    er.x += enemy["vx"]
                    hit_wall = False
                    for wall in walls:
                        if er.colliderect(wall):
                            hit_wall = True
                            break
                    if hit_wall or er.left < 0 or er.right > WIDTH:
                        er.x -= enemy["vx"]
                        enemy["vx"] *= -1

                if enemy["vy"] != 0:
                    er.y += enemy["vy"]
                    hit_wall = False
                    for wall in walls:
                        if er.colliderect(wall):
                            hit_wall = True
                            break
                    if hit_wall or er.top < 0 or er.bottom > HEIGHT:
                        er.y -= enemy["vy"]
                        enemy["vy"] *= -1

                if player.colliderect(er):
                    lives -= 1
                    build_level()
                    if lives <= 0:
                        game_over_reason = "Caught by Guards!"
                        state = "game_over"
                    break

            # Reach exit portal
            if state == "playing" and exit_rect and player.colliderect(exit_rect):
                time_bonus = int(time_left) * 2
                score += 50 + time_bonus
                won = True
                state = "game_over"

    # 3. DRAW
    screen.fill(BG)

    if state == "start":
        draw_text("MAZE RUNNER", big_font, GOLD, 170)
        draw_text("Arrow keys / WASD to navigate the maze", font, WHITE, 260)
        draw_text("Collect gold (+10), beat the 75s timer, reach green exit (+50 + time bonus)", small_font, WHITE, 305)
        draw_text("Press SPACE to start", font, GOLD, 385)

    elif state == "playing":
        for wall in walls:
            pygame.draw.rect(screen, WALL_COLOR, wall)
            pygame.draw.rect(screen, WALL_BORDER, wall, 1)

        for gold in golds:
            pygame.draw.circle(screen, GOLD, gold.center, 6)

        if exit_rect:
            pygame.draw.rect(screen, EXIT_COLOR, exit_rect, border_radius=4)

        for enemy in enemies:
            pygame.draw.rect(screen, ENEMY_COLOR, enemy["rect"], border_radius=5)

        pygame.draw.rect(screen, PLAYER_COLOR, player, border_radius=5)

        hud_left = font.render(f"Score: {score}   Lives: {lives}", True, WHITE)
        screen.blit(hud_left, (12, 8))

        seconds_display = int(time_left) + (1 if time_left % 1 > 0 else 0)
        timer_color = ALERT_RED if seconds_display <= 10 else GOLD
        hud_timer = font.render(f"Time: {seconds_display}s", True, timer_color)
        screen.blit(hud_timer, (WIDTH - hud_timer.get_width() - 14, 8))

    else:  # game_over
        title = "MAZE ESCAPED!" if won else "GAME OVER"
        title_color = EXIT_COLOR if won else ALERT_RED
        draw_text(title, big_font, title_color, 185)
        if not won and game_over_reason:
            draw_text(game_over_reason, font, WHITE, 250)
        draw_text(f"Final Score: {score}", font, WHITE, 305)
        draw_text("Press SPACE to play again", font, GOLD, 375)

    pygame.display.flip()

pygame.quit()