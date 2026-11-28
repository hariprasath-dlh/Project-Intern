# UI/UX engineering

Before frontend work, present relevant design concepts and obtain explicit approval. Ask for visual references, brand, audience, platform, accessibility, preferred visual tone, color, typography, layout, navigation and interactions. Do not impose a personal style. For imported UI, preserve design unless the user approves a change.

- Derive screens and flows from requirements and approved API contracts. Map actions to actual business capabilities; cover validation, loading, empty, error, success, permission-denied and offline states as applicable. No dead buttons or misleading features.
- Use a simple design system: tokens for color/spacing/type, reusable components, consistent controls, responsive breakpoints, readable hierarchy. Plan desktop/tablet/mobile behavior explicitly. Avoid decorative complexity, horizontal overflow and excessive animation; respect reduced-motion preferences.
- Plan accessibility: semantic controls, keyboard navigation, visible focus, labels, contrast, meaningful alternative text, accessible feedback and touch targets. Choose applicable WCAG targets with the user when required; do not claim conformance without evidence.
- Show a compact screen/action matrix, visual concept and responsive behavior. Obtain approval before implementation and before significant visual/structural changes. If external tool owns frontend, only plan design now; do not generate actual frontend until backend gate passes.

Output: approved UI brief (screens, navigation, states, design system, responsive and accessibility criteria) referenced from the roadmap. Do not create unnecessary mockups or design files without need.
