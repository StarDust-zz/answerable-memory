# Answerable memory

Final-answer correctness and evidence-page access do not
imply that terminal working memory alone can answer. The
saved record is a compile. Memory-missing correct (MMC)
is a distinct failure cell.

**Falsifier:** Empty M is memory-answerable; EP-given + empty
or generic M is MSC rather than MMC; a generic finding
recovers the gold from M alone; question-conditioned M fails
memory-only; dumping all page addrs equals the compiled
sources; answer-only reward separates MSC from MMC, or AWM
reward collapses them; folding to a new question leaves the
old M answerable for the new slot.

## Source

Zhou, Zhu, Liu, Yang, Lu, Dong, Tang, Kharlamov. *AWM:
Answerable Working Memory for Long-Document VQA Agents.*
arXiv:2608.25618, 26 August 2026.
https://arxiv.org/abs/2608.25618

This is not MMLongBench-Doc, not the 42.5% EP-given MMC
rate, and not GRPO training. Those are the paper's
measurements. This pack is the discrete contract: page
access ≠ answerable M; generic finding ≠ license; the
terminal record is a compile.

Public neighbors: [compile-dont-inject](https://github.com/StarDust-zz/compile-dont-inject),
[render-is-the-compile](https://github.com/StarDust-zz/render-is-the-compile)
(pack ready locally if not yet pushed).

## Object

```
pages   = source library (page images / text)
q       = Brief State = current question + gold slot
M       = terminal working memory (findings)
ans     = final answer (may still see pages)
mem     = memory-only reader answer (q + M only)
MSC     = ans correct and mem correct
MMC     = ans correct and mem fails
AE      = ans wrong and mem correct
UE      = both fail
```

Empty or generic M with gold pages is MMC. A question-
conditioned finding that writes the slot value is the first
answerable compile. Dumping every page is AMMI. Fold the
question and the old M is stale.

## What ran (7/7)

1. Empty M fails memory-only.
2. EP-given + empty M: final answer correct, cell MMC.
3. Generic finding + page context is MMC, not MSC.
4. Question-conditioned finding recovers gold from M alone.
5. Dump includes trap page; answerable M is only the binding page.
6. AWM reward separates MSC from MMC; answer-only cannot.
7. Fold Q→q2 stales rate-only M; recompile writes the year.

## Keepers

If 7/7 pass, the object that is now a fact is: **terminal
working memory is an answerable compile.** Correct final
answers can leave an unanswerable M. Page access is not that
compile. A generic finding is not a license. Answer-only
reward cannot see the MMC cell.
