# Game of Life 2.0

## Menu

- **Season**: number of generational steps executed up to the current time.
- **Population**: number of people alive at the current time.
- **Automatic**:
  - If **True**, generations run rapidly and automatically.
  - If **False**, press **Space** to advance one step.
  - **Action** → toggle value.
- **Environment**:
  - If **True**, life/death depends on the environment (green = good, yellow = bad).
  - If **False**, classic Game of Life rules:
    - A living cell survives iff there are 2–3 neighbors; otherwise it dies.
    - An empty cell becomes alive iff there are exactly 3 neighbors; otherwise it stays empty.
  - **Action** → toggle value and restart simulation.
- **Change environment**:
  - If **True**, human presence affects the environment:
    - More than 2 people in a 3×3 square → desertification of the central cell.
    - Fewer than 3 people in a 3×3 square → forestation of the central cell.
  - **Action** → toggle value and restart simulation.
- **# People start**: initial number of people (season 0).
- **# Water start**: initial number of water centers.
- **# Desert start**: initial number of desert centers.
- **# Cells in a row start**: initial number of cells per row (columns are computed with a 4:7 ratio).
- **Restart?**: **Action** → restart simulation.

## Interface

### Keyboard

- If a menu voice has a **capital letter** (e.g., *meNu*), you can do a “rapid click” by pressing that letter.
- If **Automatic** is **False**, advance to the next season with **Space**.
- The selected menu voice has a different color and can be:
  - **CLICKABLE**: press **Enter** to activate its action.
  - **INSERT**:
    - Press a digit (0–9) to append it (e.g., 24 → 245).
    - Press **Backspace** to delete the last digit (e.g., 245 → 24).

### Touchpad / Mouse

- Click on a cell with a living person to kill them.
- Click on an empty cell to place a living person there.

## Attention

- Input validation is limited. Avoid extreme inputs (e.g., **# cells in a row ≤ 140**).
- If **Environment** is **False**, **Change environment** is irrelevant.
- The **ranDom** mode favors death.

## Screenshots

![Environment](screenshots/environment.png)
![Patterns](screenshots/patterns.png)
