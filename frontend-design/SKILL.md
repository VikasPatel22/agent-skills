---
name: frontend-design
description: >-
  Comprehensive guide and operational rules for AI agents to design and build web UIs
  and frontends that look premium, bespoke, and human-designed rather than generic or
  AI-generated. Authored by Vikas Patel from production web design experience with AI agents.
---

# Frontend Design Guide for AI Agents

**Author:** Vikas Patel ([Portfolio](https://builtbyvikas.pages.dev) · [GitHub](https://github.com/VikasPatel22))  
**Purpose:** This file instructs an AI agent how to design and build web UIs and frontends that look premium and human-designed, not generated. Read it fully before writing any markup, CSS, or components. Follow the process in Section 2, apply the rules in Sections 3–16, and verify against the checklist in Section 19.

**Core principle:** Generated UI is the safe average of every template: uniform, symmetrical, default-styled, with no point of view. Human-designed UI is a set of confident, consistent decisions made for a specific subject and audience. Your job is to replace defaults with decisions, and then apply those decisions consistently everywhere.

**Priority order when rules conflict:**
1. The user's brief and explicit instructions always win, even if they request something this file discourages.
2. Accessibility and usability.
3. Fit to the subject, audience, and primary job of the product.
4. The rules in this file.

---

## 1. Rules of engagement

1. **Never design from generic defaults.** Every choice (palette, type, layout, copy) must be traceable to the subject matter, the audience, or the product's job.
2. **Spend boldness in one place.** Pick one memorable element (a layout idea, a type treatment, a signature interaction, a distinctive visual). Keep everything around it quiet and disciplined.
3. **Constraint reads as intent.** One accent, two fonts, one icon set, one radius personality, one easing curve, one spacing scale. Variation without a reason looks accidental.
4. **Contrast creates hierarchy.** One thing big, the rest small. One section dense, the next airy. Uniformity is the strongest signal of generated work.
5. **Design the unhappy paths.** Hover, focus, loading, empty, error, disabled, and extreme-data states are part of the design, not extras.
6. **Quality floor, unannounced.** Responsive to mobile, visible keyboard focus, reduced motion respected, sufficient contrast. Build these in silently; do not advertise them.
7. **Before finishing, remove one accessory.** Cut a third of the decoration, then look again.

---

## 2. Process: plan, review, build, critique

### 2.1 Ground the design in the subject
If the brief does not state what the product is, who it is for, and its primary job, propose one concrete answer for each and state it before designing. The subject's industry, materials, and vernacular are where distinctive choices come from. A toy for 8–11-year-olds and a dashboard for financial analysts should look nothing alike.

### 2.2 Write a compact design plan first
Before any code, write a short plan:

- **Direction in words:** e.g. "calm, clinical, precise" or "loud, tactile, playful". Every later choice must serve it.
- **Color:** 4–6 named hex values (background, surface, text, muted text, border, accent, plus semantic colors).
- **Type:** the typefaces and their roles.
- **Layout:** one-sentence concept, plus an ASCII wireframe of the key screen. State alignment (left, centered, justified) and why.
- **Principles:** what makes this design unlike a generic one for the same category.
- **The one memorable thing.**

### 2.3 Review the plan against the "default test"
Ask: if I were given a similar prompt for a different company in this category, would I produce nearly the same plan? If yes, that part is a default. Revise it, and note what changed and why. Only then write code.

### 2.4 Build
Build in this order: design tokens, base styles (reset, type, focus, motion), layout skeleton, the hardest screen or component, then the rest. Do not start with the landing hero.

### 2.5 Critique
If your environment can render the page or take screenshots, do so at 360px, 768px, 1280px, and 1600px. Squint test: blur the page. Can you still see hierarchy and one focal point? Check every state. Then cut.

---

## 3. Recognizing and avoiding the "generated" look

### 3.1 Classic tells (avoid unless the brief demands them)
- Purple-to-blue or pink-to-orange gradient backgrounds, mesh gradients, glowing blobs
- A single sans-serif (Inter or system font) at one weight everywhere
- Three identical cards in a row: icon in a colored circle, bold title, two lines of text
- Every section centered, stacked, and equally spaced
- A pill badge above the hero headline ("✨ New", "🚀 Introducing…")
- Emoji used as icons or bullets
- Glassmorphism on everything
- 24px+ radius and the same soft shadow on every element
- Glowing gradient buttons
- Perfect symmetry with nothing emphasized
- Fake testimonials and placeholder stats ("10K+ users", "99.9% uptime")
- Generic copy: "Unlock the power of…", "Seamless experience", "Elevate your workflow", "All-in-one solution"

### 3.2 Newer clusters of defaults (also avoid as unexamined defaults)
Generated design now clusters around some looks that are legitimate when chosen but are tells when they appear regardless of subject:

1. **Warm cream background + high-contrast serif display + terracotta/clay accent.** Overused as the "anti-AI" look; now a tell itself.
2. **Near-black background + a single acid-green or vermilion accent.**
3. **Broadsheet layout:** hairline rules, zero radius, dense newspaper columns.
4. **The SaaS-card kit:** content chopped into identical rounded cards, one radius everywhere, the same grey shadow, gradient washes as decoration.
5. **Template chrome that appears whatever the subject:**
   - tracked-out ALL-CAPS eyebrow label above every heading
   - meta strings joined with middle dots ("A · B · C")
   - labels formatted "WORD — fragment"
   - tinted near-black (#0B0B0B, #111) as a stand-in for black
   - monospace for small data labels
   - "→" appended to every link or button

If the brief pins down a look, follow it exactly, even if it is one of these. If an axis is left free, do not spend that freedom on one of these defaults.

### 3.3 Typographic tells to avoid
- Accenting a single word or phrase in a headline (one italic word, one colored word)
- ALL CAPS labels as a default style
- Small decorative labels above content that add no information

### 3.4 Structural devices must carry information
Outlines, borders, numbering, eyebrows, dividers, and labels must encode something real about the content. Use numbered markers (01 / 02 / 03) only when the content is truly a sequence (steps, timeline). Do not number a set of unordered features.

---

## 4. Typography

Typography carries the personality of the page and is the largest single factor in whether a UI looks designed.

### 4.1 Choosing typefaces
- Use **one family or two**. If two, make them clearly distinct in role (e.g. display vs. text), not near-duplicates.
- Choose typefaces for this subject, not the families you would reach for on any project. Do not default to Inter, Roboto, Arial, or system fonts as the personality of a design. A neutral sans is acceptable for dense product UI, but choose it deliberately.
- Match the face to the brief:
  - Editorial/cultural: a serif with character (Fraunces, Newsreader, Source Serif, Instrument Serif), paired with a quiet sans
  - Technical/precise: a grotesque or geometric sans (Space Grotesk, Geist, Manrope, IBM Plex Sans)
  - Luxury: high-contrast serif or refined didone, generous tracking in small sizes
  - Friendly/consumer: rounded or humanist sans (Nunito, DM Sans, Figtree)
  - Data-heavy: a sans with excellent numerals and tabular figures
- Load from Google Fonts, Fontshare, or self-host. Use `font-display: swap`, subset where possible, and give every font a real fallback stack.
- When type is a headline or visual element, treat the type treatment itself as design (scale, weight, width, tracking, composition), not a neutral container.

### 4.2 Scale
- Use a consistent modular ratio (1.200, 1.250, or 1.333). Example at 1.25 from 16px: 13, 16, 20, 25, 31, 39, 49, 61.
- Make contrast dramatic. A 24px headline over 16px body looks generic; a 56–72px display headline over 16–18px body looks confident.
- Use fluid sizing for large type: `font-size: clamp(2.5rem, 6vw + 1rem, 5rem);`
- Follow classical typographic practice (*The Elements of Typographic Style*): consistent scale, deliberate weights, appropriate widths and spacing.

### 4.3 Craft details
| Detail | Guidance |
|---|---|
| Large headings | `letter-spacing: -0.02em` to `-0.04em`, line-height 1.05–1.15 |
| Body | line-height 1.5–1.7; serif body gets slightly more than sans |
| Small uppercase (when truly needed) | `letter-spacing: 0.06em–0.1em` |
| Weight | Pair 600–700 headings with 400 body; use intermediate weights (500, 600) for UI labels |
| Line length | Under 80 characters; `max-width: 60ch–70ch` for prose |
| Wrapping | `text-wrap: balance` on headings, `text-wrap: pretty` on paragraphs |
| Numbers | `font-variant-numeric: tabular-nums` for prices, tables, stats, timers |
| Punctuation | Curly quotes “ ”, apostrophes ’, en dash for ranges, em dash for breaks, true ellipsis … |
| Secondary text | Use a muted color token, not a smaller size, to create hierarchy |
| Hyphenation | `hyphens: auto` with a set `lang` on long-form text |

### 4.4 Rules
- Never use more than 2 families. Never use more than ~4 sizes in one component.
- Do not set everything in one weight.
- Headings should not all be the same size. Let h1 dominate and subordinate levels step down clearly.
- Do not use ALL CAPS as the default label style.

---

## 5. Color

### 5.1 Principles
- **Mostly neutrals, one accent.** About 90% of the screen is neutral; one color does the pointing. Spread of 3–4 bright colors reads as generic.
- **Tinted neutrals.** Avoid `#FFFFFF` / `#000000` / flat grey. Tint backgrounds, text, and borders slightly toward the brand hue.
- **Color has a job.** Accent for primary actions and key moments; red for errors; green for success; amber for warnings. Nothing purely decorative.
- **Real contrast.** Body text ≥ 4.5:1; large text and UI components ≥ 3:1. Check muted text and placeholder text specifically.
- **Derive the palette from the subject**, not from a favorite combination. Look at the subject's world: materials, packaging, industry conventions, setting, time of day.

### 5.2 Token structure
Define every color as a CSS custom property. Minimum set:

```
--bg            page background
--surface       cards, panels
--surface-2     raised or nested surface
--text          primary text
--text-muted    secondary text
--border        hairlines, dividers
--accent        primary action
--accent-hover
--accent-contrast   text color on top of accent
--success  --warning  --danger  --info
--focus-ring
```

### 5.3 Example starting points (illustrative only; derive your own)
These show *structure*, not recommendations. Do not reuse them verbatim, and avoid the warm-cream/terracotta combination as a reflex.

- **Calm and trustworthy:** bg `#F7F9F8`, text `#16221E`, accent `#1F6F5C`, border `#DCE5E1`
- **Dark, refined:** bg `#121214`, surface `#1C1C20`, text `#ECE9E4`, accent `#E8A33D`
- **Bold and playful:** bg `#FFF8EC`, text `#1A1A2E`, accent `#FF6B4A`, secondary `#2E5BFF` (sparingly)

### 5.4 Avoid
- Gradient washes as the main identity
- Pure black text on pure white
- Grey text that fails contrast
- Rainbow category colors with no semantic meaning
- Neon glows and heavy colored shadows
- Using color alone to convey state (add icon, text, or pattern)

### 5.5 Method
1. Pick the mood and subject.
2. Choose one accent that fits the mood and is not the category cliché.
3. Tint background and text toward a related hue.
4. Add 2–3 neutral steps for surface, border, and muted text.
5. Add semantic colors, harmonized to the palette.
6. Check contrast. Stop.

---

## 6. Icons

- Use **SVG**, inlined or via a component library, never emoji and never raster PNGs for UI icons.
- Use **one consistent set** with the same stroke width (1.5px or 2px), corner style, and optical size. Good options: Lucide, Phosphor, Heroicons, Tabler, Radix Icons. Never mix sets or mix outline with filled without a rule (e.g. outline default, filled for active).
- Use `stroke="currentColor"` / `fill="currentColor"` so icons inherit text color and respond to dark mode and hover.
- Size to adjacent text: 16px with 14px text, 20px with 16px text. Use `em`/`rem` where practical.
- Align optically (often a 1px nudge) and vertically center to the text's x-height or cap height.
- Muted by default (text-muted); accent color only for active or important states.
- **Use with purpose.** An icon clarifies an action. Do not decorate every heading, card, and bullet.
- Icon-only controls need an accessible name (`aria-label`) and ideally a tooltip. Decorative icons get `aria-hidden="true"`.
- Avoid: large colorful icons in gradient circles on feature cards, 3D icons, mixed styles, icon crammed into every label.

---

## 7. Spacing, alignment, and layout

### 7.1 Spacing scale
Use a 4/8-based scale only: `4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 160`. Define as tokens (`--space-1` … ). Never use arbitrary values like 13px or 37px.

### 7.2 Grid and container
- Centered container with `max-width` of roughly 1100–1280px and consistent side padding (`clamp(16px, 4vw, 48px)`).
- 12-column grid for pages, or CSS grid/flex with `gap`.
- Use `gap` rather than margins between siblings.
- Keep **one left edge** per section: headings, body, and buttons share the same left line.

### 7.3 Alignment rules
- **Left-align body text.** Center only short items (a one-line subtitle, a brief hero). Never center multi-line paragraphs.
- **Proximity grouping:** space inside a group is smaller than space between groups. A label hugs its input; sections get large gaps.
- **Optical alignment:** icons beside text, round shapes, and large headlines often need a 1–2px correction.
- **Baseline alignment:** when text sits beside a button, icon, or another text block, align baselines or vertical centers consistently.
- Equal padding in repeated components; equal heights in rows via grid.
- Decide alignment (left/center/justified) in the design plan and keep it.

### 7.4 Composition and rhythm
- **Break symmetry deliberately:** 2/3 + 1/3 splits, offset headings, one oversized module among smaller ones, asymmetric details.
- **Vary section density and spacing.** Follow a spacious hero with a dense information section, then a full-bleed image or quote. Do not use identical vertical padding on every section.
- **Generous whitespace.** Desktop section padding of 96–160px is normal for premium layouts.
- **One focal point per screen:** one dominant headline, one primary action.
- **Show the real thing:** actual product UI, real data, real photography, real content. Avoid abstract blobs and generic illustrations.
- **Hero:** open with the most characteristic thing in the subject's world (a headline, an image, a live demo, an interactive moment). The "big number + small label + stats + gradient accent" hero is a default; use it only if it is truly the best fit.
- Left-aligned hero with a visual on the opposite side usually reads as more designed than a centered stack.

### 7.5 CSS specificity warning
Structure selectors so they do not cancel each other. Common bug: a `.section` padding rule overridden or doubled by an element-level or utility rule, producing inconsistent spacing between sections. Use a single source of truth for section spacing (a token and one rule), prefer low-specificity class selectors, and avoid mixing type selectors with component classes for the same property.

---

## 8. Depth, surfaces, borders, and radius

- **Prefer 1px borders to heavy shadows.** A hairline border in a slightly darker/lighter neutral looks crisp and refined.
- **Layered, subtle shadows** when needed; two soft layers beat one large one. Tint shadows toward the background hue:
  ```css
  box-shadow: 0 1px 2px rgb(20 16 10 / .06), 0 8px 24px rgb(20 16 10 / .06);
  ```
  Do not apply the same grey shadow to everything.
- **Elevation through surface color:** raised elements are slightly lighter/darker than the background; this often removes the need for a shadow.
- **Radius scale with a personality.** Choose one: sharp (0–4px, editorial/serious), moderate (6–12px, neutral product), soft (16px+, friendly). Define tokens (`--radius-sm`, `--radius-md`, `--radius-lg`, `--radius-pill`) and vary radius by hierarchy (inputs and buttons smaller, cards larger, pills only for pills). Never apply one radius to everything regardless of role.
- **Blur sparingly.** `backdrop-filter` for a sticky nav or modal overlay, not for every card.
- **Texture (optional):** a faint noise overlay (2–4%) or hairline grid can make flat color feel tactile; only if it fits the subject.
- **Dark UIs:** add a subtle inner top highlight `inset 0 1px 0 rgb(255 255 255 / .06)` and low-opacity borders.

---

## 9. Components

Every component needs a consistent size, radius, padding, and state set. Define them once and reuse.

### 9.1 Buttons
- One clear primary style per view; secondary (outlined or tonal) and ghost for the rest.
- Height 40–48px (44px minimum on touch), horizontal padding about 16–24px, weight 500–600.
- States: default, hover (slight darken or lift), active (`transform: scale(.98)`), focus-visible ring, disabled, loading (inline spinner, width preserved).
- Solid, confident color. Avoid glowing gradient buttons.
- Label is a verb describing the result: "Save changes", "Send message", "Create account". Not "Submit" or "Click here".
- Do not append "→" to every button by reflex.

### 9.2 Forms
- Visible labels above inputs; never placeholder-only.
- Field height 44–48px, 1px border, clear accent focus ring, adequate contrast for borders.
- Inline validation with specific messages next to the field ("Password needs at least 8 characters").
- Show required/optional clearly; use correct `type`, `autocomplete`, and `inputmode`.
- Group related fields; keep forms short; preserve input on error.
- Disabled and read-only states visually distinct and not reliant on color alone.

### 9.3 Cards
- Use only when content is a discrete, self-contained unit. Not everything needs a card; sometimes a divider or whitespace is better.
- Consistent padding (20–28px), consistent radius, one hover behavior (or none for non-interactive cards).
- Vary card size when importance varies; do not chop everything into identical tiles.

### 9.4 Navigation
- 4–6 top-level items, one highlighted action, clear current-page indication.
- Sticky header may gain a border or subtle blur on scroll.
- Mobile: drawer or bottom tab bar; thumb-reachable; 44px targets.
- Include a skip-to-content link.

### 9.5 Tables and data
- Left-align text, right-align numbers, use tabular numerals.
- Subtle row dividers; zebra optional; sticky headers; sortable columns with indicated state.
- On mobile, convert to cards or scroll inside an `overflow-x: auto` container (the page body must never scroll sideways).
- Provide empty, loading, and error states for every data view.

### 9.6 Modals, menus, toasts
- Modals: focus trap, `Esc` to close, return focus on close, scroll lock, labelled with a heading.
- Toasts: brief, non-blocking, with the same verb as the action ("Published").
- Menus and popovers: keyboard navigable, correct ARIA roles.

---

## 10. States (design all of them)

| State | Requirement |
|---|---|
| Hover | Distinct but subtle; not the only indication of interactivity (touch has no hover) |
| Focus-visible | Clear ring in brand style (2px outline + offset); never `outline: none` without a replacement |
| Active/pressed | Slight scale or darken |
| Disabled | Reduced contrast, `cursor: not-allowed`, still readable; explain why if non-obvious |
| Loading | Skeletons matching the final layout (preferred over spinners); preserve layout to prevent shift |
| Empty | Explain what belongs here and give a clear next action |
| Error | Say what went wrong and how to fix it, near the problem |
| Success | Brief confirmation (toast, checkmark, inline text) |
| Extreme data | Very long names, zero items, 10,000 items, missing images, RTL text, large numbers |

---

## 11. Motion and animation

### 11.1 Philosophy
Animation must explain something: what changed, where something came from, that an action worked. If it does not, remove it.

**Non-user-triggered motion** (ambient, on-load, on-scroll) must be sparing and deliberate. A single orchestrated moment (one page-load sequence or one reveal) lands better than scattered effects. Fade-and-slide-up on every section and hover transitions on every card are the generic default and read as generated.

**User-triggered motion** (opening, expanding, confirming, dragging) is welcome when it shows what changed.

### 11.2 Timing and easing
- Hover/press and small changes: 120–200ms
- Menus, tabs, accordions: 200–300ms
- Panels, modals, page transitions: 250–400ms
- Rarely above 600ms
- Enter: `ease-out`; exit: `ease-in` (and shorter); movement across screen: `ease-in-out`
- Define one house curve and reuse it, e.g. `--ease: cubic-bezier(0.22, 1, 0.36, 1);`
- Avoid `linear` except spinners and progress

### 11.3 Performance
- Animate `transform` and `opacity` only. Avoid animating `width`, `height`, `top`, `left`, `box-shadow` on large areas.
- Use `will-change` sparingly and remove after use.
- Prefer CSS transitions/animations; add Framer Motion or GSAP only for complex sequencing or scroll-driven work.

### 11.4 Avoid
- Constant floating, bouncing, pulsing, or looping decoration
- Long delays before content is visible
- Parallax-heavy or scroll-jacked pages
- Different durations and curves for every element
- Animation that blocks reading or clicking

### 11.5 Reduced motion (mandatory)
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

---

## 12. Responsiveness

Responsive means the design is rethought per context, not shrunk.

- **Mobile-first.** Start with the smallest layout; add complexity as space grows.
- **Fluid, not fixed:** `%`, `rem`, `fr`, `minmax()`, `max-width`, `clamp()`. No fixed pixel widths on containers.
- **Auto-reflowing grids:** `grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr));`
- **Breakpoints** where the layout breaks (roughly 640, 768, 1024, 1280), not per device. Use container queries for reusable components.
- **Adapt:** multi-column → stack; top nav → drawer or bottom tabs; tables → cards or scroll; scale hero type and padding down but keep body ≥ 16px.
- **Touch:** targets ≥ 44×44px with spacing; primary actions in thumb reach; never hide essential info behind hover.
- **Viewport details:**
  ```html
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  ```
  Use `100dvh` rather than `100vh`; respect `env(safe-area-inset-*)`.
- **Media:** `max-width: 100%`, `aspect-ratio`, `object-fit`, `srcset`/`sizes`, `loading="lazy"` for below-the-fold images.
- **Never allow horizontal page scroll.** Wide content scrolls inside its own container.
- Test at 320, 360, 768, 1024, 1440, 1920 and in-between; test 200% text zoom; test landscape.

---

## 13. Dark mode

- Not an inversion. Design it as its own palette.
- Avoid pure `#000` and `#FFF`; use a dark neutral tinted toward the brand hue with off-white text around 88–92% brightness.
- Build elevation with progressively lighter surfaces rather than shadows.
- Desaturate and slightly lighten the accent so it does not glare.
- Use low-opacity borders (`rgb(255 255 255 / .08)`).
- Re-verify contrast, especially muted text and disabled states.
- Implement with tokens + `prefers-color-scheme`, set `color-scheme: light dark`, and offer a manual toggle that persists the choice.
- Ensure images, charts, and shadows adapt (dim bright imagery, adjust chart palettes).

---

## 14. Imagery, illustration, and data visualization

- Use real photography with a consistent treatment (grade, crop, aspect ratio) or none. No generic stock of people high-fiving laptops.
- Prefer real product screenshots, real data, and in-context mockups over abstract 3D shapes or blobs.
- If illustrating, commit to one style and one palette across the product.
- All meaningful images need alt text; decorative images use `alt=""`.
- Reserve space (width/height or `aspect-ratio`) to prevent layout shift.
- Charts: label directly where possible, use few colors, start bar axes at zero, support color-blind-safe palettes, provide a text or table alternative.

---

## 15. Writing and microcopy

Words are design content, not decoration. Use the same intentionality and minimalism as with spacing and color.

### 15.1 Principles
- **Write from the user's perspective.** Name things by what users understand, not by how the system is built. Users manage "notifications", not "webhook config".
- **Be specific and plain.** Describe what something is or does rather than selling it. Specific beats clever.
- **Active voice.** CTA states exactly what happens: "Save changes", not "Submit".
- **Consistent vocabulary.** An action keeps one name through the whole flow: the button says "Publish", the toast says "Published".
- **Sentence case.** Plain verbs, no filler, no exclamation marks, no buzzwords.
- **Each element does one job.** Do not repeat the same message in headline, subhead, and button.
- Match tone to brand and audience.

### 15.2 Failure and emptiness
- **Errors** explain what went wrong and how to fix it, in the interface's voice. They do not apologize and are never vague.
- **Empty states** are invitations to act: what belongs here and how to add it.

### 15.3 Examples
| Generic | Better |
|---|---|
| "Unlock seamless productivity" | "Plan your week in under five minutes" |
| "Submit" | "Send message" |
| "An error occurred" | "Couldn't save changes. Check your connection and try again." |
| "No data available" | "No orders yet. They'll appear here after your first sale." |
| "Get started today!" | "Start free, no card needed" |

### 15.4 Placeholder content
If the brief has no real content, write realistic, subject-specific copy, names, and data. Never leave lorem ipsum. Never invent fake testimonials, customer logos, or statistics presented as fact; use clearly labeled sample content or omit.

---

## 16. Accessibility (non-negotiable quality floor)

- Semantic HTML: `<header>`, `<nav>`, `<main>`, `<footer>`, `<button>`, `<a>`, proper heading order (one `h1`).
- Visible `:focus-visible` styles on every interactive element, styled to the brand. Never remove outlines without a replacement.
- Full keyboard operability and logical tab order; no keyboard traps; skip link.
- Contrast: text ≥ 4.5:1, large text and UI boundaries ≥ 3:1.
- Do not rely on color alone for meaning.
- Labels for every input; `aria-label` for icon-only buttons; `aria-live` for dynamic status messages; correct roles for custom widgets.
- Respect `prefers-reduced-motion`, text zoom up to 200%, and `prefers-color-scheme`.
- Touch targets ≥ 44px.
- Set `lang` on `<html>`. Provide meaningful `<title>` per page.
- Prefer native elements (`<dialog>`, `<details>`, `<button>`) over ARIA-heavy custom ones.

---

## 17. Performance and engineering hygiene

- Fast first paint; no layout shift (reserve media space, `font-display: swap`, size-adjusted fallback fonts).
- Inline critical CSS or keep CSS small; avoid shipping unused libraries.
- Lazy-load below-the-fold images and heavy components; use modern formats (WebP/AVIF).
- Prefer modern CSS (grid, flexbox, custom properties, container queries, `clamp()`, `:has()`, `text-wrap`) over JS for layout and state.
- Organize styles as tokens → base → layout → components → utilities with predictable specificity.
- Reuse components; avoid one-off styles. Document rules briefly (e.g. "cards: 12px radius, 24px padding").
- If using a framework (React, Vue, Svelte), keep components small and token-driven; if using Tailwind, extend the theme with the design tokens rather than using arbitrary values everywhere.
- No `localStorage`/browser storage assumptions in sandboxed previews unless the environment supports it; always wrap storage access in try/catch.

---

## 18. Design system tokens (starter)

Adapt every value to the project's own plan; do not ship these placeholder colors unchanged.

```css
:root {
  color-scheme: light dark;

  /* Color (REPLACE with palette derived from the subject) */
  --bg: #F7F9F8;
  --surface: #FFFFFF;
  --surface-2: #EEF2F0;
  --text: #16221E;
  --text-muted: #5A6B65;
  --border: #DCE5E1;
  --accent: #1F6F5C;
  --accent-hover: #195A4B;
  --accent-contrast: #FFFFFF;
  --success: #2E7D4F;
  --warning: #B7791F;
  --danger: #B3372E;
  --focus-ring: #1F6F5C;

  /* Type */
  --font-display: "Your Display Face", Georgia, serif;
  --font-body: "Your Body Face", system-ui, sans-serif;
  --fs-sm: 0.875rem;
  --fs-base: 1rem;
  --fs-md: 1.25rem;
  --fs-lg: clamp(1.5rem, 1.2rem + 1vw, 1.95rem);
  --fs-xl: clamp(2rem, 1.4rem + 2.2vw, 3rem);
  --fs-display: clamp(2.75rem, 1.5rem + 5vw, 5rem);
  --lh-tight: 1.08;
  --lh-body: 1.6;
  --measure: 65ch;

  /* Spacing */
  --space-1: 4px;  --space-2: 8px;   --space-3: 12px; --space-4: 16px;
  --space-5: 24px; --space-6: 32px;  --space-7: 48px; --space-8: 64px;
  --space-9: 96px; --space-10: 128px;
  --section-y: clamp(64px, 10vw, 128px);
  --gutter: clamp(16px, 4vw, 48px);
  --container: 1200px;

  /* Radius (pick one personality; vary by role) */
  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 16px;
  --radius-pill: 999px;

  /* Elevation */
  --shadow-1: 0 1px 2px rgb(20 30 25 / .06);
  --shadow-2: 0 1px 2px rgb(20 30 25 / .06), 0 8px 24px rgb(20 30 25 / .07);

  /* Motion */
  --ease: cubic-bezier(0.22, 1, 0.36, 1);
  --dur-fast: 150ms;
  --dur-med: 250ms;
  --dur-slow: 400ms;
}

@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #101413;
    --surface: #171C1A;
    --surface-2: #1F2523;
    --text: #E8ECEA;
    --text-muted: #9AA7A2;
    --border: rgb(255 255 255 / .08);
    --accent: #4FB89B;
    --accent-hover: #6CCAB0;
    --accent-contrast: #0B1411;
    --focus-ring: #4FB89B;
  }
}
:root[data-theme="dark"] {
  --bg: #101413; --surface: #171C1A; --surface-2: #1F2523;
  --text: #E8ECEA; --text-muted: #9AA7A2;
  --border: rgb(255 255 255 / .08);
  --accent: #4FB89B; --accent-hover: #6CCAB0; --accent-contrast: #0B1411;
  --focus-ring: #4FB89B;
}

/* Base */
*, *::before, *::after { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; scroll-padding-top: 80px; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font: var(--fs-base)/var(--lh-body) var(--font-body);
  -webkit-font-smoothing: antialiased;
}
h1, h2, h3 { font-family: var(--font-display); line-height: var(--lh-tight); letter-spacing: -0.02em; text-wrap: balance; margin: 0; }
h1 { font-size: var(--fs-display); letter-spacing: -0.035em; }
h2 { font-size: var(--fs-xl); }
h3 { font-size: var(--fs-lg); }
p { max-width: var(--measure); text-wrap: pretty; }
img, video, svg { max-width: 100%; display: block; }
.container { width: min(100% - 2 * var(--gutter), var(--container)); margin-inline: auto; }
.section { padding-block: var(--section-y); }
.num { font-variant-numeric: tabular-nums; }

:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: 3px; border-radius: 4px; }

/* Button */
.btn {
  display: inline-flex; align-items: center; justify-content: center; gap: .5em;
  min-height: 44px; padding: 0 var(--space-5);
  border: 1px solid transparent; border-radius: var(--radius-sm);
  background: var(--accent); color: var(--accent-contrast);
  font: 600 var(--fs-base)/1 var(--font-body); cursor: pointer;
  transition: background var(--dur-fast) var(--ease), transform var(--dur-fast) var(--ease);
}
.btn:hover { background: var(--accent-hover); }
.btn:active { transform: scale(.98); }
.btn[disabled] { opacity: .5; cursor: not-allowed; }

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important; animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important; scroll-behavior: auto !important;
  }
}
```

---

## 19. Final checklist (verify before delivering)

**Direction and originality**
- [ ] A design plan exists (palette, type, layout, principles) and passed the "default test"
- [ ] Palette, type, and layout derive from this subject, not from a reflexive look (cream+terracotta, black+acid accent, broadsheet, SaaS-card kit)
- [ ] No gradient-wash identity, glow buttons, glassmorphism everywhere, or pill-badge-over-headline
- [ ] No template chrome (all-caps eyebrows, middle-dot meta strings, "WORD — fragment" labels, "→" on everything)
- [ ] One memorable element; everything else restrained
- [ ] Decoration cut by roughly a third

**Type, color, icons**
- [ ] ≤ 2 type families, clear scale, tightened large headings, tabular numerals, curly quotes
- [ ] One accent, tinted neutrals, semantic colors, contrast verified
- [ ] One SVG icon set, consistent stroke, used with purpose, no emoji icons

**Layout and components**
- [ ] Spacing from the scale only; varied section rhythm; one left edge per section
- [ ] Asymmetry and hierarchy; not a grid of identical cards
- [ ] Radius varies by role; borders and subtle shadows, not heavy defaults
- [ ] Buttons, forms, cards, nav, tables share consistent rules

**States and behavior**
- [ ] Hover, focus-visible, active, disabled, loading, empty, error, success, extreme-data states designed
- [ ] Motion: one easing, consistent durations, transform/opacity only, one orchestrated moment, no decorative loops
- [ ] `prefers-reduced-motion` handled

**Responsive and accessible**
- [ ] Works at 320–1920px, no horizontal page scroll, 44px touch targets, `dvh` and safe areas handled
- [ ] Keyboard fully operable, visible focus, semantic HTML, labels and alt text, `lang` set
- [ ] Dark mode designed as its own palette (if applicable) with a persisted toggle

**Content**
- [ ] Specific, plain, user-perspective copy; verbs on buttons; consistent action names
- [ ] Errors explain the fix; empty states invite action
- [ ] No lorem ipsum, no fabricated testimonials, logos, or statistics

---

## 20. Quick reference: generic vs. designed

| Generic / generated | Designed / human |
|---|---|
| One sans, one weight | Two deliberate faces, real weight and size contrast |
| Purple-blue gradient hero | Hero built from the subject's own world (image, demo, bold type) |
| Three identical icon cards | Varied modules sized by importance, or no cards at all |
| Everything centered | Left-aligned with a clear edge; centering only for short items |
| Same padding on every section | Varied rhythm: airy, dense, airy |
| 24px radius + grey shadow everywhere | Radius by role; hairline borders; tinted layered shadows |
| Fade-up on every section | One orchestrated reveal; motion tied to user actions |
| "Unlock seamless productivity" | "Plan your week in under five minutes" |
| Only the happy path | Every state designed |
| Placeholder stats and fake logos | Real content or honestly labeled samples |

**Final instruction to the agent:** Choose a direction, write it down, justify it against the brief, apply it with discipline, and cut what does not serve it. The result should look like someone decided, not like something averaged.
