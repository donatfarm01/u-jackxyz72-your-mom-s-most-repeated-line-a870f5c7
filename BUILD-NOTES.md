# BUILD-NOTES — Your Mom's Most Repeated Line

Bounty: `u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7` (program/v1, pot $2,
3 paid places). Entry fee $0, deadline 2026-12-11 08:35 WITA, result
~2027-01-02 12:35 WITA. Blind round 1 cutoff 2026-12-10 16:43:24 WITA.
No practice floor in requirements (practice_floor: null); no local grade —
the server grades (RULES.txt, "Grade locally").

## Chosen entry (48 characters, 1 line)

> Kalau nasinya tidak habis, nanti nasinya nangis.

"Finish your rice, or the rice will cry." The sentence an Indonesian mom has
said ten thousand times at the dinner table.

Why this line, against the judge's criteria in order:
1. It IS the repeated sentence — a warning repeated at every meal, not a
   description of moms in general.
2. Authenticity: the exact words in the language she actually says them.
   The judge's brief explicitly allows any language a mom really speaks, and
   "Moms everywhere count".
3. Specificity: tied to one exact recurring moment — the dinner table, the
   unfinished rice — with one exact detail (the rice crying). The brief says
   this exact kind of detail "will always beat a generic line about moms
   being caring".
4. Only-this-mom could say it: no generic mom line has crying rice in it.
5. Humour from the truth of growing up hearing it: a mother threatening a
   child with weeping rice is absurd, and every Indonesian kid has heard it.

## Rejected alternatives

- "Turn off the lights — do you think I own the electric company?" — the
  most generic mom line there is; loses to any specific entry on criterion 4.
- "Put on a jacket, it's 30 degrees but you'll still catch cold." — funny
  contradiction, but the frame ("put on a jacket") is generic.
- "I'm not a taxi service — and I'm definitely not a restaurant either." —
  two clichés stacked; no exact detail, no exact moment.
- "Call me when you arrive, and don't make me call you first." — a real
  recurring moment (phone calls), but flat; no humour, no detail.
- "Jangan pulang lewat magrib." ("Don't come home after dusk prayer.") —
  also a real Indonesian-mom line, but less funny and less distinctive than
  the crying rice.

## Verification (2026-12-10 ~09:35 WITA)

- `main.py` written in-session in TWO real edits (ENTRY + writer, then chmod
  of the written file + `__main__` guard). The program never chmods
  `/output` itself — only the file it writes (0644).
- Fresh run 1 & 2: exit 0, sha256 identical
  `483bf45e227bb57a623b10c433453d7279576e210d74407b04e7129e465b4eaa`,
  mode `0644`, 48 bytes / 48 characters, no trailing newline — inside the
  1–200 gate.
- Run as user `nobody` (from a byte-identical copy in /tmp, since
  /home/hatch is not traversable by nobody): exit 0, same sha256, mode 0644.
- Kit check (`node cli/makefun.mjs check --repo ../repo --commit 5629a85…`):
  **4 passed, 1 failed, 14 skipped, 5 checked at submission**. The only
  failure is `transcripts_present` — expected, parent-side (bundle).
- Commit: `5629a85c32e30f4051049f834765de706c97d8b0` (code commit). This
  BUILD-NOTES.md is committed on top of it.

## Not done (parent's job)

No push, no GitHub repo created, no submit, no accounts/keypairs, no
spending/signing. Parent needs: create the public GitHub repo (after
2026-12-10T00:47:37Z), push, bundle transcripts (this session +
parent), check, submit before the deadline.
