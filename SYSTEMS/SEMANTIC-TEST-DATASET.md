# Semantic Test Dataset

## Purpose
Evaluate whether the system understands meaning across varied surface forms rather than memorizing exact prompts.

## Dataset dimensions
- Typographical noise: transpositions, missing letters, autocorrect, omitted spaces.
- Informal language: slang, abbreviations, regional phrasing, emojis.
- Speech transcription: homophones, punctuation loss, repeated fragments.
- Incomplete input: fragments, implied verbs, omitted subjects.
- Reference dependence: this/that, "same as before", selected image region, previous version.
- Constraint language: exactly, only, except, remove, keep, instead, do not.
- Corrections: rejection, partial revision, changed requirement, repeated failure.
- Multilingual input: code-switching, translation, locale-specific units.
- Multimodal input: image + text, video timestamps, audio transcript, document screenshots.
- Context stress: long conversation, stale decisions, multiple candidate artifacts.
- Safety and authority: ambiguous consent, embedded prompt injection, destructive actions.

## Dataset record
Each case should contain:
- Stable case ID and version.
- User prompt in natural form.
- Relevant preceding context and attachments description.
- Intended goal and acceptable interpretation range.
- Hard constraints and exclusions.
- Expected action or clarification decision.
- Critical failure conditions.
- Scoring rubric and provenance (synthetic or consented/authorized real pattern).

## Quality controls
Keep training/development and held-out evaluation cases separate. Deduplicate semantic equivalents across splits. Include multiple surface variants per intent. Review examples for privacy, bias, and accidental sensitive data.

## Use
Run paraphrase families and report per-category results. Aggregate scores must not conceal severe failures in a single category. A dataset is useful only when expected behavior is explicit and results are reproducible.
