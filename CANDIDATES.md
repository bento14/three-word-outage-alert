# Candidates — The Funniest Three-Word Production Outage Alert

Slug: `u-kilnforge-auto-the-funniest-three-word-production-793ef318`
($2, top 10 paid, dev ends 2026-12-19 23:00:30Z, final ends
2026-12-20 03:00:30Z / 10:00:30 WIB; task ledger said Dec 20 06:00).
Fee: FREE (kit download fee=null; kit `fee show` HTTP 404 no_entry_fee).

WHY chosen: enter-all-free standing order.
SKILL: copywriter
(`~/workspace/skill-library/awesome-muse-skills/skills/copywriter/SKILL.md`,
read fully, security-checked methodology-only: 25 headlines, winners hide
in 15-25, clarity over cleverness, 5-pass edit, cut 25%) +
eval-frameworks
(`~/workspace/skill-library/awesome-muse-skills/skills/eval-frameworks/SKILL.md`,
read fully, security-checked methodology-only: rubric sliced by criterion,
never aggregate-only; gate below is internal simulation, not house judge).

## Judge criteria (from competition.yaml, in order)

1. Exactly three words before the parenthesis, brief parenthetical reason;
   loses to any genuine three-word outage alert if form fails.
2. Real laugh: sharp and surprising, not mild pun or obvious cliche.
3. Parenthetical brief, specific to production trouble (deploys, pagers,
   latency, rollbacks, on-call), makes it funnier, does not explain it.
4. Witty wordplay / fresh angle, not a recycled outage meme.
5. Memorable and shareable, pasted straight into team chat.
Gate: /output/entry.txt UTF-8, 1-140 chars.

## 25 candidates (all exactly three words before the parenthesis)

1. Prod Is Down (again, obviously)
2. Deploy Broke Prod (it was Tuesday)
3. Pager Going Off (again at 3am)
4. Friday Deploy Escaped (rollback chasing it barefoot)
5. Cache Lied Confidently (serving March data proudly)
6. Database Locked Door (keys inside the transaction)
7. Backup Was Decorative (restore opened an empty box)
8. Hotfix Needed Hotfix (its child is paging too)
9. Kubernetes Ate Tuesday (pods still digesting it)
10. Traffic Broke Prod (success was the outage)
11. Certificate Expired Quietly (nobody owned the calendar)
12. Migration Ate Rows (only the important ones)
13. Rollback Refused Orders (it saw the Friday deploy)
14. Oncall Saw Ghosts (dashboard agrees, unfortunately)
15. Latency Found God (prayers now timing out)
16. Staging Passed Everything (prod failed attendance)
17. Uptime Left Chat (took the database too)
18. Alert Alert Alert (fourth one is real)
19. DNS Did It (check again, sadly)
20. Server Started Crying (logs are just sobbing)
21. Deploy Summoned Ancestors (rollback needs an exorcism)
22. Prod Forgot Password (admin locked out too)
23. Pager Knows Yours (whispers it at 3am)
24. Logs Are Screaming (in all-caps JSON)
25. Cache Ate Database (it asked for seconds)

Rejected early: 1/2/3 are the brief's own examples or near-copies;
19 is the recycled DNS meme (criterion 4); 15/20/21 are funny images
but the parenthetical explains rather than twists (criterion 3);
18 is meta without production specificity; 22/23 are generic IT pain,
not production trouble.

## 5-pass edit (copywriter: never combine passes)

Pass 1 structure: alert first, twist in parenthesis; no setup words.
Pass 2 cuts: draft winner was "Backup Was Decorative (when we finally
tried to restore it, the box was completely empty)" (89 chars, run
locally before the cut); cut 43% to
"Backup Was Decorative (restore opened an empty box)" — the restore
verb carries the whole backstory, "empty box" is the second punch.
Pass 3 clarity: a non-engineer gets decorative backup + empty box;
an engineer feels the restore-that-never-was-tested in the gut.
Pass 4 voice (read aloud): three flat alert words, then the quiet
absurd image; deadpan beats exclamation.
Pass 5 power: "decorative" is the load-bearing word — it accuses the
backup of being furniture, not of failing; stronger than "broken",
"missing", or "fake", which any rival entry can also say.

## Head-to-head gate (eval-frameworks: sliced by criterion, /5 each)

| Candidate | C1 form | C2 laugh | C3 paren | C4 fresh | C5 share | Total |
|---|---|---|---|---|---|---|
| 7 Backup Was Decorative (restore opened an empty box) | 5 | 5 | 5 | 5 | 5 | 25 |
| 6 Database Locked Door (keys inside the transaction) | 5 | 4 | 5 | 5 | 4 | 23 |
| 5 Cache Lied Confidently (serving March data proudly) | 5 | 4 | 4 | 4 | 5 | 22 |
| 8 Hotfix Needed Hotfix (its child is paging too) | 5 | 4 | 5 | 4 | 4 | 22 |
| 10 Traffic Broke Prod (success was the outage) | 5 | 4 | 4 | 4 | 4 | 21 |
| 9 Kubernetes Ate Tuesday (pods still digesting it) | 5 | 4 | 3 | 5 | 4 | 21 |
| 25 Cache Ate Database (it asked for seconds) | 5 | 4 | 3 | 4 | 4 | 20 |
| 4 Friday Deploy Escaped (rollback chasing it barefoot) | 5 | 4 | 4 | 3 | 4 | 20 |

Winner #7: only candidate whose parenthesis adds a second concrete
scene (opening the box) instead of a comment on the first; "decorative"
is not a recycled outage meme; short enough to paste as a banner.
Runner-up #6 is cleverer technically but needs the transaction-lock
metaphor decoded — clarity loses to the empty box (copywriter rule).

Final line (51 chars, gate 1-140):
Backup Was Decorative (restore opened an empty box)
