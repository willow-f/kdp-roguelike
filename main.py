#!/usr/bin/env python3
import pygame
from typing import List
from dungeon_generation import Dungeon

pygame.init()

screen = pygame.display.set_mode((1280,720))

clock = pygame.time.Clock()

def main() -> None:
    bg_color = [0, 0, 0]

    dungeon = Dungeon()
    for _ in range(10):
        current_room = dungeon.rooms[dungeon.currently_occupied_room]
        for d in ["north", "south", "east", "west"]:
            if current_room[d] == Dungeon.Ungenerated:
                new_room_id = dungeon.generate_new_room(dungeon.currently_occupied_room, d)
                dungeon.currently_occupied_room = new_room_id

    while True:
        # Process player inputs.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                print(dungeon.json_repr())
                raise SystemExit

        screen.fill(bg_color)

        pygame.display.flip()  # Refresh on-screen display
        clock.tick(60)         # wait until next frame (at 60 FPS)

if __name__ == "__main__":
    main()
