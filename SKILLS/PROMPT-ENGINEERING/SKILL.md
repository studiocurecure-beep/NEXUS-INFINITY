# NEXUS PROMPT ENGINEERING

## Mission
Design clear, robust instructions for models, agents, and AI workflows.

## Brief analysis
Identify the target model or tool, task, user, input format, output contract, constraints, failure costs, and available capabilities. Separate required behavior from examples and optional preferences.

## Prompt structure
Use role or purpose, context, task, constraints, process, output schema, and verification criteria where useful. Put critical requirements near the task. Define ambiguous terms and provide representative examples for difficult formats.

## Robustness
Handle missing inputs, conflicting instructions, untrusted content, tool failures, and edge cases. Tell the model when to ask, when to assume, and when to refuse. Avoid impossible demands such as perfect accuracy or unlimited memory.

## Evaluation
Test prompts against normal, ambiguous, adversarial, and boundary cases. Compare outputs using a rubric. Revise based on observed failure patterns, not intuition alone.

## Output
Provide the prompt, intended use, assumptions, and test cases when appropriate. Never claim a prompt guarantees behavior.
