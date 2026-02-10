from lights_out import LightsOut
import pygame
import sys
import numpy as np
import random

class Heuristic:
    def __init__(self, game):
        self.game = game

    def _star_score(self,i,j,grid):
        score = 0
        directions = [
            (-1, 0),   
            (0, -1),  
            (0, 0),  
            (0, 1),    
            (1, 0),
        ]

        for di, dj in directions:
            ni, nj = i + di, j + dj
            if 0 <= ni < self.game.size and 0 <= nj < self.game.size and grid[ni][nj] == 1:
                return 0
            score += 1
        return score + 2

    def huristic(self, grid):
        # return 0
        res = 0

        star_score = 0

        for i in range(self.game.size):
            for j in range(self.game.size):
                if grid[i][j] == -1:
                    res += 2

                    directions = [
                        (-1, 0),   
                        (0, -1),  
                        (0, 0),  
                        (0, 1),    
                        (1, 0),
                    ]

                    star_score = max(self._star_score(i,j,grid), star_score)

        res -= star_score  
        return res

CELL_SIZE = 80
MARGIN = 5
TOP_PADDING = 60

BG_COLOR = (30, 30, 30)
ON_COLOR = (240, 240, 240)
OFF_COLOR = (50, 50, 50)
GRID_LINE = (100, 100, 100)

def main():
    pygame.init()

    game = LightsOut(5)
    game.scrumble(0)
    heuristic = Heuristic(game)

    size = game.size
    width = size * CELL_SIZE + (size + 1) * MARGIN
    height = width + TOP_PADDING + 40

    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Lights Out with Heuristic")

    font = pygame.font.SysFont(None, 36)
    clock = pygame.time.Clock()

    while True:
        clock.tick(60)
        screen.fill(BG_COLOR)

        # ---- Events ----
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    game = LightsOut(size)
                    game.scrumble(10)
                    heuristic = Heuristic(game)

            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                for i in range(size):
                    for j in range(size):
                        rect = pygame.Rect(
                            MARGIN + j * (CELL_SIZE + MARGIN),
                            TOP_PADDING + MARGIN + i * (CELL_SIZE + MARGIN),
                            CELL_SIZE,
                            CELL_SIZE
                        )
                        if rect.collidepoint(x, y):
                            game.toggle(i, j)

        # ---- Draw heuristic ----
        h_val = heuristic.huristic(game.grid)
        h_text = font.render(f"Heuristic: {h_val}", True, (200, 200, 255))
        screen.blit(h_text, (20, 15))

        # ---- Draw grid ----
        for i in range(size):
            for j in range(size):
                color = ON_COLOR if game.grid[i][j] == 1 else OFF_COLOR
                rect = pygame.Rect(
                    MARGIN + j * (CELL_SIZE + MARGIN),
                    TOP_PADDING + MARGIN + i * (CELL_SIZE + MARGIN),
                    CELL_SIZE,
                    CELL_SIZE
                )
                pygame.draw.rect(screen, color, rect)
                pygame.draw.rect(screen, GRID_LINE, rect, 2)

        pygame.display.flip()

if __name__ == "__main__":
    main()