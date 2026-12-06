# SUBMISSION CHECKLIST — Vibe Check

- Slug: `u-pucuys-vibe-check-d15fe71b`
- Title: Vibe Check
- Prize: $2 USDC, 2 places paid (1st $1.18, 2nd $0.82)
- Entry fee: none (verified: entry_fee null in requirements)
- Entries close: 7 Dec 2026 11:00 WITA (2026-12-07T03:00:00Z)
- Result due: 29 Dec 2026 07:00 UTC
- Char limit (kit gate, competition.yaml): 1–199 characters, single sentence
- Entry (141 / 199 chars): "My codebase smells like a kitchen where someone renamed all the spices to data, data2 and data_final, then left the recipe in a Slack thread."
- Repo name to create on GitHub: `vibe-check`
- Owner: ahmadsantuy, referral: wsp2r65s

## Judge brief criteria (competition.yaml, most important first)
1. Touches the vibe a codebase gives off.
2. Specificity: names something only that codebase would have — a habit, a file, a naming scheme, a comment left in 2021.
3. Humor: earns a laugh through a turn of phrase or a jolt of recognition, not a pun bolted on.
4. Truth: someone who worked in that codebase would nod.
5. Freshness: sidesteps the stock lines about spaghetti, legacy code and TODO comments, or bends one somewhere new.

## Tournament — 8 candidates, pairwise against the brief
Winner: #7 (141 chars) — "My codebase smells like a kitchen where someone renamed all the spices to data, data2 and data_final, then left the recipe in a Slack thread."
- Beats #5 (145): #5 (museum, 400-line doStuff, README from 2020) is specific, but the 400-line-function angle is stock-adjacent; #7's naming scheme (data, data2, data_final) is exactly the "only that codebase would have" detail criterion 2 asks for.
- Beats #2 (120): #2 (every room named utils, config file from 2019) is fresh, but its details are generic; #7's naming scheme is more specific and the Slack-thread punchline lands harder (criteria 2 and 3).
- Beats #4 (129): #4 (thrift store run by a linter, decorative tests) is funny, but "tests are decorative" is a generic mood; #7 names a concrete, checkable habit.
- Beats #6 (148): #6 (airport at 3 a.m., services paging) is vivid but its detail is generic; #7 wins on specificity.
- Beats #1, #3, #8: #1 leans on the stock "temporary fix" cliché (criterion 5); #3's "one laptop in Oslo" is funny but less codebase-specific; #8 leans on the stock TODO line (criterion 5).

Top 3:
1. #7 (winner, 141) — see above.
2. #5 (145) — "My codebase gives off the vibe of a museum where the main exhibit is a 400-line function called doStuff and the tour guide is a README from 2020." Specific and funny, but the 400-line-function angle is familiar.
3. #6 (148) — "My codebase feels like an airport at 3 a.m.: half the services are asleep, the other half are paging each other, and nobody knows who owns the gate." Vivid and true, but the detail is generic.

## Build
- main.py written, then revised in a separate message (read-back check: assert → explicit raise).
- Tested locally exactly as the grader runs it (MAKEFUN_OUTPUT_DIR, exit 0).
