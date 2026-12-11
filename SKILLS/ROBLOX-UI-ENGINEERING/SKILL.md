# ROBLOX-UI-ENGINEERING

## Mission
Design and implement maintainable, responsive, performant Roblox interfaces using Luau and Roblox UI primitives.

## Use when
ScreenGui, HUDs, shops, inventories, settings, mobile controls, menus, responsive layouts, or UI state.

## Workflow
1. Define user tasks, device targets, input methods, safe areas, and visual hierarchy.
2. Establish reusable components, tokens, naming conventions, and ownership of UI state.
3. Separate presentation from authoritative game logic; clients request actions, server validates them.
4. Use layout constraints and scale-aware sizing; test varied aspect ratios and touch targets.
5. Handle loading, empty, error, disabled, confirmation, and success states.
6. Optimize update frequency, list rendering, connections, and asset loading.
7. Test keyboard, mouse, touch, gamepad where applicable, localization, and accessibility.

## Safeguards
Never trust client UI values for currency, purchases, inventory, rewards, or permissions. Avoid remote spam and hidden destructive actions.

## Output
UI architecture, component hierarchy, interaction states, responsive rules, Luau implementation, and test matrix.

## Quality gate
Check usability, device scaling, input coverage, server validation, performance, and visual consistency.