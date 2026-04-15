# Design System Strategy: The Academic Estate

## 1. Overview & Creative North Star
**The Creative North Star: "The Modern Archivist"**
This design system moves away from the "generic school portal" look to embrace the feel of a prestigious, high-end academic journal or a modern heritage brand. It balances the weight of tradition with the precision of contemporary digital design. 

The system rejects the rigid, boxy layouts of standard educational software. Instead, it utilizes **The Modern Archivist** aesthetic: a layout driven by intentional white space, high-contrast serif typography, and a layered "paper-on-stone" depth. We break the template look through **Asymmetrical Editorial Layouts**—where text and imagery overlap subtly, creating a sense of a curated, physical publication rather than a digital grid.

---

## 2. Colors: Tonal Depth over Flatness
The palette is rooted in Forest Green and Monochromes, but its power lies in the functional tiers that provide "air" and "gravity."

### The "No-Line" Rule
**Lines are a failure of hierarchy.** In this system, 1px solid borders are strictly prohibited for sectioning content. Boundaries must be defined solely through background color shifts. For example, a `surface-container-low` section should sit directly against a `surface` background to define its start and end.

### Surface Hierarchy & Nesting
Treat the UI as a series of stacked, premium materials.
*   **Base:** `surface` (#f9f9f9) – The "canvas."
*   **The Inset:** Use `surface-container-low` (#f3f3f3) for secondary content areas like sidebars.
*   **The Lift:** Use `surface-container-lowest` (#ffffff) for the primary content cards to make them appear as if they are floating slightly above the page.

### Signature Textures
To add "soul" to the Forest Green, use a subtle **Academic Gradient**. Transitions should occur from `primary` (#002c13) to `primary-container` (#014421) at a 135-degree angle. This prevents the green from feeling flat or "dead" on digital screens.

---

## 3. Typography: The Editorial Voice
We utilize a high-contrast pairing to evoke authority and clarity.

*   **Display & Headlines (Noto Serif):** These are our "Anchor" elements. Use `display-lg` and `display-md` with generous tracking-tight settings to create a sense of monumental prestige. These should always be in `on-surface` (#1b1b1b) or `primary` (#002c13).
*   **Body & UI (Inter):** The "Workhorse." Inter provides a clinical, modern contrast to the serif headings. 
    *   **Leading:** For `body-lg`, increase line height to 1.6 to ensure an academic, readable feel.
    *   **Hierarchy:** `label-md` should be used in ALL CAPS with 0.05rem letter spacing for category tags or small metadata to evoke a "cataloged" look.

---

## 4. Elevation & Depth: Tonal Layering
Traditional drop shadows are too "cheap" for a prestigious institution. We use physical layering principles.

*   **The Layering Principle:** Depth is achieved by stacking. A `surface-container-lowest` (#ffffff) card placed on a `surface-container-high` (#e8e8e8) section provides all the "lift" required without a single pixel of shadow.
*   **Ambient Shadows:** If a floating element (like a Modal or a primary Action Button) requires a shadow, use a **Forest Bloom Shadow**:
    *   `box-shadow: 0 20px 40px rgba(0, 44, 19, 0.06);`
    *   The shadow is tinted with the Primary color, not grey, to feel like natural light passing through an academic environment.
*   **The Ghost Border Fallback:** For accessibility in forms, use `outline-variant` at 15% opacity. Never use 100% opacity borders.
*   **Glassmorphism:** For top navigation bars, use `surface` at 80% opacity with a `backdrop-filter: blur(12px)`. This makes the "Academic Estate" feel light and modern, not heavy and dated.

---

## 5. Components: Precision & Discipline

### Cards & Academic Lists
*   **The Rule:** No divider lines.
*   **Implementation:** Separate list items using the `surface-container` tiers or simply 24px of vertical white space.
*   **Academic Cards:** Use `surface-container-lowest` with a 4px (`md`) corner radius. The small radius feels more "architectural" and disciplined than large, bubbly rounds.

### Buttons (The "Seal" of Quality)
*   **Primary:** `primary-container` background with `on-primary` text. No border. Use a slight gradient (Signature Texture) to add depth.
*   **Secondary:** `surface-container-highest` background. It should feel like a button carved out of the page.
*   **Tertiary:** Text only in `primary`, but with an underline that only appears on hover—mimicking a traditional academic citation link.

### Academic Data Tables
*   **Header:** `primary-fixed` (#b2f1bf) background with `on-primary-fixed` text.
*   **Rows:** Alternate between `surface` and `surface-container-low`. No vertical lines; use alignment to create columns.

### Leadership Message Layout
*   **The "Editorial Offset":** For messages from the Principal, use an asymmetrical layout. Place the image on a `surface-container-high` block that is slightly offset from the text container, creating a layered, "scrapbook of excellence" effect.

---

## 6. Do’s and Don’ts

### Do:
*   **Do** use extreme white space. If you think there is enough space, add 16px more.
*   **Do** use Noto Serif for any numerical data (grades, dates) to make them feel like official records.
*   **Do** use "Surface Nesting" to group related academic subjects.

### Don't:
*   **Don't** use pure black (#000000) for body text. Use `on-surface` (#1b1b1b) to maintain a premium, softer contrast.
*   **Don't** use 1px dividers. If you need a separator, use a 48px gap or a subtle color shift.
*   **Don't** use rounded corners larger than `0.75rem`. We are building a high school of discipline, not a social media app; sharp, precise edges convey authority.