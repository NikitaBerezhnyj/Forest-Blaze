---
name: Forest Blaze
description: A forest you watch like a strategy game map
colors:
  meadow: "#8faa62"
  pine-dark: "#1d3b22"
  pine: "#2c5a2d"
  pine-light: "#467a3a"
  trunk: "#4a3422"
  flame: "#f56214"
  flame-core: "#ffd64d"
  flame-text: "#a83e06"
  scorch: "#806c4e"
  char: "#2a2420"
  parchment: "#f4efe2"
  parchment-dark: "#ded5bf"
  track: "#cfc6ae"
  ink: "#2a2420"
  ink-soft: "#5c5246"
typography:
  display: { fontFamily: "Alegreya Sans", fontSize: "64px", fontWeight: 800 }
  title: { fontFamily: "Alegreya Sans", fontSize: "36px", fontWeight: 800 }
  reading: { fontFamily: "Alegreya Sans", fontSize: "26px", fontWeight: 700 }
  body: { fontFamily: "Alegreya Sans", fontSize: "24px", fontWeight: 400 }
  label: { fontFamily: "Alegreya Sans", fontSize: "22px", fontWeight: 700 }
rounded:
  control: "8px"
  card: "20px"
  floating-card: "14px"
components:
  button: { backgroundColor: "{colors.parchment-dark}", textColor: "{colors.ink}", rounded: "{rounded.control}", height: "44px" }
  button-primary: { backgroundColor: "{colors.flame}", textColor: "{colors.ink}", rounded: "{rounded.control}", height: "64px" }
  option-selected: { backgroundColor: "{colors.pine}", textColor: "{colors.parchment}", rounded: "{rounded.control}" }
---

# Design System: Forest Blaze

## Overview

**Creative North Star: the strategy game map.** The forest is the window; small parchment cards float over it. Trees, fire and burnt ground are drawn shapes, so a state is readable without a legend or a number.

Source of truth: `src/ui/theme.py` (colours, type, button) and `src/rendering/sprites.py` (tiles).

## Colors

- **Meadow** is empty ground, light enough that trees stand out from it.
- **Pines** (three shades) are trees; the variation keeps a dense forest from looking like a pattern.
- **Flame and core** are fire. Orange outside the forest means "act": Start forest, Resume.
- **Char** is the burnt tree left where fire has just passed; **scorch** stands in for it when tiles are too small for shapes.
- **Parchment and ink** are the interface.

**The Shape Rule.** Every forest state differs in shape as well as colour.

## Typography

Alegreya Sans (SIL OFL, bundled in `src/assets/fonts`) in Regular, Bold and ExtraBold. Sizes are pygame font sizes. Nothing on screen is smaller than 18.

## Layout

Sizes below are logical pixels, multiplied by the Windows display scale (capped so the minimum window still fits the screen) and rendered at native resolution.

The forest is the whole window; the interface floats over it. Top left: a small card with the tree and burning share. Top right: zoom out, zoom in, Pause, Reset, Menu, Hide. Hide (or H) removes every card and leaves one "Show controls (H)" button in the top right corner. Bottom centre: a card with four equal sliders, at most 1020px wide. Cards are parchment at 94% opacity with 14px corners.

Square tiles of a whole pixel size. At zoom 1 the whole forest fits the window; zoom goes up to 64px tiles, and dragging moves a zoomed map, including out from under the cards; the full view does not move. The column and row count follows the window shape at start. Forest sizes are capped at 10,000 tiles so that tree shapes stay visible; below 6px, reachable only by shrinking the window mid-run, a tile is a flat block. The setup screen is split: a full-height parchment panel, 480px wide, holds the two-line title (the second word in flame), the options and Start, left-aligned with 56px margins and centred vertically; the rest is a forest that burns and regrows. Minimum window 1000×720.

## Elevation & Depth

Flat. Cards separate from the forest by value alone; no shadows.

## Shapes

Conifers are two stacked triangles on a trunk. Fire is a jagged flame alternating two frames every 140ms. A burnt tree, a bare charred trunk with broken branches, stands for 30 steps. No tile has a background: each symbol sits straight on the meadow. Controls have 8px corners.

## Components

Buttons lighten on hover. Sliders have a pine fill and a ring knob that grows on hover or drag; the whole track is clickable and a dark hint appears above the slider card. Paused shows a badge on the map and turns Pause into an orange Resume.

## App icon

One mark split by a seam, half pine and half flame, on a deep pine ground. Source: `assets/icon/icon.svg`; `icon.png` beside it is its 1024px render, used for the window, the taskbar, the setup card and the README.

## Do's and Don'ts

- Do keep the forest the largest thing on screen.
- Do draw icons from the same sprites as the map.
- Don't add a sidebar or full-width bars.
- Don't use flame orange for decoration.
