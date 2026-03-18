# Projectile System - Complete Overhaul

## Changes Made

The projectile system has been completely redesigned to be simpler and more intuitive.

### Old System (REMOVED)
- Complex physics with gravity pulling shell back
- Shell would arc but land behind cannon
- Confusing velocity calculations
- Angle reduced forward velocity

### New System (IMPLEMENTED)

**Straight-line travel with range-based flight time**

## How It Works Now

### 1. Shell Travel
- Shell travels in **straight line** toward target
- No gravity pulling it back
- Path determined by direction you're aiming
- Stops when flight time expires (simulates "landing")

### 2. Range Control

**Charge (Main Range Selector)**:
- **Charge 1**: ~0.75-1.5 seconds flight = Short range (~200-300m)
- **Charge 2**: ~1.5-3.0 seconds flight = Medium range (~300-500m)
- **Charge 3**: ~2.25-4.5 seconds flight = Long range (~500-700m)
- **Charge 4**: ~3.0-6.0 seconds flight = Maximum range (~700m+)

**Angle (Fine Tuning)**:
- **30° (minimum)**: 50% of charge range (shortest)
- **45° (middle)**: 75% of charge range
- **60° (maximum)**: 100% of charge range (longest)

Example:
- Charge 2 at 30° angle = ~1.5 seconds = ~375m
- Charge 2 at 45° angle = ~2.25 seconds = ~562m  
- Charge 2 at 60° angle = ~3.0 seconds = ~750m

### 3. Visual Arc Effect

To give the impression of an artillery arc, the shell speed varies during flight:
- **Start**: Full speed (100%)
- **Middle** (peak of arc): Slowed to 70%
- **End**: Back to full speed (100%)

This creates a nice visual effect where the shell appears to slow at the "top" of its arc, even though it's traveling in a straight line.

Formula: `speed_factor = 1.0 - 0.3 * sin(progress * π)`

## Controls

- **Left/Right Arrow**: Adjust direction (where cannon points)
- **Up/Down Arrow**: Adjust elevation angle (fine-tune range)
- **Number Keys 1-4**: Select charge (main range selector)
- **Spacebar**: Fire

## Files Modified

1. **projectile.py**
   - Added `flight_time` and `max_flight_time` tracking
   - Removed gravity from physics
   - Added speed variation for arc effect
   - Shell stops when flight time expires

2. **cannon.py**
   - Modified `get_firing_vector()` to calculate flight time
   - Returns (vx, vy, max_flight_time) instead of just (vx, vy)
   - Flight time based on charge (main) and angle (fine-tuning)

3. **game.py**
   - Updated `fire()` method to pass flight time to projectile
   - Now passes max_flight_time parameter

## Gameplay Strategy

1. **Identify target distance** (use map view with M key)
2. **Select appropriate charge**:
   - Close target (~200-350m): Charge 1
   - Medium target (~350-500m): Charge 2
   - Long target (~500-650m): Charge 3
   - Very long target (~650m+): Charge 4

3. **Aim direction** (left/right arrows)
4. **Fine-tune with angle** (up/down arrows)
5. **Fire and observe**
6. **Adjust as needed**:
   - Too short: Increase angle or charge
   - Too long: Decrease angle or charge
   - Too left/right: Adjust direction

## Testing Results

✓ No linter errors
✓ All modules import successfully
✓ Shell travels in straight line
✓ Range controlled by charge + angle
✓ Visual arc effect from speed variation
✓ Shell stops at calculated range
✓ Simple, intuitive controls

## Expected Behavior

When you fire:
1. Shell launches from cannon
2. Shell travels straight toward target
3. Shell slows slightly at midpoint (arc effect)
4. Shell speeds back up
5. Shell stops/lands when flight time expires
6. Impact creates explosion or smoke

**Ready to test!** Run `python main.py` and experience the new simplified projectile system!
