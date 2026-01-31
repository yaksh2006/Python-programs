from collections import deque

class MazeProblem:
    def __init__(self, maze, start, goal):
        self.maze = maze
        self.start = start
        self.goal = goal
        self.rows = len(maze)
        self.cols = len(maze[0])

    def goal_test(self, state):
        return state == self.goal

    def actions(self, state):
        (x, y) = state
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # right, down, left, up
        result = []
        for dx, dy in directions:
            new_x, new_y = x + dx, y + dy
            if 0 <= new_x < self.rows and 0 <= new_y < self.cols and self.maze[new_x][new_y] == 0:
                result.append((new_x, new_y))
        return result

    def result(self, state, action):
        return action


def breadth_first_search(problem):
    node = (problem.start, [problem.start])  # (state, path)
    if problem.goal_test(node[0]):
        return node[1]

    frontier = deque([node])  # queue
    explored = set()

    while frontier:
        state, path = frontier.popleft()
        explored.add(state)

        for action in problem.actions(state):
            child_state = problem.result(state, action)
            if child_state not in explored and all(child_state != n[0] for n in frontier):
                child_path = path + [child_state]
                if problem.goal_test(child_state):
                    return child_path
                frontier.append((child_state, child_path))
    return None


if __name__ == "__main__":
    print("Enter Maze Dimensions: ")
    rows = int(input("Rows: "))
    cols = int(input("Cols: "))

    print("Enter Maze (0 = free cell, 1 = wall):")
    maze = []
    for i in range(rows):
        row = list(map(int, input(f"Row {i+1}: ").split()))
        if len(row) != cols:
            print("Error: Row must have exactly", cols, "values")
            exit()
        maze.append(row)

    start = tuple(map(int, input("Enter start position (row col): ").split()))
    goal = tuple(map(int, input("Enter goal position (row col): ").split()))

    problem_instance = MazeProblem(maze, start, goal)
    solution_path = breadth_first_search(problem_instance)

    if solution_path:
        print("Solution Path:", solution_path)
    else:
        print("No path found")
