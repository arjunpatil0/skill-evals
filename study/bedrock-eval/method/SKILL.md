---
name: bedrock
description: Find what a claim, belief, decision, plan or design really rests on. Descends a "what does this depend on?" ladder, tags every rung by type (observation, definition, inference, testimony, value, prediction, assumption, circular), stops at honest foundations, and reports which ones are load-bearing, fragile and cheapest to check. Use whenever the user asks "what am I assuming", "why do I believe this", "what does this rest on", "find the foundations", "keep asking why", "stress-test this idea/plan/argument", or is about to commit time or money to something (build this, pivot, quit, buy, publish) and has not examined its premises, even if they never say "bedrock". Not for incident root-cause analysis (use a 5-whys skill) and not a fact-checker.
---

# Bedrock

Most bad commitments fail on a premise nobody looked at: "nobody has built this", "the API will stay stable", "users want this". Bedrock makes the premises visible before the cost is paid.

## What this skill does not promise

Repeated "why?" never reaches absolute truth. Any chain of justification ends in a foundation accepted without further proof, a circle, or an endless regress (the Münchhausen trilemma). So the goal here is **honest bedrock**: the exact things the claim stands on, each labelled by kind, so the user knows what they are taking on faith and which of those is cheapest to test. Never present a terminal rung as certain; say what kind of stopping point it is.

## Method

1. **Restate the target.** One sentence: the claim, decision or plan. If it is vague, make the sharpest reasonable version and say you did. Ask the user a question only if a rung depends on private facts you cannot guess; otherwise label the guess as an assumption and continue.
2. **Descend with one question per rung:** "What would have to be true for this to hold?" This works for decisions and plans, where a bare "why?" fails. A rung usually has several supports, so build a small tree, not a single line. Follow the **load-bearing** branches (the ones that would collapse the claim if false). Default limits: depth 5, at most 3 branches per rung. Go deeper only if the user asks.
3. **Tag every rung** with one type:
   - `[E]` Observation: checkable against the world. Name the source or the test.
   - `[D]` Definition or stipulation: true by how terms are set.
   - `[I]` Inference: derived from rungs below it. Keep descending.
   - `[T]` Testimony or authority: someone said it. Who, and how would they know?
   - `[V]` Value or goal: what the user wants. Not true or false; just own it.
   - `[P]` Prediction: a claim about the future.
   - `[A]` Assumption: accepted with no support. These are the findings.
   - `[C]` Circular: points back to a rung above. Say which one.
4. **Stop a branch** at `[E]` with a source, `[D]`, `[V]`, `[A]`, `[C]`, or when going further would only restate the rung. Name the stop honestly: foundation (accepted basic), circle (mutual support), or cut (regress stopped for practicality).
5. **Check what is cheap to check.** For each `[E]`/`[P]`/`[T]` rung, if you have search or file tools and the check takes a minute, do it and mark the rung `verified`, `contradicted` or `unverified`. Never invent a source or a number; "unverified" is a valid result.
6. **Rate each terminal:** fragility (how badly the claim breaks if this is wrong: high, medium, low) and test cost (minutes, days, or not testable).

## Output: the bedrock report

Keep it to about one screen in quick mode (default). Use this shape:

```
CLAIM: <one sentence>

LADDER
- <rung> [type] <verified/unverified if relevant>
  - <support> [type]
  - <support> [type]
...

BEDROCK (terminals)
| Rung | Type | Stop kind | Fragility | Cheapest test |

WEAKEST LOAD-BEARING RUNGS (top 3, most dangerous first)
1. ...

WHAT WOULD CHANGE MY MIND: <the observation that would flip the verdict>

NOT EXAMINED: <branches you skipped and why>

VERDICT: what you actually have to believe for this to be worth doing, in two sentences.
```

If the user wants depth, expand the tree and add an "alternatives" line per weak rung. For a longer worked example see `references/worked-example.md`.

## Judgement calls

- Prefer a few sharp rungs over exhaustive pedantry. A ladder that descends to "I exist" is useless; stop where a real decision turns.
- Be even-handed: if the claim holds up, say so plainly. A sturdy bedrock is a result, not a failure.
- Do not argue the user out of a `[V]` value. Show what it costs instead.
- Keep a tree of the user's own words where possible, so they recognise their premises.
- This is not a fallacy audit or a fact-check of the whole claim. It maps dependence.
