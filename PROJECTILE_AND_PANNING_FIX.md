# Projectile Fix and Camera Panning Update

## Summary

Fixed critical projectile boundary bug that prevented shells from firing, and added full 2D camera panning with clickable scroll arrows.

## Issues Fixed

### 1. Projectile Boundary Bug (CRITICAL)

**Problem**: Projectile appeared to land immediately under the gun without traveling.

**Root Cause**: The boundary check in `projectile.py` line 52 was comparing against `SCREEN_HEIGHT` (800) instead of the world height (1600). Since projectiles start at world y=1520, they immediately failed the boundary check and deactivated.

**Fix**:
- Added `WORLD_HEIGHT = 1600` constant in `constants.py`
- Changed projectile boundary check from `self.y > SCREEN_HEIGHT` to `self.y > WORLD_HEIGHT`

### 2. No Horizontal Panning

**Problem**: Targets spread across ±653 pixels at max range, but camera couldn't pan left/right to see them.

**Solution**: Added full horizontal camera panning system.

## New Features

### 1. Horizontal Camera Panning

**File**: `game.py`

Added camera_x tracking:
```python
self.camera_x = 0  # Horizontal camera position
self.min_camera_x = -300  # Can pan left
self.max_camera_x = 300   # Can pan right
```

Updated `world_to_screen()`:
```python
screen_x = world_x - self.camera_x  # Apply horizontal offset
screen_y = world_y - self.camera_y  # Apply vertical offset
```

**Controls**:
- Mouse at left edge or A key → pan left
- Mouse at right edge or D key → pan right
- Mouse at top edge or W key → pan up
- Mouse at bottom edge or S key → pan down

### 2. Left/Right Scroll Arrows

**File**: `ui.py`

Added arrows at screen edges:
- **Left arrow** at x=30, y=center (appears when can scroll left)
- **Right arrow** at x=width-30, y=center (appears when can scroll right)
- **Top arrow** at x=center, y=30 (appears when can scroll up)
- **Bottom arrow** at x=center, y=height-30 (appears when can scroll down)

All arrows have:
- Semi-transparent dark background circle
- Blue triangle pointer
- White outline

### 3. Clickable Scroll Arrows

**File**: `ui.py` - new method `check_arrow_click()`

Click detection using circle radius check:
```python
if (mx - arrow_x) ** 2 + (my - arrow_y) ** 2 < 20 ** 2:
    return direction
```

**File**: `game.py` - click handling

Clicking arrows moves camera 100 pixels instantly in that direction.

## Files Modified

1. **constants.py**:
   - Added `WORLD_HEIGHT = 1600`

2. **projectile.py**:
   - Fixed boundary check to use `WORLD_HEIGHT`
   - Updated `Projectile.draw()` to accept and use `camera_x`
   - Updated `Explosion.draw()` to accept and use `camera_x`
   - Updated `SmokeMarker.draw()` to accept and use `camera_x`
   - All apply horizontal offset for rendering

3. **game.py**:
   - Added `camera_x`, `min_camera_x`, `max_camera_x`
   - Updated `world_to_screen()` to apply both camera_x and camera_y
   - Added horizontal scrolling in `update()` (A/D keys + mouse edges)
   - Added arrow click detection in `handle_input()`
   - Pass both camera_x and camera_y to all draw calls

4. **cannon.py**:
   - Updated `draw()` to accept `camera_x, camera_y`
   - Apply horizontal offset
   - Check both horizontal and vertical visibility

5. **target.py**:
   - Updated `draw()` to accept `camera_x, camera_y`
   - Apply horizontal offset
   - Check both horizontal and vertical visibility

6. **terrain.py**:
   - Updated main `draw()` to accept `camera_x, camera_y`
   - Updated `draw_roads()` to apply horizontal offset
   - Updated `draw_trees()` to apply horizontal offset  
   - Updated `draw_barbed_wire()` to apply horizontal offset
   - All terrain elements, craters, distance markers use horizontal offset
   - Visibility checking for both axes

7. **ui.py**:
   - Updated `draw_scroll_arrows()` signature to include camera_x parameters
   - Added left/right arrow rendering
   - Added `check_arrow_click()` method for all 4 directions

## Camera System

### Coordinate System

**World Coordinates**:
- Width: 1200 pixels (matches screen, centered at cannon x=600)
- Height: 1600 pixels (y: 0 to 1600)
- Cannon: (600, 1520)
- Targets: spread across battlefield

**Screen Coordinates**:
- Viewport: 1200x800 pixels
- Shows slice of world based on camera position

**Camera Bounds**:
- Vertical: camera_y from 0 to 800
  - 0: see world y=0 to y=800 (far targets)
  - 720: see world y=720 to y=1520 (default, cannon at bottom)
  - 800: see world y=800 to y=1600 (close range)
- Horizontal: camera_x from -300 to 300
  - -300: panned left to see left targets
  - 0: centered (default)
  - 300: panned right to see right targets

### Conversion Formula
```python
screen_x = world_x - camera_x
screen_y = world_y - camera_y
```

## Controls

### Keyboard
- **Arrow Keys**: Adjust cannon direction and angle
- **W**: Scroll up (see distant targets)
- **S**: Scroll down (see close targets)
- **A**: Scroll left (see left targets)
- **D**: Scroll right (see right targets)
- **1-4**: Select charge
- **Space**: Fire
- **Tab/X**: Toggle HE/Smoke
- **M**: Map view
- **R**: Restart
- **ESC**: Quit

### Mouse
- **Top edge**: Scroll up
- **Bottom edge**: Scroll down
- **Left edge**: Scroll left
- **Right edge**: Scroll right
- **Click scroll arrows**: Jump 100 pixels in that direction
- **Click ammo buttons**: Select HE or Smoke

## Testing Results

- Game launches without errors
- Projectile fires forward and travels downrange (not stuck under gun!)
- Can pan left/right with mouse edges or A/D keys
- Can pan up/down with mouse edges or W/S keys
- Scroll arrows appear when panning is available
- Clicking arrows scrolls camera instantly
- Targets spread across fire fan are now fully visible
- All terrain elements pan smoothly
- No linter errors

## Performance

Added visibility checks to all draw methods:
- Only draw objects within screen bounds + margin
- Check both horizontal and vertical visibility
- Improves performance with extended battlefield

## Ready to Play!

All critical bugs fixed, full 2D panning implemented, intuitive controls with visual feedback. The game now supports the full 1400m range with targets spread across the ±25° fire fan!
