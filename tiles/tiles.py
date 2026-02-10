import numpy as np
import random
import heapq

class Tiles:
    def __init__(self, size=4):
        self.size = size
        self.grid = np.array(range(size**2))

    def apply_action(self, action):
        """
            1: up
            -1: down
            2: left
            -2: right
        """
        idx = np.where(self.grid == 0)[0][0]
        row, col = divmod(idx, self.size)

        target = None
        if action == 1 and row > 0:          # up
            target = idx - self.size
        elif action == -1 and row < self.size-1:        # down
            target = idx + self.size
        elif action == 2 and col > 0:        # left
            target = idx - 1
        elif action == -2 and col < self.size-1:        # right
            target = idx + 1
        
        if target is not None:
            target = int(target)
            self.grid[idx], self.grid[target] = self.grid[target], self.grid[idx]

    def is_solved(self):
        return all(sorted(self.grid.flatten()) == self.grid.flatten())
    
    def scrumble(self, steps=10):
        last_chosen = None
        for _ in range(steps):
            while 1:
                r = random.choice([-1,-2,1,2])
                
                if last_chosen is None or r != -last_chosen:
                    last_chosen = r
                    self.apply_action(r)
                    break
                
    def load(self, grid:np.array, size):
        self.grid = grid.flatten()
        self.size = size

    def __str__(self):
        return str(self.grid)

    

class A_Star:
    def __init__(self, game:Tiles):
        self.game = game

    def huristic_misplaced_tiles(self, grid):
        count = 0
        for i, tile in enumerate(grid):
            if tile != 0 and tile != i:
                count += 1
        return count
    
    def huristic_manhattan(self, grid):
        distance = 0
        for idx, tile in enumerate(grid):
            if tile == 0:
                continue

            goal_row, goal_col = divmod(tile, 4)
            cur_row, cur_col = divmod(idx, 4)

            distance += abs(goal_row - cur_row) + abs(goal_col - cur_col)

        return distance
    
    def trun_to_hashable(self, game:Tiles):
        return tuple(game.grid)
    
    def back_to_game(self, hashable):
        return np.array(hashable)

    def search(self):
        huristic_func = self.huristic_manhattan

        best_cost = {}
        number_of_searched_nodes = 1
        
        frontier = []
        heapq.heappush(
            frontier,
            (huristic_func(self.game.grid), 0, self.trun_to_hashable(self.game), [])
        )

        path_cost = float("inf")
        actions = []

        while frontier:
            number_of_searched_nodes += 1
            huristic, cost_so_far, state, actions_taken = heapq.heappop(frontier)

            temp_game = Tiles()
            temp_game.load(self.back_to_game(state), self.game.size)
            
            if temp_game.is_solved():
                if path_cost > cost_so_far:
                    path_cost = cost_so_far
                    actions = actions_taken
                    return path_cost, actions, number_of_searched_nodes
                continue

            if cost_so_far > path_cost:
                continue
            
            for action in [1,2,-1,-2]:
                temp_game.load(self.back_to_game(state), self.game.size)
                temp_game.apply_action(action)

                temp_cost = cost_so_far + 1
                temp_huristic = huristic_func(temp_game.grid)
                temp_state = self.trun_to_hashable(temp_game)
                
                if best_cost.get(temp_state, float("inf")) > temp_cost:
                    best_cost[temp_state] = cost_so_far
                    heapq.heappush(
                        frontier,
                        (temp_cost + temp_huristic, temp_cost, temp_state, actions_taken + [action])
                    )
            
        return path_cost, actions, number_of_searched_nodes
    

if __name__ == "__main__":
    tiles = Tiles()
    tiles.scrumble(40)
    solver = A_Star(tiles)
    cost, actions, a = solver.search()

    print("number of searched nodes:", a)
    print("cost:", cost)
    print('=====')

    for action in actions:
        print(tiles)
        tiles.apply_action(action)
        input()
    print(tiles)

    # print(tiles.is_done())