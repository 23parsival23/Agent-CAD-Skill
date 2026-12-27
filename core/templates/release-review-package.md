# Release Review Package (2–5 Minute Engineer Sign-Off)

- **Object:** `<plain engineering object name>`
- **Verdict:** `PASS | PASS_WITH_ASSUMPTIONS | FAIL`
- **Profiles:** `autonomy_profile` / `depth_profile`
- **Revision Candidate:** `work/ -> release/` *(requires human sign-off)*

## 1. Open Assumptions & `UNVERIFIED` Items *(Read First!)*
- None / list explicitly with risk impact.

## 2. Brief vs. Measured Summary
| Requirement | Target | Measured | Delta | Status |
| :--- | :---: | :---: | :---: | :---: |
| Bounding box (`mm`) | | | | |
| Mass / Volume | | | | |
| Critical fit / bore | | | | |

## 3. Process Chain, DFM & Cost Traffic Light
- **Chain:** `<Stage 1 -> Stage 2 -> ...>`
- **DFM:** `GREEN | AMBER | RED` — `<short notes>`
- **Qualitative Cost / Make-or-Buy:** `<notes, no invented prices>`

## 4. Verification Evidence
- B-Rep / Mesh check: `<path to JSON>`
- `±10%` rebuild test: `<PASS / SKIPPED (reason)>`
- Tolerance stack-up / GPS audit: `<path>`
- Renders & section cuts: `<iso, front, top, right, section PNGs>`
- Export manifest (SHA-256): `<path>`

## 5. Design ADRs (Key Decisions)
- Decision / Why / Alternatives rejected.

## Sign-Off
- [ ] Approved for release (`work/` → `release/`) — Reviewer / Date: `________`
