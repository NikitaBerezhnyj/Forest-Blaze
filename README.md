# Forest Blaze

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

- Interactive graphical interface built with Pygame
- Adjustable simulation parameters:
  - Tree growth probability
  - Lightning probability
  - Fire spread probability
  - Simulation speed
- Real-time statistics:
  - Tree count and percentage
  - Fire count and percentage
  - Empty cell count
  - Total grid size
- Multiple grid size options (50×50 up to 200×200)
- Configurable initial tree density
- Pause / Resume functionality
- Reset parameters
- Responsive window resizing with adaptive layout

## Technologies Used

- **Python 3.11 – 3.13** (`pygame 2.6.1` does not install on Python 3.14)
- **pygame**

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

Once the project is running, you can:

1. Choose a grid size and initial tree density from the welcome screen.
2. Start the simulation.
3. Adjust parameters using sliders:
   - Tree Growth
   - Lightning Chance
   - Fire Spread
   - Simulation Speed

4. Pause and resume the simulation at any time.
5. Reset parameters to default values.
6. Return to the main menu and restart with different settings.
7. Observe how small changes in probabilities affect global ecosystem dynamics.

This project can be used for:

- Demonstrating emergent behavior in complex systems
- Studying stochastic processes
- Educational purposes in physics, mathematics, and computer science
- Experimentation with cellular automata models

## License & Community Guidelines

- [License](LICENSE) — project license.
- [Code of Conduct](CODE_OF_CONDUCT.md) — expected behavior for contributors.
- [Contributing Guide](CONTRIBUTING.md) — how to help the project.
- [Security Policy](SECURITY.md) — reporting security issues.
