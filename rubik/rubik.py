import magiccube
import heapq

class A_star:
    def __init__(self, cube:magiccube.Cube):
        self.cube = cube
        self.solved_cube = magiccube.Cube(3, 'YYYYYYYYYRRRRRRRRRGGGGGGGGGOOOOOOOOOBBBBBBBBBWWWWWWWWW')

    def huristic(self, cube:magiccube.Cube):
        res = 0
        solved_cube = self.solved_cube
        for coord, piece in cube.get_all_pieces().items():
            correct_coord,_ = solved_cube.find_piece(str(piece))
            if coord != correct_coord:
                res += 1
        
        return res

    def search(self):
        "returns a sequence of actions to solve the cube"

        best_cost = {}
        number_of_searched_nodes = 1

        cube_state = self.cube.get()
        best_cost[cube_state] = 0
        
        frontier = []
        heapq.heappush(
            frontier,
            (self.huristic(self.cube), 0, cube_state, [])
        )

        cube = magiccube.Cube(3)

        while frontier:
            number_of_searched_nodes += 1
            huristic, cost_so_far, cube_state, actions_taken = heapq.heappop(frontier)

            cube.set(cube_state)
            if cube.is_done():
                return cost_so_far, actions_taken, number_of_searched_nodes 

            moves = ["R", "R'", "L", "L'", "U", "U'", "D", "D'", "F", "F'", "B", "B'"]
            for move in moves:
                cube.set(cube_state)
                cube.rotate(move)
                temp_state = cube.get()
                
                temp_cost = cost_so_far + 1
                temp_huristic = self.huristic(cube)
                
                if best_cost.get(temp_state, float("inf")) > temp_cost:
                    best_cost[cube_state] = cost_so_far
                    heapq.heappush(
                        frontier,
                        (temp_cost + temp_huristic, temp_cost, temp_state, actions_taken + [move])
                    )

            
        return float("inf"), [], number_of_searched_nodes


if __name__ == "__main__":
    cube = magiccube.Cube(3, 'YYYYYYYYYRRRRRRRRRGGGGGGGGGOOOOOOOOOBBBBBBBBBWWWWWWWWW')
    move = cube.scramble(6)
    print(cube)
    solver = A_star(cube)
    cost, actions, a = solver.search()

    print("number of seached nodes:", a)
    print("cost:", cost)
    print('=====')

    for action in actions:
        cube.rotate(action)
        print(cube)
        input()