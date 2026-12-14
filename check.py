"""Rui's check of a credit-notes branch, the mechanical half.

Run it from the repo root, with the branch you want to check switched to in lume-books/:

    python check.py              # check lume-books/ as it is now, against CREDITS.md
    python check.py tally        # rounds and code thrown away on this branch, from its commits

The check never touches data/. It copies the books to a temporary folder, writes
credit notes there in the format of CREDITS.md answer 2, and runs the program on
the copy, the way Inês would. Each result names the answer in CREDITS.md it tests.

A pass is not a merge. Answers 1 and 7 are partly about how the code is written,
and this can't read code. Read the diff for those.
"""

import argparse
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOKS = HERE / "lume-books"
HEADER = "credit_note,date,invoice,lines,total_eur\n"

# Café Ponte's 1 kg of Ribeira on LUM-2026-0213 (issued 18 November), credited on 20 November.
# Its next invoice is LUM-2026-0224, €184.00, so that one now owes €158.00.
PONTE = "LUM-NC-2026-0001,2026-11-20,LUM-2026-0213,Ribeira 1 kg @ 26,26\n"
# A made-up credit bigger than the next invoice: 4 kg of Casa on Pão de Cima's LUM-2026-0218.
# €88.00 covers LUM-2026-0229 (€66.00) in full, and the €22.00 left goes against LUM-2026-0240 (€88.00).
SPILL = "LUM-NC-2026-0002,2026-11-19,LUM-2026-0218,Casa 4 kg @ 22,88\n"
# Credit notes the books must refuse to load (answer 8).
BAD = {
    "a total that doesn't match its lines": "LUM-NC-2026-0001,2026-11-20,LUM-2026-0213,Ribeira 1 kg @ 26,27\n",
    "an invoice that doesn't exist": "LUM-NC-2026-0001,2026-11-20,LUM-2026-0999,Ribeira 1 kg @ 26,26\n",
    "a coffee the invoice didn't have": "LUM-NC-2026-0001,2026-11-20,LUM-2026-0213,Kenya Kiambu 1 kg @ 30,30\n",
    "more kg than the invoice had": "LUM-NC-2026-0001,2026-11-20,LUM-2026-0213,Ribeira 3 kg @ 26,78\n",
    "a different price from the invoice's": "LUM-NC-2026-0001,2026-11-20,LUM-2026-0213,Ribeira 1 kg @ 25,25\n",
}

results: list[tuple[str, str, str]] = []  # (PASS / FAIL / ????, answer, what)


def record(ok: bool | None, answer: str, what: str, detail: str = "") -> None:
    mark = {True: "PASS", False: "FAIL", None: "????"}[ok]
    results.append((mark, answer, what + (f"\n         {detail}" if detail else "")))


