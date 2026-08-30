# FixFlow

### Don't trust the fix. Prove the fix.

FixFlow is an agentic engineering workflow that turns a GitHub issue into a tested, reviewed, explainable repair.

## The problem

AI coding tools can produce plausible patches, but a plausible patch is not proof. Developers still need to reproduce the failure, understand the root cause, add regression coverage, run the test suite, review the diff, and hand off the change.

## The FixFlow loop

**Issue → Investigate → Reproduce → Repair → Test → Review → Handoff**

Every stage produces evidence rather than just prose:

- **Investigation:** relevant files and root-cause findings
- **Reproduction:** a failing test or observable failure
- **Repair:** a focused code diff
- **Verification:** regression and full-suite results
- **Review:** risk, scope, and unrelated-change checks
- **Handoff:** concise repair summary suitable for a pull request

## Demo

The `demo-repo` branch contains an intentionally broken checkout calculation and a failing regression test for issue #142. It is designed to demonstrate the complete repair loop.

## Why agentic?

FixFlow is not a code generator with a chat window. It is a closed-loop engineering agent: it observes the repository, acts on the code, verifies the result, and can recover when a patch fails verification.

## Mel

Mel materially supported the project workflow through planning, implementation, debugging, testing, and review. The build log and demo document how Mel was used throughout development.

## Stack

- HTML/CSS/JavaScript demo interface
- Git/GitHub repository workflow
- Python demonstration repository
- Agentic investigation → action → verification workflow

## Hackathon

Built for Agentic Day Summit — AgenticEngineering track.
