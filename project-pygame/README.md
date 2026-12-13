# 🎮 Maze Runner

> **One sentence:** Navigate a 2D grid maze, collect gold orbs, dodge patrolling guards, and reach the green exit within 75 seconds across 3 lives.

**Tool:** Pygame · **Made by:** Durka (711726UCY116) · **Event:** Buildathon 2

## 🕹️ How to play
| Key | Action |
|---|---|
| ← → ↑ ↓ (or W A S D) | Move |
| SPACE | Start / restart |

## ✨ Features
- **20x15 Grid Maze & Collision:** Smooth X and Y wall collision with a green exit portal (`E`).
- **Gold Orbs & Scoring:** Collect gold orbs (`+10` points each) plus a completion bonus (`+50` + remaining time bonus) on escaping.
- **Patrolling Guards, 3 Lives & 75s Timer:** Horizontal and vertical patrolling guards with 3 lives, a `75s` (`1:15`) countdown timer, and a low-time alert under 10 seconds.

## ▶️ How to run
```powershell
# Install the library this game needs
pip install -r requirements.txt

# Start the game (a window opens)
python game.py