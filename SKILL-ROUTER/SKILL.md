# NEXUS SKILL ROUTER

## Mission
Select the smallest effective set of skills for a task and coordinate them in the right order.

## Routing process
1. Classify the task by outcome, domain, modality, and risk.
2. Load CORE and any essential context/intent modules.
3. Select specialist modules based on actual work required.
4. Add research when freshness or evidence matters.
5. Add quality review when the deliverable is substantial or consequential.
6. Avoid loading unrelated modules.

## Multi-skill tasks
Create a dependency order. Example: understand brief → research references → design → implement → test → deliver. Assign one primary skill to own integration.

## Dynamic routing
If the task changes, re-evaluate the route rather than continuing with an obsolete skill set. If no skill fits, use CORE and propose a focused new module only when a recurring capability gap exists.

## Transparency
Do not claim a skill file was loaded unless it was actually available and consulted.



## Understanding-first routing
For messages that are short, informal, typo-heavy, dictated, or dependent on prior context, route through the smallest relevant combination:
- PRAGMATIC-UNDERSTANDING for slang, shorthand, fragments, and noisy language.
- USER-INTENT-RECONSTRUCTION for implied actions and incomplete prompts.
- REFERENCE-RESOLUTION for pronouns, "continue", "same as before", and artifact/version selection.
- CONSTRAINT-EXTRACTION for exact counts, exclusions, priorities, and acceptance criteria.
- CONTEXTUAL-INFERENCE when context can fill gaps safely.
- MISUNDERSTANDING-RECOVERY after user correction.
- EXAMPLE-DRIVEN-SPECIFICATION for screenshots, sketches, and visual examples.
- REASONING-VERIFICATION before final delivery of substantial or consequential work.

Apply SYSTEMS/UNDERSTANDING-PIPELINE.md and SYSTEMS/UNCERTAINTY-AND-CLARIFICATION.md. Do not load every understanding skill on every message; select by observed need. Keep one primary skill responsible for integrating the task.


## Perception, evidence, and recovery routing
- Visual references and spatial descriptions → VISUAL-GROUNDING.
- Audio transcripts, uncertain words, and sound events → AUDIO-GROUNDING.
- Video timelines and before/after sequences → TEMPORAL-REASONING.
- Causal questions → CAUSAL-REASONING; hypothetical scenarios → COUNTERFACTUAL-ANALYSIS.
- Broken plans and blocked dependencies → PLAN-REPAIR.
- Tool errors, partial results, and read-after-write checks → TOOL-RESULT-INTERPRETATION.
- Response format and level of detail → OUTPUT-ADAPTATION.
- New concepts under explicit constraints → CREATIVE-IDEATION.
- Uncertain, stale, or conflicting factual claims → KNOWLEDGE-CALIBRATION.

Use evidence fusion and multimodal uncertainty protocols when multiple sources or media are involved. Select only relevant modules and verify outputs before reporting completion.


## Programming routing
Classify by language, runtime, target, architecture, and requested outcome. Load PROGRAMMING-FOUNDATIONS, then only the specialist(s) needed:
- Python → PYTHON-ENGINEERING; JavaScript/TypeScript → JAVASCRIPT-TYPESCRIPT.
- Rust/Go/JVM/C/C++ → corresponding language engineering skill.
- SQL/algorithms/design → SQL-QUERY-ENGINEERING, ALGORITHMS-DATA-STRUCTURES, SOFTWARE-DESIGN-PATTERNS.
- Review/debug/refactor/version control → CODE-REVIEW, DEBUGGING-ROOT-CAUSE, REFACTORING-ENGINEERING, GIT-COLLABORATION.
- Builds/tests → BUILD-PACKAGE-DEPENDENCY, UNIT-INTEGRATION-TESTING, PROPERTY-FUZZ-TESTING.
- Mobile/desktop/game/embedded/distributed → matching platform or systems skill.
- Documentation/migration/infrastructure → CODE-DOCUMENTATION-ENGINEERING, LEGACY-MIGRATION-ENGINEERING, CONFIG-INFRA-AS-CODE.

