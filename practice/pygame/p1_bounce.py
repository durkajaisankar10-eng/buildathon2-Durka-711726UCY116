"""
🟢 EASY · Exercise P1: Bouncing ball
Task: a ball moves diagonally and BOUNCES off all 4 walls.

1. TYPE the code from 03-PRACTICE.md, Exercise P1, below this box (replace the line that says so).
2. Run it (terminal in the practice/pygame folder):
       python p1_bounce.py
   Close the window to stop.
3. "Your turn": make the change from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
import pygame

# Type the rest of the code from the guide here.
import pygame

pygame.init()
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Exercise P1 - Bouncing Ball")
clock = pygame.time.Clock()

x, y = WIDTH // 2, HEIGHT // 2
vx, vy = 4, 4
radius = 20

# Your turn customization: vibrant cyan ball with dark navy background
BG_COLOR = (15, 23, 42)
BALL_COLOR = (34, 211, 238)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    x += vx
    y += vy

    if x - radius <= 0 or x + radius >= WIDTH:
        vx = -vx
    if y - radius <= 0 or y + radius >= HEIGHT:
        vy = -vy

    screen.fill(BG_COLOR)
    pygame.draw.circle(screen, BALL_COLOR, (int(x), int(y)), radius)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()