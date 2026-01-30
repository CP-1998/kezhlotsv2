# GEM (Guiding E-Memory)
*Project Pillars & Constraints*

## 1. Strictly Text-Based Presentation
- **Constraint**: The game is a text-based RPG/MUD.
- **Navigation**: Directional (N, E, S, W, NE, SE, SW, NW).
- **Verification**: Graphical maps (grids of tiles) are for **developer debugging only**, not for player gameplay.
- **Description**: Locations are described textually.

## 2. Symbolic Map Data
- The backend will use symbols to represent location types, which drives the text engine.
- `!` : Ruins
- `+` : Settlement/City
- `&` : Hive
- `#` : Wilderness
- `.` : Plains/Open (Implied default)
- `^` : Mountain
