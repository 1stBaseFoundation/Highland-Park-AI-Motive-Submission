# Highland Park AI-motive — Exposure

Starfield Labs × BAND Dark Factory entry (Exposure track), built by a
six-seat BAND Desktop factory (Coder, Coordinator, Accountant, DevOps,
Tester, Timekeeper) running on OpenCode with free OpenRouter Nemotron models.

## How to read this repository

- `FACTORY.md` — factory design, seats, costs, failure handling (to be
  completed at submission).
- `mandates/` — one generic mandate file per seat.
- `stage-1/` … `stage-4/` — one complete service folder per completed
  stage, each with its own `Dockerfile` and `RUN.md`. The Tester seat
  validated each stage with host-installed Playwright (headless Chromium)
  and Python stdlib HTTP — factory-host tooling like Docker, not shipped in
  any stage folder or image (see the `FACTORY.md` reuse statement).
- `room.json` — full-session download of the BAND room that built this.
- `usage.json` — reported agent/spend accounting (see `FACTORY.md`).

Status: inhabited by the band starting with stage 1. Nothing in `stage-N/`
is hand-written.
