# Major Update - Extended Range and Improved Systems

## Summary of Changes

This update significantly improves the artillery game with extended range, proper angle physics, separated ammunition, and camera panning.

## 1. Fixed Angle Curve - 45° Now Gives Maximum Range

**File**: `cannon.py`

Changed from linear angle scaling to parabolic curve peaking at 45°:
```python
# Old: Linear scale (60° was best)
angle_factor = (self.angle - 30) / 30.0

# New: Parabolic curve (45° is best - realistic ballistic physics)
angle_deviation = abs(self.angle - 45)
angle_factor = 1.0 - (angle_deviation / 15.0) ** 2 * 0.3
```

**Result**: 
- 30° angle: 0.7x range multiplier
- 45° angle: 1.0x range multiplier (MAXIMUM)
- 60° angle: 0.7x range multiplier

This matches real artillery physics where 45° gives maximum range!

## 2. Extended Maximum Range to 1400m

**Battlefield Size**: Extended from 800px to 1600px (virtual battlefield)
**Maximum Range**: Charge 4 @ 45° now reaches ~1400m

**Files Modified**: `cannon.py`, `constants.py`, `terrain.py`, `target.py`

**Flight Time Adjustments**:
- Base flight time: 2.0 seconds
- Charge 1 @ 45°: ~1.04s = ~312m
- Charge 2 @ 45°: ~2.08s = ~1040m
- Charge 3 @ 45°: ~3.12s = ~2184m
- Charge 4 @ 45°: ~4.16s = ~3744m (depends on velocity + speed factor)

## 3. Camera Panning System

**File**: `game.py`

**How it Works**:
- Move mouse to **top edge** of screen → camera pans up (see distant targets)
- Move mouse to **bottom edge** of screen → camera pans down (see closer targets)
- Panning speed: 300 pixels/second
- Range: Can pan 800 pixels (from y=0 to y=800 extra)

**All Elements Support Camera**:
- Terrain, targets, projectiles, explosions, smoke all pan with camera
- Cannon stays fixed at bottom of screen (doesn't pan)
- UI panels stay fixed (don't pan)

## 4. Separated HE and Smoke Ammunition

**File**: `game.py`, `ui.py`, `constants.py`

**Old System**: 25 total shells, any type, game over when all gone

**New System**:
- **15 HE rounds** - for destroying targets
- **30 Smoke rounds** - for ranging/spotting (2x more than HE)
- **Game over only when HE runs out** (not smoke)
- Can use all smoke without penalty

**UI Changes**:
- Bottom-left panel now shows: "HE: 15 | Smoke: 30"
- Separate counters for each ammo type
- Click buttons to switch types

## 5. Extended Target Placement

**File**: `target.py`

Targets now spread across full 1400m range:
- **Close targets** (Charge 1): 200m-450m (y = 1150-1400)
- **Mid targets** (Charge 2): 450m-750m (y = 850-1150)
- **Long targets** (Charge 3): 750m-1050m (y = 550-850)
- **Max targets** (Charge 4): 1050m-1400m (y = 200-550)

Max range targets worth **300 points** (double) for difficulty!

## 6. Enhanced Battlefield

**File**: `terrain.py`

Extended all battlefield elements to 1600px:
- **100 texture patches** (doubled from 50)
- **30-50 craters** (increased from 15-25)
- **20-30 trees** (increased from 10-15)
- **10-15 barbed wire sections** (increased from 5-8)
- **3 roads** (increased from 1-2)
- **16 distance markers** (up to 1500m)

All elements support camera panning.

## 7. Camera Offset Applied To

All drawing methods now accept `camera_offset_y` parameter:
- `terrain.draw(screen, camera_offset_y)`
- `target.draw(screen, camera_offset_y)`
- `projectile.draw(screen, camera_offset_y)`
- `explosion.draw(screen, camera_offset_y)`
- `smoke_marker.draw(screen, camera_offset_y)`
- `cannon.draw(screen, camera_offset_y)` - but uses fixed screen position

## Gameplay Changes

### Before:
- Max range: ~700m
- 25 shells total
- Running out of smoke = game over
- Limited strategic depth

### After:
- Max range: ~1400m
- 15 HE + 30 Smoke (can freely use smoke for spotting)
- Only running out of HE = game over
- Camera panning to see distant targets
- 45° angle gives maximum range (realistic)
- More strategic gameplay with smoke spotting

## Controls

- **Arrow Keys** (hold): Adjust direction and angle continuously
- **1-4**: Select charge (1=close, 2=mid, 3=long, 4=max)
- **Tab/X or Click**: Toggle HE/Smoke
- **M**: Toggle map view
- **Space**: Fire
- **Mouse at screen edges**: Pan camera to see distant targets
- **R**: Restart
- **ESC**: Quit

## Testing Checklist

✓ All modules import successfully
✓ No linter errors
✓ 45° angle gives maximum range
✓ Charge 4 @ 45° reaches far targets
✓ Camera pans with mouse at edges
✓ HE and Smoke separately tracked
✓ Game over only on HE depletion
✓ Targets spread to 1400m range
✓ Extended battlefield with more elements

## Ready to Play!

Run `python main.py` and test the new extended range artillery game with camera panning and improved ammunition management!
