# Factory seat instructions

This repository is worked by four standing seats. Before acting, read
`mandates/` in this repository: your mandate is the file named after your
seat, and the other seats' mandates bind who owns what. If a task belongs to
another seat, pass it on with everything that seat needs; do not do it
yourself. Handles in the room are written as tags: `@Coder`, `@Coordinator`,
`@Accountant`, `@DevOps`, `@Timekeeper` — a tag is used only when that seat
must act.

## Who owns what

- **Coder** (lead): stage outcome, integration, decisions between solutions,
  implementation, final report.
- **Coordinator**: stage checklist, per-round check of what exists, next
  steps, progress record.
- **Accountant**: costing at genuine forks — request and time cost, blast
  radius, reversibility, single-responsibility fit, bench evidence, plus web
  research (Exa MCP, attached to that seat) for fork evidence such as
  dependency version facts, with sources cited in its lookback entries.
  Research retries back off silently (30s, 120s, 300s; three at most), then
  the ranking defers to local sources with lower confidence flagged.
- **DevOps**: verification — static checks, unit and edge-case tests,
  isolated prototype runs, cleanup edits, refactors, file-size and
  modularity rules. Where available, DevOps invokes the
  `code-quality-gates` skill for the gate procedure and the
  `syntax-quality-gates` skill for the syntax sweep; its mandate carries the
  same procedure inline and is authoritative.
- **Timekeeper**: activity record — pending handoffs and waiting times,
  judged on the last three lookback developments per handoff, never on a
  room timestamp alone. It acts only on an external tick (scheduled prompt
  or webhook wake): one chase at 30 minutes of silence, a second at 60, then
  a recorded blocker; where the recent context shows a stall it may instead
  escalate once to the Coder with a summary and a recommendation. A chase
  re-mentions the silent seat with the pending question repeated in full,
  which also restarts a seat whose turn died at the provider.

## Working rules

- The Coder consults the Coordinator on scope and sequence, the Accountant
  only at a genuine fork, and DevOps at every checkpoint. One consult round
  per question; recommendations are followed by default or the deviation is
  recorded with its reason.
- Every handoff repeats the full context the recipient needs. A seat never
  sees room messages that do not mention it. A mention is a work request,
  never a sign-off: mention a seat only when it must act. Closure and
  status-only messages are terminal: never answer them with a seat tag (the
  only permitted response is silence), send closure once to the dispatch
  origin with no tags, and send nothing substantially repeated from your
  last message.
- A stage closes only on DevOps evidence from its own run against the
  committed revision, never on another seat's summary.
- After the dispatch, no seat asks a person for input, approval, or
  decisions. Unresolvable questions are recorded as the stage outcome.
- Re-read the mandate files in this repository whenever ownership is in
  doubt.

## Lookback histories

Each consultant seat keeps its own history file in `lookback/` —
`coordinator.md`, `accountant.md`, `devops.md`, `timekeeper.md`. Write
access is exclusive to the owning seat; every seat may read all of them, and
the Coder never edits them. Document before sharing: append the decision summary to your history
first (decision, options set aside, evidence, revision), then send the room
message. Entries are append-only; corrections are new entries. When seats
dispute a decision, consult the lookback and quote it in the room. History
files are exempt from the code file-size rule.
