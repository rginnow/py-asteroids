# Python Asteroids Game

A classic Asteroids game built with Python and pygame. Control a triangle-shaped spaceship to destroy asteroids that split into smaller pieces when hit.

## Features

- **Player Movement**: WASD controls for rotation and thrust
- **Shooting**: Space bar to fire bullets with cooldown system
- **Asteroid Physics**: Large asteroids split into smaller ones when destroyed
- **Collision Detection**: Game over when player hits asteroid
- **Continuous Spawning**: New asteroids appear at screen edges

## Controls

- `W/S`: Move forward/backward
- `A/D`: Rotate left/right
- `Space`: Shoot

## Installation & Running

This project uses [uv](https://docs.astral.sh/uv/) for dependency management.

```bash
# Install dependencies
uv sync

# Run the game
uv run main.py
```

## Requirements

- Python 3.13+
- pygame 2.6.1

## Game Architecture

Built with object-oriented design using pygame sprites:

- **CircleShape**: Base class for collision detection
- **Player**: Triangle spaceship with shooting capabilities
- **Asteroid**: Destructible space rocks that split when hit
- **Shot**: Player projectiles
- **AsteroidField**: Manages asteroid spawning

The game uses pygame sprite groups for efficient collision detection and rendering.

## Ideas/Todos

Some items that could futher improve the game:

- Add a scoring system
- Implement multiple lives and respawning
- Add an explosion effect for the asteroids
- Add acceleration to the player movement
- Make the objects wrap around the screen instead of disappearing
- Add a background image
- Create different weapon types
- Make the asteroids lumpy instead of perfectly round
- Make the ship have a triangular hit box instead of a circular one
- Add a shield power-up
- Add a speed power-up
- Add bombs that can be dropped
