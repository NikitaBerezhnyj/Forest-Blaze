# Forest Blaze

<p align="center">
    <img src="assets/icon/icon.png" alt="Forest Blaze icon" width="25%">
</p>

Forest Blaze is an interactive simulation of a self-regulating forest ecosystem based on a stochastic cellular automaton model.  
It visualizes how local probabilistic rules can produce complex global behavior such as growth, spread, collapse, and regeneration.

The project combines mathematical modeling with an intuitive graphical interface, making it suitable both for experimentation and educational demonstrations.

## Overview

Forest Blaze simulates a grid-based ecosystem where each cell can be:

- Empty
- A Tree
- On Fire

The simulation evolves step-by-step according to probabilistic rules:

- Trees may grow in empty cells.
- Lightning may randomly ignite trees.
- Fire may spread to neighboring trees.
- Burning trees turn into empty cells.

By adjusting parameters in real time, users can explore emergent dynamics, critical thresholds, and self-regulation behavior within the system.

## Features

- A tile map where trees, flames and burnt trees are drawn shapes
- Live sliders for tree growth, lightning, fire spread and simulation speed
- Share of trees and burning tiles
- Four forest sizes (1,000 to 10,000 tiles) and a choice of starting tree density
- Zoom with the mouse wheel and drag to move around the forest
- Pause, slider reset and a resizable window

## Technologies Used

- **Python 3.11 – 3.13** (`pygame 2.6.1` does not install on Python 3.14)
- **pygame**

## Download

Ready-made builds are attached to every [release](https://github.com/NikitaBerezhnyj/Forest-Blaze/releases):

- **Windows:** `windows-x64-setup.exe` (installer) or `windows-x64.zip` (portable)
- **Linux:** `.AppImage`, `.deb` or `.rpm`

The builds are not signed, so Windows may warn on first launch.

## Getting Started

To get started with Forest Blaze, follow these steps:

1. Clone the repository:

   ```bash
   git clone https://github.com/NikitaBerezhnyj/Forest-Blaze.git
   cd Forest-Blaze
   ```

2. Create and activate a virtual environment with a supported Python version (replace `3.11` with `3.12` or `3.13` if that is what you have):

   **Windows (PowerShell or cmd):**

   ```bash
   py -3.11 -m venv venv
   venv\Scripts\activate
   ```

   **macOS / Linux:**

   ```bash
   python3.11 -m venv venv
   source venv/bin/activate
   ```

   If PowerShell refuses to run the activation script, allow it for the current window and activate again:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the project:

   ```bash
   python src/main.py
   ```

## Usage

Once the project is running:

1. Choose the forest size and how many trees it starts with, then press **Start forest** (or Enter).
2. Drag the sliders at the bottom; hover one to see what it does.
3. Press **Pause** (or Space) to freeze the forest, **Reset** to restore the sliders, **Menu** to start over.
4. Zoom with the mouse wheel or the **−** / **+** buttons, drag the zoomed forest to move, press **0** to see all of it.
5. Press **H** or **Hide** to clear the controls off the screen, and **H** again to bring them back.
6. Observe how small changes in probabilities affect global ecosystem dynamics.

This project can be used for:

- Demonstrating emergent behavior in complex systems
- Studying stochastic processes
- Educational purposes in physics, mathematics, and computer science
- Experimentation with cellular automata models

## Development

```bash
pip install -r requirements-dev.txt
ruff check .
ruff format --check .
```

A release is published when a push to `main` carries a new `version` in `pyproject.toml`.

## License & Community Guidelines

- [License](LICENSE) — project license.
- [Code of Conduct](CODE_OF_CONDUCT.md) — expected behavior for contributors.
- [Contributing Guide](CONTRIBUTING.md) — how to help the project.
- [Security Policy](SECURITY.md) — reporting security issues.
