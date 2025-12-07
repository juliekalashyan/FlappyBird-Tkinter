# Flappy Bird Lite (Python Tkinter)

A simple and fun **Flappy Bird clone** built using **Python** and **Tkinter**.
This lightweight version includes smooth bird physics, randomly generated pipes, scoring, and a full game-over screen with time tracking.

---

## 🎮 Features

* Smooth bird movement with gravity & jump physics
* Randomly generated pipes
* Real-time **timer** (MM:SS)
* Score counter
* Collision detection
* Game Over screen with:

  * Final Score
  * Total Time
* Beginner-friendly and easy to customize

---

## 💻 Technologies Used

* Python 3
* Tkinter
* Random module

---

## 🚀 How to Run

1. Install Python 3 if you don't have it already
2. Download or clone the project:

```
git clone https://github.com/your-username/flappy-bird-lite.git
```

3. Open the project folder:

```
cd flappy-bird-lite
```

4. Run the game:

```
python flappy_bird.py
```

---

## 🎯 Controls

| Key      | Action |
| -------- | ------ |
| Spacebar | Jump   |

---

## 🧩 Project Structure

```
.
├── flappy_bird.py
└── README.md
```

---

## 📘 Code Overview

The game uses:

* A Tkinter `Canvas` to draw bird & pipes
* Gravity and velocity for movement
* Random module for pipe generation
* `after()` loops for the game update & timer
* Collision detection with rectangles

---

## 📄 License

Free to use, modify, and learn from.
