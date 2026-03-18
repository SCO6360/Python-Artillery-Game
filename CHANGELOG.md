# Artillery Game - Changelog

## Latest Update - UI and Controls Improvements

### Fixed Issues

#### 1. Moving Brown Pattern (FIXED)
- **Problem**: The brown ground texture appeared to be moving/animated
- **Cause**: Texture patches were regenerated every frame with random positions
- **Solution**: Moved texture generation to `__init__()` in terrain.py so patches are static
- **Files Modified**: `terrain.py`

#### 2. Arrow Key Controls (IMPROVED)
- **Problem**: Had to repeatedly press arrow keys to adjust direction/angle
- **Solution**: Added continuous key detection using `pygame.key.get_pressed()` in update loop
- **How it works**: Hold down arrow keys for smooth, continuous adjustment
- **Files Modified**: `game.py`

#### 3. Clickable Ammo Type Buttons (NEW)
- **Problem**: Could only toggle ammo type with Tab/X keys
- **Solution**: Made HE and Smoke buttons clickable with mouse
- **Features**: 
  - Click HE button to select High Explosive rounds
  - Click Smoke button to select Smoke rounds
  - Hover effect (thicker border when mouse over button)
- **Files Modified**: `ui.py`, `game.py`

### New Features

#### Battlefield Atmosphere Elements
Added authentic WWI/WWII no-man's land atmosphere:

**Dead/Damaged Trees**
- 10-15 randomly placed trees across battlefield
- Dark brown trunks with sparse branches
- Some branches missing for damaged effect
- Creates authentic war-torn landscape

**Muddy Roads**
- 1-2 roads cutting across battlefield
- Darker brown color for muddy paths
- Wheel track marks for realism
- Both horizontal and diagonal roads

**Barbed Wire Obstacles**
- 5-8 barbed wire fence sections
- Zigzag wire pattern with barbs (spikes)
- Wooden fence posts
- Dark gray/black color
- Placed randomly across mid-range areas

### Technical Details

**Files Modified**:
- `terrain.py`: Added static terrain generation, trees, roads, barbed wire
- `game.py`: Added continuous key input, mouse click handling
- `ui.py`: Added button rectangles, hover effects

**Performance**:
- All terrain elements generated once at initialization
- No performance impact from new features
- Static rendering for all decorative elements

### Controls Summary

**Aiming** (now continuous - hold keys down):
- Left/Right Arrow: Adjust direction
- Up/Down Arrow: Adjust elevation angle

**Ammo Selection** (now clickable):
- Tab/X key: Toggle between HE/Smoke
- **NEW**: Click HE or Smoke buttons with mouse

**Other Controls** (unchanged):
- 1-4: Select charge level
- M: Toggle map view
- Space: Fire
- R: Restart
- ESC: Quit

### Visual Improvements

- Static ground texture (no more animation)
- Atmospheric battlefield elements
- Hover effect on ammo buttons
- More immersive WWI/WWII environment
- Better visual depth with trees, roads, and obstacles
