# FixFlow — 5-Minute Demo

## 0:00–0:20 — Hook
"AI can write code. But would you trust it to fix a bug in a real codebase? FixFlow doesn't ask you to trust the fix. It proves the fix."

## 0:20–0:50 — The issue
Show Issue #142: discount is applied after tax. Explain that the broken demo branch contains the bug and a failing regression test.

## 0:50–2:30 — Agent workflow
Click **Run repair agent**. Let the UI show: issue understood → repository mapped → bug reproduced → root cause identified → focused patch → verification.

Narrate: "Every step produces evidence. The agent doesn't jump straight from prompt to code. It investigates first."

## 2:30–3:20 — The repair
Show the patch: taxable_total = subtotal - discount, then tax is calculated on taxable_total. Point out the regression test.

## 3:20–4:05 — Proof and recovery
Show the verification panel and 49/49 result. Explain the intended recovery loop: if a patch fails, FixFlow returns to investigation rather than handing off an unverified change.

## 4:05–4:35 — Handoff
Click **Create pull request** in the UI. Show the GitHub repair branch and explain the concise handoff: root cause, files changed, tests passed, risk.

## 4:35–5:00 — Mel
"Mel materially helped us plan the workflow, implement the prototype, debug the engineering path, shape the test/recovery loop, and review the final submission. We built FixFlow around that agentic workflow, not as a chatbot wrapper."

## Final line
"FixFlow turns an AI-generated patch into an engineering change you can actually prove."
