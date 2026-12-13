"""
🔴 HARD · Exercise P3: Colour change
Task: the background changes to a random colour each time you press SPACE.

1. Copy the code from 03-PRACTICE.md, Exercise P3, below this box, and read "How it works".
2. Run it (terminal in the practice/pygame folder):
       python p3_colour_change.py
   Close the window to stop.
3. "Your turn": add the R / G / B keys from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
import random

import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Exercise P3 - Colour Change")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

bg_color = (40, 44, 52)
label = "Press SPACE for random | R, G, B for colours"

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bg_color = (
                    random.randint(0, 255),
                    random.randint(0, 255),
                    random.randint(0, 255),
                )
                label = f"Random Colour: {bg_color}"
            elif event.key == pygame.K_r:
                bg_color = (220, 38, 38)
                label = "Red (R)"
            elif event.key == pygame.K_g:
                bg_color = (22, 163, 74)
                label = "Green (G)"
            elif event.key == pygame.K_b:
                bg_color = (37, 99, 235)
                label = "Blue (B)"

    screen.fill(bg_color)
    text = font.render(label, True, (255, 255, 255))
    screen.blit(text, text.get_rect(center=(WIDTH // 2, HEIGHT // 2)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
