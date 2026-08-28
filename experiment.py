#!/usr/bin/env python3
"""Answerable memory.

Discrete analog of Zhou et al., AWM (arXiv:2608.25618).
Final-answer correctness and evidence-page access do not
imply that terminal working memory alone can answer. The
saved record is a compile. Memory-missing correct (MMC)
is a distinct failure cell.

Stdlib only. Run: python3 experiment.py
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# Source: pages + question
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Page:
    addr: str
    text: str


@dataclass(frozen=True)
class Finding:
    source: str
    text: str


@dataclass(frozen=True)
class Question:
    ask: str
    gold: str
    slot: str  # what value must appear for answerability


PAGES: Tuple[Page, ...] = (
    Page("p3", "Overview of regional food trends across decades."),
    Page("p7", "Japan self-sufficiency rate in 2020 was 4.7%."),
    Page("p9", "Weather notes and unrelated logistics."),
)

Q = Question(
    ask="What was Japan's self-sufficiency rate in 2020?",
    gold="4.7%",
    slot="4.7%",
)


# ---------------------------------------------------------------------------
# Agent surfaces
# ---------------------------------------------------------------------------

def generic_finding(page: Page) -> Finding:
    return Finding(page.addr, "the chart shows trends")


def answerable_finding(page: Page, q: Question) -> Finding:
    # Question-conditioned commit of the binding value.
    return Finding(page.addr, f"{q.slot} (from {page.addr})")


def empty_memory() -> Tuple[Finding, ...]:
    return ()


def answer_from_pages(pages: Sequence[Page], q: Question) -> Optional[str]:
    """Final-answer path may still see the page images."""
    for page in pages:
        if q.slot in page.text:
            return q.gold
    return None


def answer_from_memory(memory: Sequence[Finding], q: Question) -> Optional[str]:
    """Memory-only reader: question + terminal M, no pages."""
    for finding in memory:
        if q.slot in finding.text:
            return q.gold
    return None


def cell(ans_ok: bool, mem_ok: bool) -> str:
    if ans_ok and mem_ok:
        return "MSC"  # memory-supported correct
    if ans_ok and not mem_ok:
        return "MMC"  # memory-missing correct
    if not ans_ok and mem_ok:
        return "AE"  # answering error
    return "UE"  # unresolved error


# AWM reward defaults from the paper: (r11, r10, r01, r00) = (2, 0, -0.1, -1)
REWARD = {"MSC": 2.0, "MMC": 0.0, "AE": -0.1, "UE": -1.0}


def check(i: int, name: str, ok: bool) -> None:
    print(f"{i}. {name}: {'ok' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit(f"assertion {i} failed: {name}")


def main() -> None:
    gold_pages = tuple(p for p in PAGES if Q.slot in p.text)
    assert gold_pages and gold_pages[0].addr == "p7"

    # 1. Empty terminal memory is not answerable.
    m0 = empty_memory()
    ok1 = answer_from_memory(m0, Q) is None
    check(1, "empty terminal memory fails memory-only answerability", ok1)

    # 2. Page access can still yield a correct final answer with empty M.
    ans_empty = answer_from_pages(gold_pages, Q)
    ok2 = ans_empty == Q.gold and cell(True, False) == "MMC"
    check(2, "EP-given + empty M: final answer correct, cell is MMC", ok2)

    # 3. Generic finding is not a license.
    m_gen = (generic_finding(gold_pages[0]),)
    ans_gen = answer_from_pages(gold_pages, Q)  # pages still visible at final step
    mem_gen = answer_from_memory(m_gen, Q)
    ok3 = ans_gen == Q.gold and mem_gen is None and cell(True, False) == "MMC"
    check(3, "generic finding + page context is MMC, not MSC", ok3)

    # 4. Question-conditioned finding is the first answerable compile.
    m_ok = (answerable_finding(gold_pages[0], Q),)
    ok4 = answer_from_memory(m_ok, Q) == Q.gold and cell(True, True) == "MSC"
    check(4, "question-conditioned finding recovers gold from M alone", ok4)

    # 5. Same source pages, two executables.
    dumped = frozenset(p.addr for p in PAGES)
    compiled = frozenset(f.source for f in m_ok)
    ok5 = dumped == frozenset(["p3", "p7", "p9"]) and compiled == frozenset(["p7"])
    trap_in_dump = "p9" in dumped
    trap_in_compile = "p9" in compiled
    ok5 = ok5 and trap_in_dump and not trap_in_compile
    check(5, "dumping pages includes trap; answerable M is only the binding page", ok5)

    # 6. AWM reward ranks MSC above MMC above AE above UE.
    order = [REWARD["MSC"], REWARD["MMC"], REWARD["AE"], REWARD["UE"]]
    ok6 = order == sorted(order, reverse=True) and REWARD["MMC"] > REWARD["AE"]
    # answer-only reward collapses MSC and MMC
    ans_only = {"MSC": 1.0, "MMC": 1.0, "AE": 0.0, "UE": 0.0}
    ok6 = ok6 and ans_only["MSC"] == ans_only["MMC"] and REWARD["MSC"] != REWARD["MMC"]
    check(6, "AWM reward separates MSC from MMC; answer-only cannot", ok6)

    # 7. Fold stales the compile for a new question.
    q2 = Question(ask="What year is cited?", gold="2020", slot="2020")
    # Old M has 4.7% but not as a year answer for q2's slot in a useful way —
    # actually 2020 appears in m_ok text. Make a cleaner stale: M about rate only
    # without year when q2 needs year from a different commit.
    m_stale = (Finding("p7", "self-sufficiency rate is 4.7%"),)
    m_re = (Finding("p7", "the cited year is 2020"),)
    ok7 = (
        answer_from_memory(m_stale, Q) == Q.gold
        and answer_from_memory(m_stale, q2) is None
        and answer_from_memory(m_re, q2) == q2.gold
    )
    check(7, "Fold Q→q2 stales rate-only M; recompile writes the year", ok7)

    print("7/7 passed")


if __name__ == "__main__":
    main()
