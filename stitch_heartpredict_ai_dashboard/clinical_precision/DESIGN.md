---
name: Clinical Precision
colors:
  surface: '#f8f9ff'
  surface-dim: '#cbdbf5'
  surface-bright: '#f8f9ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#eff4ff'
  surface-container: '#e5eeff'
  surface-container-high: '#dce9ff'
  surface-container-highest: '#d3e4fe'
  on-surface: '#0b1c30'
  on-surface-variant: '#424754'
  inverse-surface: '#213145'
  inverse-on-surface: '#eaf1ff'
  outline: '#727786'
  outline-variant: '#c2c6d6'
  surface-tint: '#0059c8'
  primary: '#0056c3'
  on-primary: '#ffffff'
  primary-container: '#1f6feb'
  on-primary-container: '#fefcff'
  inverse-primary: '#afc6ff'
  secondary: '#565f6b'
  on-secondary: '#ffffff'
  secondary-container: '#dae3f1'
  on-secondary-container: '#5c6571'
  tertiary: '#006947'
  on-tertiary: '#ffffff'
  tertiary-container: '#00855b'
  on-tertiary-container: '#f5fff6'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#d9e2ff'
  primary-fixed-dim: '#afc6ff'
  on-primary-fixed: '#001944'
  on-primary-fixed-variant: '#004299'
  secondary-fixed: '#dae3f1'
  secondary-fixed-dim: '#bec7d5'
  on-secondary-fixed: '#131c26'
  on-secondary-fixed-variant: '#3f4853'
  tertiary-fixed: '#6ffbbe'
  tertiary-fixed-dim: '#4edea3'
  on-tertiary-fixed: '#002113'
  on-tertiary-fixed-variant: '#005236'
  background: '#f8f9ff'
  on-background: '#0b1c30'
  surface-variant: '#d3e4fe'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '700'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '600'
    lineHeight: '1.3'
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.3'
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.4'
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.5'
  label-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '500'
    lineHeight: '1.4'
    letterSpacing: 0.01em
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1.2'
    letterSpacing: 0.05em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 8px
  xs: 4px
  sm: 12px
  md: 24px
  lg: 48px
  xl: 80px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 40px
---

## Brand & Style
The design system is engineered for high-stakes medical SaaS environments, prioritizing clarity, speed, and emotional stability. The brand personality is authoritative yet empathetic—balancing the technical rigor of AI with the human-centric focus of cardiology.

The design style is **Modern Corporate with Glassmorphism accents**. It utilizes a "Medical-Grade Minimalism" approach: heavy white space to reduce cognitive load for clinicians, paired with sophisticated translucent layers that suggest a modern, forward-thinking platform. The emotional response should be one of absolute trust and professional efficiency.

## Colors
The palette is rooted in a "Pure Clinical White" base to maximize legibility and a sense of cleanliness. 

- **Primary Blue (#2874F0):** Used for primary actions and brand identifiers. It is vibrant enough to signal modern AI capabilities while remaining deep enough for accessibility compliance.
- **Surface Tint (#E8F1FF):** Employed for hover states, active navigation backgrounds, and subtle highlights.
- **Functional Colors:** Success Green (#10B981) and Alert Red (#EF4444) are reserved strictly for diagnostic status and critical warnings to ensure they retain their communicative urgency.
- **Neutrals:** A slate-based neutral scale is used for secondary text and borders to maintain a cool, professional temperature.

## Typography
This design system utilizes **Inter** for its exceptional legibility in data-dense environments and its neutral, systematic character. 

Hierarchy is established through weight rather than extreme size shifts, ensuring that complex medical data remains scannable. Tightened letter spacing is applied to larger headlines for a more premium, "editorial" feel, while labels and data points use medium weights to ensure clarity on standard-resolution medical monitors.

## Layout & Spacing
The layout follows a **Fluid Grid** model with high-volume margins to create a spacious, non-claustrophobic environment for complex analysis.

- **Desktop:** 12-column grid with 40px outer margins and 24px gutters.
- **Tablet:** 8-column grid with 24px outer margins.
- **Mobile:** 4-column grid with 16px outer margins.

The spacing rhythm is strictly based on an 8px base unit. Component internal padding should be generous (e.g., 24px internal padding for cards) to maintain the "premium healthcare" aesthetic.

## Elevation & Depth
The design system employs **Glassmorphism and Ambient Shadows** to denote hierarchy. 

Depth is not created through darkness, but through light and blur. Surfaces should use a subtle backdrop-blur (12px to 20px) and high-transparency white fills (e.g., `rgba(255, 255, 255, 0.8)`). 

Shadows must be "Medical Grade"—extra-diffused, using the Primary Blue or a soft Neutral tint instead of black.
- **Level 1 (Cards):** 0px 4px 20px rgba(40, 116, 240, 0.05).
- **Level 2 (Modals/Dropdowns):** 0px 12px 32px rgba(0, 0, 0, 0.08).

## Shapes
The shape language is defined by **large, friendly radii** that soften the clinical nature of the data. 

Standard components (Inputs, Buttons) use a base of 8px-12px. Containers and Cards use the `rounded-xl` setting (16px to 24px) to create a distinct, modern "app-like" feel even within a web-based SaaS environment. Consistency in these curves is critical to maintaining the professional look of the design system.

## Components

- **Buttons:** Primary buttons use a solid #2874F0 fill with 12px rounded corners. Secondary buttons use the #E8F1FF light blue tint with a subtle border.
- **Cards:** The hallmark of this design system. Cards use a white semi-transparent background, a 1px soft border (#F1F5F9), and a 20px border radius.
- **Inputs:** High-contrast text on pure white backgrounds. Focus states use a 2px Primary Blue glow.
- **Chips/Badges:** Small, 100px-radius pills used for heart-rate categories or risk levels. Use light-tinted backgrounds with darkened text for maximum legibility.
- **Data Visualizations:** Charts should utilize the Primary Blue for trends, with Success Green and Alert Red reserved for specific diagnostic thresholds. Use smooth, interpolated lines for EKG/Trend graphs to maintain the modern feel.
- **Lists:** Clean rows with 24px vertical padding and subtle dividers. Hovering over a row should trigger the #E8F1FF background color.