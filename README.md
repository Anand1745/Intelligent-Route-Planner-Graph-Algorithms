# 🚀 Intelligent Route Planner Using Graph Algorithms

## 📌 Project Overview

The **Intelligent Route Planner Using Graph Algorithms** is a Data Structures and Algorithms (DSA) project that finds the shortest route between locations using graph-based pathfinding techniques.

The project models locations as **nodes (vertices)** and roads as **weighted edges**, then applies **Dijkstra's Algorithm** to determine the optimal route between a source and destination.

This project demonstrates the practical use of Graph Theory in navigation systems, logistics optimization, transportation networks, delivery applications, and route planning software.

---

## 🎯 Problem Statement

Finding the shortest and most efficient route between two locations is a common problem in transportation and logistics.

Manually evaluating multiple routes becomes difficult as the number of locations increases.

This project solves the problem by:

* Representing locations as graph nodes
* Representing roads as weighted edges
* Using Dijkstra's Algorithm to compute the shortest path
* Displaying route distance and traversal information

---

## 🌍 Real-World Applications

* Google Maps Navigation
* Uber Route Optimization
* Ola Ride Planning
* Swiggy Delivery Routing
* Zomato Delivery Networks
* Logistics & Supply Chain Management
* Emergency Response Systems
* Smart Transportation Systems

---

## 🛠️ Technologies Used

* Python 3
* Graph Data Structure
* Adjacency List Representation
* BFS (Breadth First Search)
* DFS (Depth First Search)
* Dijkstra's Algorithm
* Priority Queue (Min Heap)
* NetworkX
* Matplotlib

---

## 📚 DSA Concepts Implemented

### Graphs

Locations are represented as nodes.

### Adjacency List

Efficient graph representation for sparse graphs.

### BFS (Breadth First Search)

Level-by-level traversal of graph nodes.

### DFS (Depth First Search)

Depth-based traversal of graph nodes.

### Dijkstra's Algorithm

Computes shortest path from source to destination.

### Priority Queue (Min Heap)

Efficient selection of the next node with minimum distance.

---

## 🏗️ Project Architecture

```text
User Input
(Source, Destination)
         │
         ▼
Graph Creation
         │
         ▼
Adjacency List Storage
         │
         ▼
BFS / DFS Traversal
         │
         ▼
Dijkstra Algorithm
         │
         ▼
Shortest Path Computation
         │
         ▼
Route Reconstruction
         │
         ▼
Route Summary
         │
         ▼
Graph Visualization
```

---

## 📂 Project Structure

```text
Intelligent-Route-Planner-Graph-Algorithms/
│
├── data/
│
├── src/
│
├── outputs/
│
├── images/
│   └── graph_visualization.png
│
├── docs/
│
├── README.md
├── requirements.txt
├── .gitignore
└── main.py
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/Anand1745/Intelligent-Route-Planner-Graph-Algorithms.git
```

### Move Into Project Directory

```bash
cd Intelligent-Route-Planner-Graph-Algorithms
```

### Install Dependencies

```bash
pip install networkx matplotlib
```

---

## ▶️ Run the Project

Windows

```bash
python main.py
```

Linux / Mac

```bash
python3 main.py
```

---

## 📋 Sample Input

```text
Enter Source: A
Enter Destination: F
```

---

## 📤 Sample Output

```text
Adjacency List:

A -> [('B', 4), ('C', 2)]
B -> [('A', 4), ('D', 5)]
C -> [('A', 2), ('D', 8), ('E', 10)]
D -> [('B', 5), ('C', 8), ('E', 2), ('F', 6)]
E -> [('C', 10), ('D', 2), ('F', 3)]
F -> [('D', 6), ('E', 3)]

BFS Traversal:
A B C D E F

DFS Traversal:
A B D C E F

===== ROUTE SUMMARY =====

Shortest Path:
A -> B -> D -> E -> F

Total Distance:
14 km
```

---

## 📊 Graph Visualization

The project generates a graphical representation of the city network showing:

* Locations as Nodes
* Roads as Edges
* Distances as Edge Weights

Example:

```text
A ---- B
|      |
|      |
C ---- D
 \    /
  \  /
   E
   |
   F
```

---

## 🔍 Time Complexity Analysis

### BFS

```text
O(V + E)
```

### DFS

```text
O(V + E)
```

### Dijkstra Algorithm

Using Min Heap:

```text
O((V + E) log V)
```

Where:

* V = Number of Vertices
* E = Number of Edges

---

## 🚀 Future Enhancements

* Real City Dataset Integration
* Travel Time Optimization
* Traffic-Based Routing
* A* Search Algorithm
* Multiple Route Suggestions
* Route Report Generation
* GUI-Based Interface
* GPS Integration
* Interactive Maps

---

## 🎓 Learning Outcomes

Through this project I learned:

* Graph Data Structures
* Adjacency Lists
* BFS Traversal
* DFS Traversal
* Dijkstra's Algorithm
* Priority Queues
* Route Optimization
* Network Visualization
* Real-World Applications of DSA

---

## 👨‍💻 Author

**Anand Ramesh**

B.Tech Student | DSA Enthusiast | Software Development Learner

GitHub: https://github.com/Anand1745

---

## ⭐ If you found this project useful

Give this repository a star ⭐ and feel free to explore the code.
