# Highland Park AI Motive — Dark Factory

**Team:** Highland Park AI Motive · **Track:** Exposure (factory demonstrated end-to-end on the toy stages in the working room) · **Date:** 21 December 2026

## 1. What we built

A five-seat BAND Desktop "dark factory" that builds software with no human steering during a run:

| Seat | Model (free, OpenRouter) | Job |
|---|---|---|
| Coder (lead) | Nemotron 3.5 Super VL | Implements, freezes batches, owns the stage outcome |
| DevOps | Nemotron 3.5 Lightning | Verifies in isolated Docker, writes tests, commits, owns revisions |
| Tester | Nemotron 3.5 Super VL | Black-box validation against stated criteria only |
| Accountant | Nemotron 3.5 Lightning | Costs genuine forks (incl. bench evidence), Coder side-channel |
| Coordinator | Nemotron 3.5 Super VL | Stage-closure gate + hourly tick chases |

The service under test is Python standard library only — no pip dependencies, builds and runs offline from a clean container via each stage's `RUN.md`.

## 2. Factory design

- **Flattened one-way ring.** Per batch: Coder → DevOps → Tester → Coder. DevOps returns BLOCKED to Coder or forwards its PASS (with revision + test-order content) to Tester; Tester verdicts return to Coder. Coordinator left the per-batch loop on 21 Dec after traces showed relay hops were the top source of wasted turns; it now wakes only for stage closure and the hourly tick.
- **Two-key closure.** A stage closes only when a DevOps PASS and a literal Tester PASS sit at the same git revision. Coder sends a closure packet quoting both verdicts (with message IDs from that lap); Coordinator replies with a one-line `CLOSED` template or a named revisit. Coder's final report to the operator follows CLOSED.
- **Single-trigger mandate cards.** Each mandate (≤400 words, genericity-checked at 0 findings) states only: what wakes the seat, the one reply template it may send, and when it must stay silent. Cross-seat knowledge was deliberately deleted — it caused narration loops.
- **Mentions are escalations.** BAND wakes a seat on every `@Handle`. Seats write `@Handle` only when that seat must act on that message; in prose they name seats without `@`. Passing mentions on 21 Dec repeatedly woke and hung the Coordinator.
- **Silent settlement.** Nothing owed → the seat's first action is the `jam_no_reply` settlement with empty final text. Farewell narration ("ending silently", "nothing owed") is banned by name: in BAND Desktop final text posts as a reply and wakes the other seat — announcing silence caused an infinite paraphrase loop at stage-2 closure.
- **Tool-boundary guard.** A local OpenCode plugin hard-blocks the Coordinator from writing/editing build files or running non-read-only shell, because prompt-only constraints failed in practice on 21 Dec (a rehydrated Coordinator session wrote stage code). Block errors are terminal settle instructions. A second plugin paces model requests and retries HTTP 429/5xx with backoff, after BAND's ACP client abandoned turns on provider rate limits.
- **Tick.** Coordinator owns the activity record: an operator-scheduled routine wakes it hourly (idle-stop raised to 7200s); one bounded check, one chase to the owing seat, then a recorded blocker.

## 3. What it cost

- **Time:** factory built 14–20 Dec; heaviest debugging day 21 Dec (session-restore reseeds, guard loops, closure narration loop, model migrations), ending with toy stages 1–4 completed in the working room the same day.
- **Model spend:** $0 — free OpenRouter tiers throughout. The binding constraint was the **1,000 free requests/day ceiling**, effectively reached by midday on 21 Dec; remaining budget shaped the endgame (no probe turns, one dispatched lap at a time).
- **Measured usage** (OpenCode session store, bench working copy; `harness usage` counts only Claude Code/Codex logs, hence 0 there — see `FACTORY.md`): Ultra free 260,551 in / 10,386 out tokens; Lightning free 160,020 / 4,918; Intellect-4 free 70,985 / 7,032; Super VL free 12,476 / 8 recorded tokens. Token economy was dominated by BAND's fresh-session reseeds (47k–82k-token briefings), not by seat reasoning.

## 4. Bad results it caught

- **Environmental BLOCKED (stage 2):** DevOps refused PASS because the Docker daemon was down — the code was correct; the *environment* was the defect. Verified non-Docker items separately, then re-ran isolated after Docker Desktop was started.
- **Premature closure packet (stage 3):** Coder sent its packet before Tester's verdict arrived, quoting the *previous stage's* PASS. The gate caught the ordering; a corrected packet quoting the delivered verdict (`64cc8e8d`) closed the stage at revision `e23a62b4`.
- **Fork decided on evidence (stage 3):** facing lock vs atomic-DB vs single-threaded server, Coder consulted the Accountant, who verified the existing `threading.Lock` locally and ranked it first with a bench-backed fallback. Six 20-client bursts (seeds 0 and 7, ×3 each) passed with exact-once values before DevOps reproduced them independently ×3 and Tester validated black-box.
- **Guard-amplified loops (21 Dec):** per-tool guard errors became retry fuel for a weak model (~35 blocked attempts in one loop) and blocked Coordinator's own shell-based send. Fixed by terminal settle errors and settlement-first mandates; verified silent completion in traces afterwards.

## 5. Stage reached

Toy stages 1–4 completed in the working BAND room, each verified by DevOps (isolated Docker, exit 0) and Tester (black-box, zero open findings), closing at revision `e57fe7d2` (stage 4: `by`-amount increments — validation inside the lock, fractions/strings/zero/negatives rejected with 400 and no state change, concurrent amounts 1–20 summing to exactly 210 with unique values). The bench advanced one cumulative `stage-1/` folder per stage; its per-stage commits (`e23a62b4` stage 2, `e57fe7d2` stage 4; stage 3 required zero code changes) are in the room's git history inside `room.json`. This repository packages that final cumulative service as `stage-1/` and `stage-4/`.

## 6. Reuse and limits

Clone and read `FACTORY.md` to stand the factory up: five mandate files (generic — another team can run them as-is), the mandate checker, the sync/verify/prune tool, and the two local plugins. Records: each seat keeps an append-only personal log (`lookback/<seat>.md`); completed work is referenced by git revision hash + room message ID in verdicts and closure packets, so any claim can be re-checked against the log and the tree. Known limits, stated plainly: BAND session-restore failures reseed full shared history into fresh sessions (mention-gating collapses at that point; mitigated by the quoted-history rule and long idle timeouts); free models still over-narrate, which the settlement rules constrain but do not eliminate; and the daily free-request ceiling caps run length more than any transcript design. Platform issues encountered (per-provider throttling bans, restart-uncleared queues causing auto-wake loops, no reasoning-time gate, reseed loops) were reported to Daniel Gal at BAND on LinkedIn, 21–22 Dec, and escalated to BAND engineering.
