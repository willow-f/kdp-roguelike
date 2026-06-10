#!/usr/bin/env python3
import pygame
from typing import List

pygame.init()

screen = pygame.display.set_mode((1280,720))

clock = pygame.time.Clock()

def update_bg_color(bg_color: List[int], update_amount: int = 1) -> List[int]:
    if bg_color[0] < 255:
        bg_color[0] += update_amount
        return bg_color
    elif bg_color[0] >= 255:
        bg_color[0] = 0

    if bg_color[1] < 255:
        bg_color[1] += update_amount
        return bg_color
    elif bg_color[1] >= 255:
        bg_color[1] = 0

    if bg_color[2] < 255:
        bg_color[2] += update_amount
        return bg_color
    elif bg_color[2] >= 255:
        bg_color[2] = 0

    return bg_color

def main() -> None:
    bg_color = [0, 0, 0]
    while True:
        # Process player inputs.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

        screen.fill(bg_color)
        bg_color = update_bg_color(bg_color, 5)

        pygame.display.flip()  # Refresh on-screen display
        clock.tick(60)         # wait until next frame (at 60 FPS)

if __name__ == "__main__":
    main()