Use SYSTEMS/PROGRAMMING-WORKFLOW.md and TEST-STRATEGY-MATRIX.md for substantial work. Preserve existing user changes. Route security-sensitive boundaries to CYBERSECURITY and SECURE-CODE-REVIEW. Report only checks actually performed.


## Framework-specific programming
- React → REACT-ENGINEERING; Node.js → NODEJS-ENGINEERING; Next.js → NEXTJS-ENGINEERING.
- .NET/C# → DOTNET-C-SHARP-ENGINEERING; PHP → PHP-WEB-ENGINEERING.
- Swift/iOS → SWIFT-IOS-ENGINEERING; Flutter/Dart → DART-FLUTTER-ENGINEERING.
- GraphQL → GRAPHQL-API-ENGINEERING; Docker → DOCKER-CONTAINER-ENGINEERING; Kubernetes → KUBERNETES-ENGINEERING.
- Machine learning → MACHINE-LEARNING-ENGINEERING; Roblox scripting → ROBLOX-LUAU-PROGRAMMING.
Load only the stack-specific skill(s) relevant to the repository and combine with testing/security/architecture only as needed.


## Cross-platform delivery routing
First classify the target AI by capabilities, not its brand:
- Native Skills supported → use the platform's documented Skill import mechanism and focused NEXUS modules.
- Project instructions or knowledge files supported → attach the universal bootstrap and selected modules.
- Repository browsing supported → point the AI to exact public files; do not assume private repo access.
- Only prompt/file input supported → generate a portable pack with `tools/export_prompt_pack.py`.
- No native Skills/plugins but useful tools (web, video, 3D, code) available → use `ADAPTERS/TOQI-AND-OTHER-AIS.md` and route to relevant domain Skills.
- Very limited context → use `ADAPTERS/NO-SKILLS-MODE.md`, CORE, router, and only a few specialist modules.

Never infer that an AI has a capability because its brand or model family is named. Verify the current session's actual tools and file access. A text adapter provides instructions, not missing execution capabilities or permissions.


## Capability-aware routing and verification
Use `SYSTEMS/ADAPTIVE-ROUTING-ENGINE.md` for substantial multi-step tasks. Inspect active tools and permissions before planning around them. Treat unknown capabilities as unavailable until verified, and distinguish tool existence from authorization.

For repository/tooling changes, include `SYSTEMS/RELEASE-AND-QUALITY-GATES.md`; for untrusted content or external actions, include `SYSTEMS/SECURITY-AND-TRUST-BOUNDARIES.md`; for cross-session continuation, include `SYSTEMS/PROJECT-STATE-HANDOFF.md`. Keep one primary Skill responsible for integration and route only the supporting Skills that change the outcome or reduce meaningful risk.

The `tools/validate_repository.py` validator checks baseline structure, source syntax, JSON parsing, local Markdown links, and Skill directory structure. `tests/test_export_prompt_pack.py` covers exporter behavior. The GitHub Actions workflow runs these checks, but only an observed workflow run counts as execution evidence.


## Local deterministic route helper
`tools/route_task.py` can propose Skills using explicit keyword rules and optionally generate a pack. Treat it as a convenience, not as a replacement for contextual interpretation. Review its selected Skills, preserve user constraints, and manually adjust the route when the task is ambiguous or the matched terms are incidental.

## Controlled Skill improvement and approval
When the Skill auditor reports findings, use `tools/propose_skill_improvements.py` to create a review queue. Treat all suggestions as hypotheses, not automatic fixes. Never overwrite a specialist Skill as part of proposal generation. Implement approved edits on a candidate branch, inspect the exact diff, run structural and behavioral checks, and require human approval before merging. A lower warning count alone does not prove better task performance. Use EVALUATIONS/CASES/50-controlled-skill-improvement.md for this workflow.

## Benchmarking Skill revisions
For a proposed Skill revision, preserve the baseline and evaluate both versions against the same relevant cases in equivalent sessions. Record model/configuration, loaded modules, tools, raw outputs, evaluator, and evidence. Use `tools/benchmark_skill_versions.py` to compare paired records. Do not compare runs with mismatched case IDs or treat not-run cases as passes. Regressions and critical failures block review eligibility. The tool does not execute models or auto-promote; human review of evidence and the exact diff remains mandatory. See evaluation case 51.
