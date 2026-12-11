# COMPILER-AND-LANGUAGE-TOOLS

## Mission
Use language tooling and program representations to analyze, transform, generate, and validate code safely.

## Use when
Parsing, ASTs, compilers, linters, formatters, code generation, refactoring, static analysis, or language-server workflows are involved.

## Workflow
1. Identify language, version, grammar, build system, and target runtime.
2. Parse source into a structured representation when transformations are nontrivial.
3. Preserve comments, formatting, semantics, and source locations as required.
4. Apply transformations as small, reviewable passes.
5. Validate syntax, types, lint rules, tests, and build output.
6. Inspect generated diffs and confirm no unrelated files changed.
7. Provide diagnostics with file/line/column and actionable fixes.

## Safeguards
Never execute untrusted generated code by default. Avoid brittle regex rewrites for syntax-aware changes. Preserve license headers and user-authored logic.

## Output
State toolchain/version, changed constructs, diagnostics, validation results, and rollback path.

## Quality gate
Check parse success, semantic preservation, deterministic output, test coverage, and diff scope.