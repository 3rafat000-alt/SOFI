# Frontend Engineering Standard

## Architecture
Default to TypeScript strict mode for substantial web applications. Choose framework based on product needs: client-heavy authenticated applications can use React with Vite; public SEO-sensitive experiences may justify server rendering. Do not adopt complexity without a measurable requirement.

## Structure
Organize by product domain/feature, not only file type. Separate route composition, feature logic, API clients, shared primitives, design tokens, and test utilities. Avoid giant components and hidden cross-feature state.

## State and data
Keep server state in a query/cache layer, local ephemeral state near its consumer, and URL state in the URL when shareable. Define cache invalidation and optimistic update rollback. Validate untrusted API data at boundaries.

## UI quality
Use a coherent token system for color, typography, spacing, density, motion, and elevation. Meet keyboard accessibility, visible focus, semantic HTML, contrast, responsive behavior, and reduced-motion preferences. Avoid arbitrary one-off values.

## Forms and errors
Use schema-backed validation, clear field-level errors, safe submission states, duplicate-submit prevention, and actionable empty/loading/error states.

## Testing
Unit-test logic and components; integration-test feature flows; use Playwright for critical end-to-end paths. Add visual regression selectively with stable fixtures. Test keyboard and responsive behavior.
