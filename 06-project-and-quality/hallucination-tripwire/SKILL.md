---
name: hallucination-tripwire
description: >-
  Adds uncertainty rules and a verification gate to any
  workflow: every fact must be traceable to supplied material,
  missing facts must be marked rather than filled, and the
  output must end with a list of what was assumed. Use when the
  user wants to make an AI output safer, add fact-checking to a
  Skill or reduce invented details.
metadata:
  version: "1.0"
  category: "quality"
---

# Hallucination Tripwire

## When to use
The user wants to harden an existing Skill or workflow against
invented facts. Not for a one-off check of a single output, which
is the fact-checker Skill, and not for creative writing.

## Inputs
Ask for anything missing, in one message:
- the Skill or workflow to protect
- the kinds of fact it produces: numbers, dates, names, quotes,
  sources, legal references
- what the output is used for, and who reads it

## Procedure
1. List the fact types the workflow produces.
2. For each type, write a rule that says where the value must come
   from.
3. Write the marker to use when a value is missing: [missing],
   [assumed], [unverified].
4. Write the rule that no marker may be removed or replaced without a
   supplied source.
5. Add a final gate: before returning, list every [assumed] and
   [unverified] item.
6. Add a confidence rule: no sentence may state certainty about
   something marked unverified.
7. Add a refusal rule for the specific categories the user names,
   such as legal or medical conclusions.
8. Write three test inputs that would tempt the workflow to invent: a
   missing number, a plausible name, a plausible source.

## Output format
The rule block, ready to paste into a Skill's Rules and
Verification sections, then the three test inputs, then the
expected behaviour for each.

## Rules
- Never write a rule so general that it cannot be checked.
- Never rely on "be accurate". Name the source of each fact type.
- Never allow a marker to be silently filled later.
- Never add a rule the workflow cannot follow, such as requiring a
  source for an opinion.
- Produce the rule block only.

## Verification
Before returning, check that every fact type has a rule, that each
marker is defined, and that the final gate requires the
assumptions list.

## Stop and ask
Stop and ask when the output will be used for a decision about a
person's money, health or legal position. In those cases the
answer is not a better prompt, it is a person checking.
