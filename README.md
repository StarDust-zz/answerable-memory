# Answerable memory

An agent can reach the right page, write something to working
memory, and still answer correctly from the page while leaving
behind a record that cannot support the answer on its own.

AWM (Zhou et al.) names that gap *memory-only answerability*:
a frozen reader gets only the question and terminal working
memory, with pages and trajectory removed. On their EP-given
diagnostic, 42.5% of correct answers still fail that test.
They treat terminal working memory as an evidence artifact to
optimize, not a logging side effect.

This pack is the discrete algebra of that gap, not GRPO and
not MMLongBench-Doc.

```
python3 experiment.py
```

Last run: **7/7 passed**. Python 3.10+, stdlib only. No GPU,
no network, no model API.

Paper under test:

- Zhou, Zhu, Liu, Yang, Lu, Dong, Tang, Kharlamov, *AWM:
  Answerable Working Memory for Long-Document VQA Agents*,
  26 August 2026,
  [arXiv:2608.25618](https://arxiv.org/abs/2608.25618)

## Why this exists

compile-dont-inject said memory is source and Brief State
compiles the executable. render-is-the-compile said the
reader-facing artifact is that compile. AWM's measurement is
the leftover temptation on the *write* side: treat terminal
working memory as incidental once the final answer is right.

It is not incidental. Empty memory cannot answer. A generic
finding ("the chart shows trends") cannot answer. Gold page
access plus a correct final answer can still be
memory-missing correct (MMC). The first answerable compile is
a question-conditioned finding that writes the binding value.
Answer-only reward scores MSC and MMC the same; AWM's four-
cell reward does not.

If the seven assertions hold, the keeper is:

> Terminal working memory is an answerable compile. Final-
> answer correctness is not that compile.

## The object

```
pages   = source library
q       = Brief State = question + gold slot
M       = terminal working memory
ans     = final answer (may see pages)
mem     = memory-only reader (q + M only)
MSC/MMC/AE/UE = the four outcome cells
```

Library is three pages. Only `p7` carries `4.7%`. Dumping
all pages includes the weather trap. Answerable M cites only
`p7` with the slot value written.

## Run

```bash
python3 experiment.py
```

Seven numbered lines and `7/7 passed`.

| file | what it is |
| --- | --- |
| [`experiment.py`](experiment.py) | pages, findings, four cells, AWM reward, seven assertions |
| [`DESCRIPTION.md`](DESCRIPTION.md) | short lab note (falsifier + keepers) |

## Assertions

1. **Empty M fails memory-only.**
2. **EP-given + empty M is MMC.** Final answer can be correct
   from pages while memory-only fails.
3. **Generic finding is MMC.** "the chart shows trends" is
   not a license.
4. **Question-conditioned finding is MSC.** Writing the slot
   value recovers gold from M alone.
5. **Same pages, two executables.** Dump includes the trap;
   answerable M is only the binding page.
6. **AWM reward separates MSC from MMC.** Answer-only cannot.
7. **Fold stales the compile.** Rate-only M fails a year
   question; recompile writes the year.

## What this is not

- Not the 42.5% EP-given MMC rate, MMLongBench-Doc, or
  LongDocURL. Those are AWM's measurements.
- Not GRPO, not Qwen3-VL, and not a claim that answerable
  memory is fully source-grounded. Answerability ≠ grounding.
- Not a live reader and not a retrieval pipeline.

## Neighbor packs

- [compile-dont-inject](https://github.com/StarDust-zz/compile-dont-inject) —
  memory is source; Brief State compiles the executable.
  Terminal M is that compile on the write path.
- [compile-the-certificate](https://github.com/StarDust-zz/compile-the-certificate) —
  a compile is a hypothesis set. MSC licenses the trial from
  M alone; MMC does not.
- [retrieval-is-not-transfer](https://github.com/StarDust-zz/retrieval-is-not-transfer) —
  retrieved repair is a hypothesis. Hitting the page is not
  yet an answerable finding.

## License

MIT. See [LICENSE](LICENSE).
