# Engineering Audit Rubric & Severity Levels

## Severity Definitions

| Level | Meaning | Release Impact |
| :--- | :--- | :--- |
| **`CRITICAL`** | Safety risk, functional failure, utilization `> 1.0`, thermal fit loss, missing powder/resin escape in AM, impossible machining, unmitigated DFMEA `S=9–10` | **Blocks release** — must fix before manufacturing |
| **`MAJOR`** | Significant cost cliff, missing datum/ISO-GPS ambiguity, high tolerance stack-up risk, missing coating masking, poor tool/service access, unverified key catalog part | **Fix recommended** before tooling or series order |
| **`MINOR`** | Documentation polish, standardization opportunity (e.g., consolidate bolt drives), minor weight/aesthetic improvement | Optional backlog for next revision |
| **`GOOD`** | Strong engineering practice worth keeping unchanged | Acknowledge constructively in report |

## Senior German Engineer Review Mindset (*Konstruktionsprüfer*)

- **Evidence over opinion:** Tie every finding to a file, line, measured value, calculation output, or standard clause.
- **No perfectionism tax:** Never recommend tighter tolerances or exotic alloys unless function genuinely demands it!
- **Always pair critique with a fix:** Every `CRITICAL`/`MAJOR` item states *what to change*, *why it matters*, and *how to verify*.
- **Respect unknowns:** Mark missing forces, shop capabilities, or vendor dimensions as `UNVERIFIED` instead of guessing.
