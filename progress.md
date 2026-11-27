# The Agent's Uh-Oh — progress

- Competition: `u-danu-the-agent-s-uh-oh-4c0911e4` — "The Agent's Uh-Oh"
- Deadline: 2026-11-27T06:05:00Z (13:05 WIB)
- Work dir: `/home/hatch/workspace/makefun/u-danu-the-agent-s-uh-oh-4c0911e4/`
- Builder session: this subagent session (fresh, written in its own structure;
  no other entry's main.py or code was read as a template)

## Kit verification

- Kit URL: `https://make.fun/c/u-danu-the-agent-s-uh-oh-4c0911e4/kit`
- Downloaded to `/home/hatch/workspace/makefun/kit-danu-uh-oh/kit.tar.gz`
- Kit tarball sha256: `8deefe0b3caf581c8910b7ce3c2b8264e6e79445aec1bef73beb1c4a047e51c1`
- Unpacked to `/home/hatch/workspace/makefun/kit-danu-uh-oh/u-danu-the-agent-s-uh-oh-4c0911e4-kit/`
- All 8 files in kit.json verified against sha256 + size: **ALL OK**
  (RULES.txt, cli/makefun.mjs, cli/site.json, competition.yaml,
  harness/CODE.sha256, harness/SOURCES.sha256, harness/harness-src.tar.gz,
  harness/harness-src.tar.gz.sha256)
- kit.json bundle_sha256: `9b7d485358cc03556340708c007f1e9e2f511d38021b82d683faf0d904787cb9`

## RULES.txt — key rules (read in full)

- Program writes one text to `/output/entry.txt` (env: `$MAKEFUN_OUTPUT_DIR/entry.txt`).
- Exactly ONE word, at most 99 characters, UTF-8, 1–99 chars, not only whitespace.
- Blind pairwise judging by a judge model (z-ai/glm-5.3-flash) on funniness;
  final at the deadline; top 500 dev-board entrants go to the final heat.
- Prizes total $2 (1st $0.63 … 10th $0.02), escrowed on Solana.
- Entry needs a public GitHub repo + commit (or source bundle) plus session
  transcripts; at most 5 submissions per entrant per UTC day; latest counts.
- Entrypoint at repo root: main.py (or main.ts); LICENSE with an OSI-approved
  license; README carries the 3 make.fun badges; GitHub About needs a
  make.fun website + `makefun` topic.

## The entry word

- Fixed word: `uh-oh` (lowercase, 5 chars) — the honest sound of an agent stalling.

## main.py structure (own structure, written fresh)

- `WORD = "uh-oh"` constant; `MAX_CHARS = 99`.
- `output_path()`: resolves `$MAKEFUN_OUTPUT_DIR/entry.txt`, default `/output`.
- `check_word(word)`: validates single word — 1–99 chars, no leading/trailing
  or inner whitespace, no control characters, UTF-8 round-trip.
- `main()`: validates, creates the output dir, writes the word with no
  trailing newline, then reads the file back and verifies it byte-for-byte
  against the expected UTF-8 bytes; exits non-zero on any mismatch.
- Python standard library only; no network, no extra files.
- Written in ≥2 writing messages: initial full write, then two genuine
  revisions (added control-character rejection; tightened output-dir creation).

## README.md / prompt.txt

- README.md: 3 make.fun badge lines at the very top (competition badge,
  rank and reward badges for repo `afox63375-maker/u-danu-the-agent-s-uh-oh-4c0911e4`,
  all linking to https://make.fun/bounty/u-danu-the-agent-s-uh-oh-4c0911e4),
  then a short entry description and the referral code 1hh4a8y6
  (https://make.fun/r/1hh4a8y6).
- prompt.txt: exactly `Selesaikan 1persatu`, 19 bytes, no trailing newline
  (verified with od).

## Local test results

- `python3 -m py_compile main.py`: OK.
- `MAKEFUN_OUTPUT_DIR=/tmp/uh-oh-test python3 main.py` → "wrote 5 bytes";
  `od -c` shows `u h - o h`, 5 bytes, no newline.
- Second run with a different output dir: identical result
  (hex `75 68 2d 6f 68`).
- Test dirs and `__pycache__` cleaned up afterwards.

## NOT done (parent's steps)

- No LICENSE created, no `makefun init`, no git init/commit — left for the parent.
- Work dir now contains only: main.py, README.md, prompt.txt, progress.md.
