# 🧩 MazeSolver-DFS-BFS: AI Pathfinding Visualizer

A Python-based maze-solving project that uses **Depth-First Search (DFS)** and **Breadth-First Search (BFS)** algorithms to find a path from a start point `A` to a goal point `B` in a text-based maze.  
It also provides an optional **image visualization** of the maze and the explored paths using the **Pillow** library.

---

## 🚀 Features

✅ **DFS & BFS Algorithms:** Compare depth-first and breadth-first approaches.  
✅ **Visual Output:** Generates maze solution images with explored states (using Pillow).  
✅ **Console Visualization:** See the maze and the solution path (`*`) printed in the terminal.  
✅ **Custom Maze Input:** Load any maze text file with walls (`#`), open spaces, `A` (start), and `B` (goal).  
✅ **Error Handling:** Detects missing start/goal points or unsolvable mazes.  

---

## 🧱 Maze Format

The maze is read from a `.txt` file.  
Characters:
- `A` → Start point  
- `B` → Goal point  
- `#` → Wall  
- (space) → Free path  

### Example Maze (`maze4.txt`)
```
##########
#A     #B#
# ### # ##
# #   #  #
# # ### ##
#       ##
##########
```

---

## 🧩 Example Output

After running the program, the console will display something like:

```
=== Solving using DFS (Depth-First Search) ===

██████████
█A*****#B█
█*###*#*██
█*#***#**█
█*#*###*██
█*******██
██████████

States Explored (DFS): 53
Saved image: maze4_dfs.png
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/MazeSolver-DFS-BFS.git
cd MazeSolver-DFS-BFS
```

### 2️⃣ Install Dependencies
Make sure you have Python 3.8+ installed. Then install Pillow (optional but recommended for image output):

```bash
pip install pillow
```

### 3️⃣ Add a Maze File
Create or add a maze text file (for example, `maze4.txt`) in the same directory.

### 4️⃣ Run the Program
```bash
python maze.py maze4.txt
```

---

## 🖼️ Output Images
If Pillow is installed, the program will generate two images:
- `maze4_dfs.png` → shows DFS exploration and path  
- `maze4_bfs.png` → shows BFS exploration and path  

Each image highlights:
- 🟥 Start → Red  
- 🟩 Goal → Green  
- 💛 Path → Yellow  
- 🟧 Explored states → Light red  

---

## 🧠 Algorithms Overview

### Depth-First Search (DFS)
- Explores as far as possible along one branch before backtracking.
- Uses a **stack** (`StackFrontier`).

### Breadth-First Search (BFS)
- Explores all neighbors at the current depth before going deeper.
- Uses a **queue** (`QueueFrontier`).
- Guarantees the **shortest path** in terms of steps.

---

## 📁 Project Structure

```
MazeSolver-DFS-BFS/
│
├── maze.py          # Main Python file (core logic for DFS & BFS)
├── maze4.txt        # Example maze input
├── README.md        # Project documentation
└── (optional output)
    ├── maze4_dfs.png
    └── maze4_bfs.png
```

---

## 🧑‍💻 Author

**Ehtijad Ali Shah**  
AI & Data Science Enthusiast  
[GitHub Profile](https://github.com/your-username) • [LinkedIn](https://linkedin.com/in/your-link)

---

## 🪪 License

This project is licensed under the **MIT License**.  
You’re free to use, modify, and distribute it with attribution.

---

## ⭐ Contribute

If you'd like to improve this project (add A* search, heuristic-based algorithms, or GUI visualization), feel free to **fork** and **submit a pull request**!

---

> “Exploration begins where walls end.” — MazeSolver 🧩
