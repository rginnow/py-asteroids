# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

This project uses `uv` for Python package management:

- **Run the game**: `uv run main.py`
- **Install dependencies**: `uv sync`
- **Add new dependency**: `uv add <package-name>`

## Architecture

This is a classic Asteroids game built with pygame. The codebase follows an object-oriented design with sprite-based game entities.

### Core Components

- **CircleShape** (`circleshape.py`): Base class for all circular game objects, handles collision detection and basic sprite functionality
- **Player** (`player.py`): Triangle-shaped player ship with rotation, movement, and shooting capabilities
- **Asteroid** (`asteroid.py`): Circular asteroids that split into smaller pieces when destroyed
- **Shot** (`shot.py`): Player projectiles
- **AsteroidField** (`asteroidfield.py`): Manages asteroid spawning

### Game Loop Architecture

The main game loop (`main.py`) uses pygame sprite groups for efficient object management:
- `updatable`: Objects that need update() called each frame
- `drawable`: Objects that need draw() called each frame
- `asteroids`: Asteroid collision group
- `shots`: Shot collision group

Game objects are automatically added to appropriate groups via the `containers` class attribute system.

### Key Patterns

- All game objects inherit from `CircleShape` for consistent collision detection
- Objects use `velocity` vectors for movement physics
- Constants are centralized in `constants.py`
- The main game loop handles collision detection between shots/asteroids and player/asteroids
