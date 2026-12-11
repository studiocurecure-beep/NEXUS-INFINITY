# NEXUS Skill Quality Standard

Use this standard when creating, reviewing, or updating any Skill.

## 1. Discoverability
- Use a specific, consistent, action-oriented name.
- The description states both the capability and when to invoke it.
- Avoid vague labels and duplicate triggers.
- Keep metadata concise and distinguish neighboring Skills.

## 2. Useful instructions
- Define mission, inputs, workflow, safeguards, failure handling, and output.
- Assume the model already knows generic background facts; add domain-specific procedures.
- Use concrete examples and decision rules where they change behavior.
- Match instruction strictness to risk: flexible for creative work, exact for fragile operations.

## 3. Progressive disclosure
- Keep the entry Skill focused.
- Move lengthy references, examples, schemas, and checklists into linked files.
- Link supporting files directly from SKILL.md; avoid deeply nested references.
- Load only the material relevant to the current task.

## 4. Execution quality
- Include verification steps for important outputs and side effects.
- Explain recovery paths for common failures.
- Scripts should perform useful deterministic work rather than merely telling the model to do it.
- List dependencies and assumptions; avoid unexplained constants.

## 5. Evaluation
- Create at least three realistic cases for a new or materially changed Skill.
- Include a normal case, an edge case, and a failure/adversarial case.
- Score against explicit acceptance criteria.
- Run regression cases after changes and record the environment.
- Never report tests as passed unless they were actually executed.

## 6. Maintenance
- Avoid time-sensitive facts in permanent instructions.
- Use consistent terminology and examples.
- Review overlap before creating a new Skill.
- Update README and routing documentation when adding a module.
- Record why the Skill exists and what existing capability it does not duplicate.
