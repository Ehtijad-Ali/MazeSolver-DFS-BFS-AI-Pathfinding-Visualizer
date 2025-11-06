# maze.py
import sys
import os

# Try to import Pillow; if missing, we'll still allow the program to run (no images).
try:
    from PIL import Image, ImageDraw
    PIL_AVAILABLE = True
except Exception:
    PIL_AVAILABLE = False

class Node:
    def __init__(self, state, parent, action):
        self.state = state
        self.parent = parent
        self.action = action

class StackFrontier:
    def __init__(self):
        self.frontier = []

    def add(self, node):
        self.frontier.append(node)

    def contains_state(self, state):
        return any(node.state == state for node in self.frontier)

    def empty(self):
        return len(self.frontier) == 0

    def remove(self):
        if self.empty():
            raise Exception("empty frontier")
        node = self.frontier[-1]
        self.frontier = self.frontier[:-1]
        return node

class QueueFrontier(StackFrontier):
    def remove(self):
        if self.empty():
            raise Exception("empty frontier")
        node = self.frontier[0]
        self.frontier = self.frontier[1:]
        return node

class Maze:
    def __init__(self, filename):
        # Read file and set height and width of maze
        with open(filename, 'r') as f:
            contents = f.read()

        # Validate start and goal
        if contents.count("A") != 1:
            raise Exception("maze must have exactly one start point 'A'")
        if contents.count("B") != 1:
            raise Exception("maze must have exactly one goal point 'B'")

        # Determine height and width of maze
        contents = contents.splitlines()
        self.height = len(contents)
        self.width = max(len(line) for line in contents)

        # Keep track of walls
        self.walls = []
        for i in range(self.height):
            row = []
            for j in range(self.width):
                try:
                    ch = contents[i][j]
                except IndexError:
                    ch = " "
                if ch == "A":
                    self.start = (i, j)
                    row.append(False)
                elif ch == "B":
                    self.goal = (i, j)
                    row.append(False)
                elif ch == " ":
                    row.append(False)
                else:
                    row.append(True)
            self.walls.append(row)

        self.solution = None
        self.explored = set()
        self.num_explored = 0

    def print_maze(self):
        """Print the maze to the console (uses '*' for solution path)."""
        solution = self.solution[1] if self.solution is not None else None
        print()
        for i, row in enumerate(self.walls):
            for j, col in enumerate(row):
                if col:
                    print("█", end="")
                elif (i, j) == self.start:
                    print("A", end="")
                elif (i, j) == self.goal:
                    print("B", end="")
                elif solution is not None and (i, j) in solution:
                    print("*", end="")
                else:
                    print(" ", end="")
            print()
        print()

    def neighbors(self, state):
        row, col = state
        candidates = [
            ("up", (row - 1, col)),
            ("down", (row + 1, col)),
            ("left", (row, col - 1)),
            ("right", (row, col + 1))
        ]

        result = []
        for action, (r, c) in candidates:
            if 0 <= r < self.height and 0 <= c < self.width and not self.walls[r][c]:
                result.append((action, (r, c)))
        return result

    def solve(self, use_bfs=False):
        """Finds a solution to the maze using DFS (default) or BFS (use_bfs=True)."""
        self.num_explored = 0
        start = Node(state=self.start, parent=None, action=None)

        frontier = QueueFrontier() if use_bfs else StackFrontier()
        frontier.add(start)
        self.explored = set()

        while True:
            if frontier.empty():
                raise Exception("no solution")

            node = frontier.remove()
            self.num_explored += 1

            if node.state == self.goal:
                actions = []
                cells = []
                while node.parent is not None:
                    actions.append(node.action)
                    cells.append(node.state)
                    node = node.parent
                actions.reverse()
                cells.reverse()
                self.solution = (actions, cells)
                return

            self.explored.add(node.state)

            for action, state in self.neighbors(node.state):
                if not frontier.contains_state(state) and state not in self.explored:
                    child = Node(state=state, parent=node, action=action)
                    frontier.add(child)

    def output_image(self, filename, show_solution=True, show_explored=False):
        """Save a visual image of the maze. Requires Pillow."""
        if not PIL_AVAILABLE:
            raise Exception("Pillow is not installed. Install it with: pip install pillow")

        cell_size = 50
        cell_border = 2
        img = Image.new("RGBA", (self.width * cell_size, self.height * cell_size), "black")
        draw = ImageDraw.Draw(img)
        solution = self.solution[1] if self.solution is not None else None

        for i, row in enumerate(self.walls):
            for j, col in enumerate(row):
                if col:
                    fill = (40, 40, 40)
                elif (i, j) == self.start:
                    fill = (255, 0, 0)
                elif (i, j) == self.goal:
                    fill = (0, 171, 28)
                elif solution is not None and show_solution and (i, j) in solution:
                    fill = (220, 235, 113)
                elif show_explored and (i, j) in self.explored:
                    fill = (212, 97, 85)
                else:
                    fill = (237, 240, 252)

                draw.rectangle(
                    [(j * cell_size + cell_border, i * cell_size + cell_border),
                     ((j + 1) * cell_size - cell_border, (i + 1) * cell_size - cell_border)],
                    fill=fill
                )

        img.save(filename)


def main():
    if len(sys.argv) != 2:
        print("Usage: python maze.py maze.txt")
        sys.exit(1)

    filename = sys.argv[1]
    if not os.path.exists(filename):
        print(f"File not found: {filename}")
        sys.exit(1)

    base_name = os.path.splitext(os.path.basename(filename))[0]

    # DFS
    print("=== Solving using DFS (Depth-First Search) ===")
    try:
        m = Maze(filename)
        m.solve(use_bfs=False)
        m.print_maze()
        print("States Explored (DFS):", m.num_explored)
        if PIL_AVAILABLE:
            out = f"{base_name}_dfs.png"
            m.output_image(out, show_explored=True)
            print("Saved image:", out)
        else:
            print("Pillow not available — image not saved. Install with: pip install pillow")
    except Exception as e:
        print("Error during DFS:", e)

    print()

    # BFS
    print("=== Solving using BFS (Breadth-First Search) ===")
    try:
        m = Maze(filename)
        m.solve(use_bfs=True)
        m.print_maze()
        print("States Explored (BFS):", m.num_explored)
        if PIL_AVAILABLE:
            out = f"{base_name}_bfs.png"
            m.output_image(out, show_explored=True)
            print("Saved image:", out)
        else:
            print("Pillow not available — image not saved. Install with: pip install pillow")
    except Exception as e:
        print("Error during BFS:", e)


if __name__ == "__main__":
    main()
