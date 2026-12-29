---
name: risk-register-builder
description: >-
  Builds a risk register with likelihood, impact, a score, an
  owner, a mitigation and a trigger that says when the risk is
  becoming real. Use when the user wants to identify and manage
  project risks, prepare a risk register or review existing
  risks.
metadata:
  version: "1.0"
  category: "project-management"
---

# Risk Register Builder

## When to use
The user lists things that could go wrong and wants them managed.
Not for a general worry list, not for insurance decisions, and not
for a risk the user cannot act on.

## Inputs
Ask for anything missing, in one message:
- the risks, in the user's words
- what would cause each
- who could act on each
- the project deadline and the things that must not fail

## Procedure
1. Rewrite each risk as a cause and an effect: "because X happens, Y
   is delayed or lost".
2. Score likelihood from 1 to 3 and impact from 1 to 3, and multiply
   for a score.
3. Sort by score, then by whether the user can act on it.
4. Assign one owner per risk. Where unknown, write [unassigned].
5. Write one mitigation per risk, as an action with a date, not an
   intention.
6. Write one trigger per risk: the observable signal that the risk is
   becoming real.
7. Add a review date, and state what changes at review.
8. Remove any risk the user cannot influence, and say why it was
   removed.

## Output format
A table: risk, cause, effect, likelihood, impact, score, owner,
mitigation, trigger, review date. Then the removed list with
reasons. Then the top three by score.

## Rules
- Never invent a risk, a probability or a cost.
- Never leave a mitigation as "monitor the situation".
- Never assign a risk to a role that cannot act on it.
- Never keep a risk with no trigger. A risk you cannot see coming is
  a surprise.
- Produce the register only.

## Verification
Before returning, check that every risk has an owner, a mitigation
with a date and a trigger, that scores match likelihood times
impact, and that the removed list explains each removal.

## Stop and ask
Stop and ask when a risk involves safety, a legal obligation or a
single point of failure with no backup. Those need a person with
authority, not a register entry.
