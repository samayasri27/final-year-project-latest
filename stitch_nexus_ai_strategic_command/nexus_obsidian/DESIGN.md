# Design System Specification: The Obsidian Command Protocol

## 1. Overview & Creative North Star
**Creative North Star: "The Tactical Monolith"**

This design system is engineered to evoke the atmosphere of a high-stakes Mission Control center. It rejects the "friendly" web aesthetic in favor of a precise, authoritative, and cyber-professional interface. We move beyond the standard "SaaS Dashboard" by leaning into **Obsidian Materiality**—a concept where the UI is treated as a series of dark, semi-translucent glass panes floating in a void of deep carbon.

The experience is defined by **Intentional Asymmetry** and **Information Density**. Unlike consumer apps that prioritize whitespace to simplify, this system uses "Breathing Density"—grouping complex data into modular "pods" that feel like specialized hardware components. The design avoids traditional lines, using light and depth to guide the operative's eye.

---

## 2. Colors: The Carbon Spectrum
The palette is rooted in absolute darkness, utilizing neon accents not as decoration, but as critical status indicators.

### Core Palette
*   **Surface Foundation:** `surface` (#131313) is the base reality. Never use pure #000000 for large backgrounds; reserve `surface_container_lowest` (#0E0E0E) for recessed "well" areas.
*   **Neon Status (Functional Accents):**
    *   **Active/Primary:** `primary` (#C3F5FF) - Cyan-blue. Used for "on" states and active telemetry.
    *   **Completed/Success:** `secondary` (#7DFFA2) - Emerald. For cleared tasks and positive system pings.
    *   **Awaiting/Warning:** `tertiary_fixed_dim` (#FABD00) - Amber. For pending approvals or caution.
*   **The "No-Line" Rule:**
    Prohibit the use of 1px solid borders for layout sectioning. Boundaries must be defined by shifting from `surface` to `surface_container_low` or `surface_container_high`. If a card sits on the background, its background color shift *is* the border.
*   **The "Glass & Gradient" Rule:**
    All primary CTAs should utilize a subtle linear gradient from `primary` to `primary_container` (#00E5FF) at a 135-degree angle. This adds "optical volume" to the button, making it appear as a backlit physical key.

---

## 3. Typography: Tactical Clarity
We employ a dual-typeface strategy to balance editorial sophistication with technical precision.

*   **Headlines & UI (Inter):** Chosen for its neutrality and extreme legibility at small sizes. 
    *   *Display-LG/MD:* Use for high-level data summaries. Letter spacing should be set to `-0.02em` to create a "dense" professional feel.
    *   *Title-SM:* The workhorse for module headers. Use Medium weight (500) to command authority.
*   **Data & Status (Roboto Mono):** Used for all `label` and `code` roles.
    *   *Usage:* Status badges, timestamps, coordinates, and system logs. The monospaced nature ensures that shifting numerical data doesn't cause "jitter" in the layout, maintaining a rock-solid mission-control vibe.

---

## 4. Elevation & Depth: Tonal Layering
In this system, "Up" means "Brighter and Blurrier."

*   **The Layering Principle:** 
    Depth is achieved by stacking. A `surface_container_highest` module should never sit directly on `surface_dim`. Use an intermediate `surface_container_low` layer to create a natural transition.
*   **Glassmorphism (The Obsidian Material):**
    Floating panels (Modals, Hover Menus) must use a background blur (Backdrop Filter: blur(20px)) combined with a semi-transparent `surface_container` color (Alpha 60-80%).
*   **The "Ghost Border" Fallback:** 
    For critical containment, use a 1px "Light Leak." Instead of a solid color, use `outline_variant` (#3B494C) at 15% opacity. This should look like a faint glint of light hitting the edge of a glass pane, not a drawn line.
*   **Ambient Shadows:** 
    Shadows are forbidden on standard cards. Only "Super-Elevated" elements (Modals) may use a shadow: `0px 24px 48px rgba(0, 0, 0, 0.5)`. The shadow must feel like a void behind the glass.

---

## 5. Components: Modular Hardware

### Buttons
*   **Primary:** High-gloss gradient (`primary` to `primary_container`). Black text (`on_primary_fixed`). Sharp corners (`DEFAULT: 0.25rem`).
*   **Ghost (Secondary):** No background. `outline` border at 20% opacity. On hover, the background fills with `surface_bright` at 10% opacity.
*   **Status Buttons:** Small, monospaced text using `label-md`.

### The "Module" (Cards)
*   **Structure:** No dividers. Use `surface_container_low` for the card body and `surface_container_high` for the "Header" area of the card. 
*   **Padding:** Tight, intentional spacing (16px/24px) to emphasize a "packed" technical instrument.

### Inputs
*   **Field Style:** Recessed. Use `surface_container_lowest` for the input track.
*   **Focus State:** A 1px "Glow" using `primary`. The label shifts to `primary` color and uses Roboto Mono for a "System Active" feel.

### Data Chips
*   **Style:** Pill-shaped (`rounded-full`). 
*   **Execution:** For "Active," use a 10% opacity `primary` fill with a 100% opacity `primary` dot (4px) to the left of the text.

---

## 6. Do's and Don'ts

### Do:
*   **Do** use Roboto Mono for any string of text that contains numbers (IDs, dates, prices).
*   **Do** lean into "Breathing Density"—grouping related technical data closely together while leaving wide "voids" between major modules.
*   **Do** use `primary_fixed_dim` for icons to ensure they don't overpower the text.

### Don't:
*   **Don't** use standard "Drop Shadows" to define cards; use color-stepping (Tonal Layering).
*   **Don't** use pure white (#FFFFFF) for text. Always use `on_surface` (#E5E2E1) to reduce eye strain and maintain the "Obsidian" tone.
*   **Don't** use large border-radii. Keep everything at `md` (0.375rem) or below to maintain the "Hardware/Military" silhouette.
*   **Don't** use dividers. If you feel the need for a line, use 16px of whitespace instead.