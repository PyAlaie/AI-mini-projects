import numpy as np
import random 
import heapq

class LightsOut:
    def __init__(self, size=5):
        self.size = size
        self.grid = np.ones(shape=(size,size))

    def load(self, grid:np.array):
        self.grid = grid
        self.size = len(grid)

    def toggle(self, i, j):
        if i >= self.size or j >= self.size or i < 0 or j < 0:
            raise ValueError("index out of bound!")
        
        directions = [
            (-1, 0),   
            (0, -1),    
            (0, 0),    
            (0, 1),    
            (1, 0),
        ]

        for di, dj in directions:
            ni, nj = i + di, j + dj
            if 0 <= ni < self.size and 0 <= nj < self.size:
                self.grid[ni][nj] *= -1

    def scrumble(self, steps=10):
        indecies = random.choices(range(0, self.size ** 2), k=steps)

        for index in indecies:
            i = index // self.size
            j = index % self.size

            self.toggle(i,j)

    def is_solved(self):
        return sum(sum(self.grid)) == self.size ** 2

    def __str__(self):
        return str(self.grid)


class A_Star:
    def __init__(self, game:LightsOut):
        self.game = game

    def huristic(self, grid):
        res = 0

        star_score = 0

        for i in range(self.game.size):
            for j in range(self.game.size):
                if grid[i][j] == -1:
                    res += 1

        res -= star_score  
        return res
    
    def trun_to_hashable(self, game:LightsOut):
        return tuple(game.grid.flatten())
    
    def back_to_game(self, hashable):
        return np.array(hashable).reshape(self.game.size, self.game.size)

    def search(self):
        best_cost = {}
        number_of_searched_nodes = 1
        
        frontier = []
        heapq.heappush(
            frontier,
            (self.huristic(self.game.grid), 0, self.trun_to_hashable(self.game), [])
        )

        path_cost = float("inf")
        actions = []

        while frontier:
            number_of_searched_nodes += 1
            huristic, cost_so_far, state, actions_taken = heapq.heappop(frontier)

            temp_game = LightsOut()
            temp_game.load(self.back_to_game(state))
            if temp_game.is_solved():
                return path_cost, actions, number_of_searched_nodes
            
            for i in range(self.game.size):
                for j in range(self.game.size):
                    
                    if (i,j) in actions_taken:
                        continue

                    directions = [
                        (-1, 0),   
                        (0, -1),    
                        (0, 0),    
                        (0, 1),    
                        (1, 0),
                    ]

                    should_pass = True
                    for di, dj in directions:
                        ni, nj = i + di, j + dj
                        if 0 <= ni < temp_game.size and 0 <= nj < temp_game.size and temp_game.grid[ni][nj] == -1:
                            should_pass = False
                            break
                    
                    if should_pass:
                        continue

                    temp_game.load(self.back_to_game(state))
                    temp_game.toggle(i,j)
                    
                    temp_cost = cost_so_far + 1
                    temp_huristic = self.huristic(temp_game.grid)
                    temp_state = self.trun_to_hashable(temp_game)
                    
                    if best_cost.get(temp_state, float("inf")) > temp_cost:
                        best_cost[temp_state] = cost_so_far
                        heapq.heappush(
                            frontier,
                            (temp_cost + temp_huristic, temp_cost, temp_state, actions_taken + [(i,j)])
                        )
                    
        return path_cost, actions, number_of_searched_nodes

if __name__ == "__main__":
    game = LightsOut(size=5)
    game.scrumble(10)
    print(game)
    solver = A_Star(game)
    cost, actions, a = solver.search()

    print("number of seached nodes:", a)
    print("cost:", cost)
    print('=====')

    for action in actions:
        print(game)
        game.toggle(action[0], action[1])
        input()
    print(game)