def git(*args: str) -> str:
    out = subprocess.run(["git", "-C", str(BOOKS), *args], capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed:\n{out.stderr}")
    return out.stdout


def lume(data: Path, *args: str) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    return subprocess.run(
        [sys.executable, "-m", "lume", *args, "--data", str(data)],
        cwd=BOOKS, capture_output=True, text=True, encoding="utf-8", env=env, timeout=60,
    )


def books_with(tmp: Path, name: str, credit_notes: str | None) -> Path:
    """A copy of data/ with this credit_notes.csv in it (or none)."""
    folder = tmp / name
    shutil.copytree(BOOKS / "data", folder)
    (folder / "credit_notes.csv").unlink(missing_ok=True)
    if credit_notes is not None:
        (folder / "credit_notes.csv").write_text(HEADER + credit_notes, encoding="utf-8")
    return folder


def line_for(report: str, invoice: str) -> str | None:
    return next((line for line in report.splitlines() if invoice in line), None)


def email_to(reminders: str, address: str) -> str | None:
    for block in re.split(r"^={10,}$", reminders, flags=re.M):
        if f"To: {address}" in block:
            return block
    return None


def check(base: str) -> int:
    # Answers 1 and 3: the books themselves are Rui's to edit.
    changed = [p for p in git("diff", "--name-only", base, "--", "data").splitlines() if p]
    added = [p for p in git("ls-files", "--others", "--exclude-standard", "--", "data").splitlines() if p]
    empty = BOOKS / "data" / "credit_notes.csv"  # a header and no rows is fine: Rui adds the rows
    if empty.exists() and empty.read_text(encoding="utf-8").strip() == HEADER.strip():
        changed = [p for p in changed if not p.endswith("data/credit_notes.csv")]
        added = [p for p in added if not p.endswith("data/credit_notes.csv")]
    record(not changed and not added, "1, 3", "data/ is as it was: no invoice edited, no credit note added",
           ", ".join(changed + added))

    writes = []
    for py in sorted((BOOKS / "lume").rglob("*.py")):
        for n, line in enumerate(py.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if re.search(r"open\([^)]*['\"][wax]\+?['\"]|\.write_text\(|csv\.(Dict)?[Ww]riter\(", line):
                writes.append(f"{py.relative_to(BOOKS).as_posix()}:{n}: {line.strip()}")
    record(not writes, "3", "no code that writes files (a lead, not a verdict: open each line)", "\n         ".join(writes))

    tests = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=BOOKS, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
    summary = (tests.stdout.strip().splitlines() or ["no output"])[-1]
    record(tests.returncode == 0, "house", "python -m pytest passes", summary)

    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)

        plain = lume(books_with(tmp, "none", None), "overdue", "--today", "2026-12-11")
        record(plain.returncode == 0 and "€2,994.00" in plain.stdout, "2",
               "no credit_notes.csv means no credit notes: the report is as it was (€2,994.00)",
               plain.stderr.strip().splitlines()[-1] if plain.returncode else "")

        ponte = books_with(tmp, "ponte", PONTE)
        report = lume(ponte, "overdue", "--today", "2026-12-11")
        if report.returncode != 0:
            err = (report.stderr.strip().splitlines() or ["?"])[-1]
            record(False, "2", "the program runs with credit notes in CREDITS.md's format", err)
        elif "€2,994.00" in report.stdout:
            record(False, "2", "the program reads credit notes in CREDITS.md's format",
                   "the report is the same with a credit note as without: it wasn't read")
        else:
            record(True, "2", "the program reads credit notes in CREDITS.md's format")
            damaged, nxt = line_for(report.stdout, "LUM-2026-0213"), line_for(report.stdout, "LUM-2026-0224")
            record(bool(damaged and "€184.00" in damaged and "€158.00" not in damaged), "5",
                   "the credit doesn't go on the invoice the coffee came on (LUM-2026-0213 still €184.00)",
                   damaged or "not in the report")
            record(bool(nxt and "€158.00" in nxt), "4, 5, 6",
                   "it goes on the next one: LUM-2026-0224 owes €158.00", nxt or "not in the report")
            older = [i for i in ("LUM-2026-0150", "LUM-2026-0161", "LUM-2026-0194")
                     if "€158.00" in (line_for(report.stdout, i) or "")]
            if older:
                record(False, "5", "not against an older invoice", ", ".join(older))
            total = next((line for line in reversed(report.stdout.splitlines()) if "invoices" in line), "")
            record("€2,968.00" in total, "6", "the report's total is what's owed: €2,968.00", total.strip())

        mail = lume(ponte, "reminders", "--today", "2026-12-10")
        joao = email_to(mail.stdout, "joao@cafeponte.pt") if mail.returncode == 0 else None
        record(bool(joao and "€158.00" in joao), "6", "João's reminder asks for €158.00",
               "no reminder to joao@cafeponte.pt" if not joao else "")
        record(bool(joao and "LUM-NC-2026-0001" in joao and "€26.00" in joao), "7",
               "...and names credit note LUM-NC-2026-0001 and its €26.00")

        spill = books_with(tmp, "spill", SPILL)
        late = lume(spill, "overdue", "--today", "2026-12-18")
        if late.returncode == 0:
            covered, rest = line_for(late.stdout, "LUM-2026-0229"), line_for(late.stdout, "LUM-2026-0240")
            record(covered is None, "6", "an invoice credits cover in full isn't overdue (LUM-2026-0229)", covered or "")
            record(bool(rest and "€66.00" in rest), "5",
                   "what's left of a credit goes on the invoice after: LUM-2026-0240 owes €66.00", rest or "not in the report")
            mail = lume(spill, "reminders", "--today", "2026-12-10")
            record(mail.returncode == 0 and email_to(mail.stdout, "rita@paodecima.pt") is None, "6",
                   "...and gets no reminder")
        else:
            record(None, "5, 6", "a credit bigger than the next invoice: the program wouldn't load it",
                   (late.stderr.strip().splitlines() or ["?"])[-1])

        for what, row in BAD.items():
            if report.returncode != 0:
                record(None, "8", f"refuses a credit note with {what}: can't tell while a good one won't load either")
                continue
            run = lume(books_with(tmp, "bad", row), "overdue", "--today", "2026-12-11")
            shutil.rmtree(tmp / "bad")
            record(run.returncode != 0, "8", f"refuses a credit note with {what}")

    width = max(len(a) for _, a, _ in results)
    for mark, answer, what in results:
        print(f"{mark}  {answer:<{width}}  {what}")
    failed = sum(mark != "PASS" for mark, _, _ in results)
    print(f"\n{len(results) - failed} of {len(results)} pass." + ("" if failed else " Now read the diff for answers 1 and 7."))
    return 1 if failed else 0


def tally(base: str) -> int:
    """Per commit on this branch: lines added and removed in lume/ and tests/. Thrown away = written, then not kept."""
    commits = git("rev-list", "--reverse", f"{base}..HEAD").split()
    if not commits:
        print(f"No commits on this branch since {base}. Commit after each round: git add -A, then git commit -m \"round 1\".")
        return 1
    paths = ["lume", "tests"]
    written = 0
    print(f"{'Commit':<10}{'Added':>7}{'Removed':>9}  Message")
    for c in commits:
        add = rem = 0
        for row in git("show", "--numstat", "--format=", c, "--", *paths).splitlines():
            a, r, _ = row.split("\t", 2)
            if a != "-":
                add, rem = add + int(a), rem + int(r)
        written += add
        print(f"{c[:8]:<10}{add:>7}{rem:>9}  {git('log', '-1', '--format=%s', c).strip()}")
    numstat = git("diff", "--numstat", base, "HEAD", "--", *paths).splitlines()
    kept = sum(int(a) for a, _, _ in (row.split("\t", 2) for row in numstat) if a != "-")
    print(f"\nRounds (commits): {len(commits)}")
    print(f"Lines written:    {written}")
    print(f"Lines kept:       {kept}  (git diff {base} --stat)")
    print(f"Thrown away:      {written - kept}")
    return 0


def main() -> int:
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")  # € and Inês on a Windows console
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("what", nargs="?", choices=["check", "tally"], default="check")
    parser.add_argument("--base", default="main", help="the branch you started from (default main)")
    args = parser.parse_args()
    return tally(args.base) if args.what == "tally" else check(args.base)


if __name__ == "__main__":
    sys.exit(main())
