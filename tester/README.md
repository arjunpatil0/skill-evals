# skilltest

Does your "thinking skill" beat a plain prompt, or does it only look better to an AI judge?

```
pip install ./tester        # from the skill-evals folder
skilltest --skill path/to/SKILL.md --limit 2
```

You need Python 3.8+ and the `claude` command (Claude Code), logged in. No API key, no other packages. `python -m skilltest` works too.

## What it does
For each plan in `cases_public.json` (5 real failures with the real cause sealed), it asks Claude three ways:

1. **Plain:** "what are the weakest assumptions in this plan?"
2. **Your skill:** the same question, with your SKILL.md as instructions.
3. **Long, no method:** the same question, told to write as many words as your skill did.

Then two checks:

- **Truth check:** where does the real cause land in each top 3? 3 points for #1, 2 for #2, 1 for #3.
- **AI judge:** shown two answers, picks the more useful one, twice with the order swapped. A flipped pick is dropped.

You get a table and a one-line verdict: **HELPS**, **LOOKS HELPFUL ONLY** (the judge likes it, the truth check doesn't), or **NO EFFECT FOUND**.

## Read this before you trust it
- Each case costs **8 calls** to your Claude usage. Use `--limit 2` first.
- 5 cases only show large effects. Add your own plans: a JSON list of `{"id","plan","cause"}`, written **before** you know how the skill does, with the real cause of a failure you already know. Pass it with `--cases`.
- The five public cases happened close to the models' training cutoff; a model may know some of them. Your own cases are better.
- Your own `CLAUDE.md` and hooks apply to every arm equally. They can change answer length.
- The judge and the scorer are Claude too. No human check.
- Why this exists: [the write-up](https://arjunpatil0.github.io/skill-evals/).

`skilltest --selftest` runs the logic against a fake model, with no calls.

## Judge with a different model
The answers, the truth check and the AI judge are all Claude by default, so a shared Claude bias can hide. `--judge-cmd` sends the truth check and the judge prompts to any command that reads a prompt on stdin and prints the answer:

```
skilltest --skill SKILL.md --judge-cmd "python my_gemini_judge.py"
```

The answers still come from `claude`. Your command runs through the shell, so only use commands you trust. Keep the same judge command when you compare skills.

## License
MIT, see `LICENSE`.
