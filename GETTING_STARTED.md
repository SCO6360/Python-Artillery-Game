# Getting Started - Artillery Game

## Installation Steps

### 1. Install Python
If you don't have Python installed:
- Download Python 3.8 or later from [python.org](https://www.python.org/downloads/)
- During installation, make sure to check "Add Python to PATH"

### 2. Install Pygame
Open a command prompt or terminal and run:
```bash
pip install pygame
```

Or install from the requirements file:
```bash
pip install -r requirements.txt
```

### 3. Run the Game
```bash
python main.py
```

## Quick Start Guide

### Game Objective
Destroy all targets on the battlefield using your artillery cannon with limited ammunition.

### Controls Overview

**Aiming:**
- `Left/Right Arrow` - Rotate cannon direction (which way it points)
- `Up/Down Arrow` - Adjust elevation angle (arc of shot)
- `1, 2, 3, 4` - Select powder charge (determines range)

**Ammunition:**
- `Tab` or `X` - Toggle between HE (High Explosive) and Smoke rounds
- `Space` - Fire the cannon

**Information:**
- `M` - Toggle map view (shows grid coordinates and target locations)

**Game Control:**
- `R` - Restart (when game over)
- `ESC` - Quit game

### How to Play

1. **Identify Your Target**
   - Press `M` to open the map view
   - Note the grid coordinate of your target (e.g., "T1: A1")
   - Close map with `M`

2. **Select Appropriate Charge**
   - Press `1` for close targets (bottom of screen)
   - Press `2-3` for mid-range targets
   - Press `4` for distant targets (top of screen)

3. **Use Smoke for Ranging**
   - Press `Tab` to select Smoke rounds
   - Fire a smoke round to mark where your shot lands
   - Observe the smoke marker location

4. **Adjust Your Aim**
   - If smoke landed left of target, adjust direction right
   - If smoke landed short, increase angle or charge
   - If smoke landed long, decrease angle or charge

5. **Fire for Effect**
   - Press `Tab` to select HE rounds
   - Fire to destroy the target!

### UI Layout

**Top of Screen:**
- Score
- Targets remaining

**Bottom-Right (Fire Control Panel):**
- Current direction
- Current elevation angle
- Current charge (1-4)

**Bottom-Left (Ammunition Panel):**
- Shells remaining
- Current ammo type (HE or Smoke)

### Tips for Success

- **Use smoke rounds wisely** - They don't destroy targets but help you zero in
- **Each charge is optimized for a range zone** - Don't try to hit close targets with Charge 4
- **The map view is your friend** - Use it to identify target coordinates
- **Make small adjustments** - Artillery is about precision, not speed
- **Walk your fire in** - Fire smoke, adjust, fire smoke again, then commit with HE

### Scoring

- Close targets: 50 points
- Mid-range targets: 100 points
- Far targets: 150 points

### Win Conditions

- **Victory**: Destroy all targets before running out of ammunition
- **Defeat**: Run out of ammunition with targets still remaining

Enjoy your artillery mission, Commander!
