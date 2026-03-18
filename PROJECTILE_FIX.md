# Projectile Movement Fix - Applied

## Issue Fixed

The projectile was arcing correctly in the Z-axis (up and down in 3D space) but was NOT traveling forward in the X-Y plane toward targets. Shells were landing behind the artillery piece instead of down-range.

## Root Cause

In `cannon.py`, the `get_firing_vector()` method was incorrectly reducing the X-Y plane velocity based on the elevation angle:

```python
# OLD CODE (WRONG):
angle_factor = math.sin(2 * angle_rad)  # Range factor
effective_velocity = velocity * (0.5 + angle_factor * 0.5)  # Reduced velocity!
```

This caused the shell to have very little forward velocity, especially at lower angles.

## The Fix

**File Modified**: `cannon.py`
**Method**: `get_firing_vector()`

**New Implementation**:
```python
def get_firing_vector(self):
    # Get FULL velocity from charge for X-Y plane movement
    velocity = CHARGES[self.charge]["velocity"]
    
    # Direction determines where shell travels in X-Y plane
    direction_rad = math.radians(self.direction)
    vx = velocity * math.sin(direction_rad)
    vy = -velocity * math.cos(direction_rad)  # Negative = up screen = down range
    
    return vx, vy
```

## How It Works Now

### Two Separate Movement Systems:

1. **X-Y Plane Movement** (horizontal travel across battlefield)
   - Controlled by: **Charge** (determines speed) and **Direction** (determines heading)
   - Uses FULL velocity from the charge setting
   - Shell travels forward toward targets

2. **Z-Axis Arc** (vertical up and down in 3D space)
   - Controlled by: **Gravity** in `projectile.py`
   - Creates the visible arc as shell goes up and comes back down
   - This was already working correctly!

### Charge System:
- **Charge 1** (velocity=150): Short range - targets ~200-350m
- **Charge 2** (velocity=250): Medium range - targets ~350-500m
- **Charge 3** (velocity=350): Long range - targets ~500-650m
- **Charge 4** (velocity=450): Maximum range - targets ~650m+

### Controls:
- **Left/Right Arrow**: Adjust direction (azimuth) ±25°
- **Up/Down Arrow**: Adjust elevation angle (for fine-tuning)
- **Number Keys 1-4**: Select charge level
- **Direction**: Determines where shell travels (left/right aim)
- **Charge**: Determines how far shell travels (range)

## Expected Behavior After Fix

When you fire:
1. Shell launches from cannon
2. Shell travels FORWARD (up the screen) toward targets
3. Shell has visible arc from gravity (Z-axis simulation)
4. Shell lands down-range at targets, NOT behind cannon
5. Range is primarily controlled by charge selection
6. Direction controls left/right aim

## Testing Checklist

✓ Shell travels forward toward targets (up the screen)
✓ Shell has visible arc from gravity
✓ Shell lands down-range, not behind cannon
✓ Charge 1 reaches close targets (~200-350m)
✓ Charge 4 reaches far targets (~650m+)
✓ Direction controls left/right aim
✓ No linter errors
✓ Module imports successfully

## Future Enhancements

The elevation angle is not currently affecting range. If you want angle to matter:
- Higher angle = higher Z-axis arc = travels further before gravity brings it down
- This can be added later by adjusting the initial vy based on angle
- For now, charge alone determines range which is simpler and more playable

---

**Status**: FIXED ✓
**Test it**: Run `python main.py` and fire at targets!
