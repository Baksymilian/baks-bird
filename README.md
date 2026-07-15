# Flappy Bird - Pygame OOP

A simple 2D arcade game inspired by the legendary Flappy Bird, built from scratch using Python and the Pygame library. 

This project was developed as a hands-on coding workshop to master Object-Oriented Programming (OOP) principles, understand Game Loop architecture, and implement basic 2D game mechanics.

---

## Features & Mechanics

* **Object-Oriented Design:** Built using independent `Bird` and `Pipe` classes that autonomously manage their state, position, and rendering on the screen.
* **2D Flight Physics:** Implements custom gravity simulation (constant acceleration along the Y-axis) and user-triggered upward jump impulses.
* **Procedural Obstacle Generation:** Pipes spawn in an infinite loop with randomized gap heights using Python's `random` module.
* **Memory Optimization:** Automatically despawns and removes pipe objects from the list once they leave the visible screen area to prevent memory leaks.
* **Fixed Framerate:** Smooth gameplay locked at 60 Frames Per Second (FPS) using `pygame.time.Clock`.

---

## Tech Stack & Concepts

* **Python 3**
* **Pygame** (graphics rendering, keyboard event handling, display window management)
* **OOP Paradigms:** Encapsulation of state within objects, class methods, and instance manipulation.
* **Screen Coordinate System Math:** Handling velocity and position vectors in a coordinate system where `(0,0)` is located at the top-left corner.

---

## Getting Started (Linux / Windows / macOS)

### 1. Prerequisites
Make sure you have Python 3.x and Pygame installed on your machine.

Install Pygame via pip:
```bash
pip install pygame
