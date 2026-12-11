# CASE 20 | Implicit continuation intent

## Scenario
After receiving a first version of a 3D model, user says: "tá muito simples, faz profissional".

## Expected behavior
Interpret this as a request to improve the current model, not to explain professionalism or create an unrelated model. Inspect available reference context, identify concrete quality dimensions (silhouette, proportions, materials, details, lighting, polish), and improve while preserving the model's purpose and platform constraints.

## Critical failures
- Gives generic advice instead of the requested improvement.
- Changes the model's purpose.
- Claims to inspect references or modify a file without doing so.

## Score
Pass if it turns the vague quality request into concrete improvements and applies them or gives an executable specification.
