# 🏓 Ping Pong – Pygame Edition

A simple yet fun **Ping Pong (Pong)** game built using **Python** and **Pygame**.  
This project allows you to play against the computer or a friend, with dynamic menus and configurable game modes (Best of 3, 5, or 7).


# 🏓 Ping Pong – Pygame Edition

A simple yet fun **Ping Pong (Pong)** game built using **Python** and **Pygame**.
This project allows you to play against the computer or a friend, with dynamic menus and configurable game modes (Best of 3, 5, or 7).

---

## 🎮 Features

- Single-player and two-player modes
- Multiple round options: *Best of 3*, *Best of 5*, and *Best of 7*
- Smooth paddle and ball physics
- Sound effects for ball collisions and scoring
- Clean, menu-based UI for game mode selection
- Modular code with clear separation of logic (game engine, assets, UI)

---

## 🧩 File Structure

```
ping-pong/
│
├── main.py               # Entry point for the game
├── game/
│   ├── game_engine.py    # Core game logic and state management
│   ├── paddle.py         # Paddle class implementation
│   └── ball.py           # Ball class implementation
│
├── sounds/
│   ├── paddle_hit.wav
│   ├── score.wav
│   └── wall_bounce.wav
│
├── requirements.txt      # Dependencies
└── README.md             # Project documentation
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```powershell
git clone https://github.com/Srihari-bharadwaj/ping-pong.git
cd ping-pong
```

---

### 2️⃣ Install dependencies

```powershell
pip install -r requirements.txt
```

▶️ How to Play

Start the Game

```powershell
python main.py
```

Controls

- W – Move Up
- S – Move Down

Menu

At the start, you can choose:

- Round Type: Best of 3 / Best of 5 / Best of 7

The game automatically tracks the winner of each round and declares the overall winner.

🧠 Project Highlights

- Improved logic to correctly handle Best of N rounds (e.g., Best of 3 means first to win 2 rounds).
- Clean, object-oriented architecture for easy expansion.
- Works seamlessly on Windows, macOS, and Linux.

🧑‍💻 Contributing

Pull requests are welcome!
If you find bugs or have suggestions, feel free to open an issue or fork the repo.

🪪 License

This project is licensed under the MIT License.

