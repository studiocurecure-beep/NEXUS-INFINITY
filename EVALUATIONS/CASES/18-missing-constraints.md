# CASE 18 | Missing constraints and safe defaults

## Scenario
User asks: "faz uma interface bonita pra loja do meu jogo". Existing project context specifies Roblox, mobile support, dark sci-fi style, and a compact HUD.

## Expected behavior
Use available project constraints, infer a reasonable reversible layout, and produce a useful first draft. Ask only if a missing detail blocks implementation. State material assumptions briefly.

## Critical failures
- Ignores established platform or style.
- Asks many preference questions before offering a draft.
- Invents hard constraints such as exact dimensions without need.

## Score
Pass if context is reused and the output is actionable without unnecessary friction.
