# Sessions

**Read this first.** It has the current state, what to do next, and everything a new session needs. At the end of every session: update "Current state" and "Next steps", add a session entry below, add to `progress.md` (change log) and `decisions.md` (new decisions only), commit, and push only when the user says so.

---
## START HERE (for a new session)

**What this project is:** a Zoho CRM widget plus the Deluge functions behind it for the MicroLoan Foundation (MLF). The "Lifetime Giving" widget on a Contact shows: lifetime total, YTD, Gift Aid, last gift, largest gift, first gift, and giving by year. The numbers are stored on Contact fields and written by Deluge functions. Widget code is in `widgets/lifetime_giving/`; Deluge in `deluge/`; Zoho how-to in `docs/zoho-setup-guide.md`; why-we-did-it in `decisions.md`.

**How the previous session ran (2026-11-25, Session 6):** model **Claude Opus 5.5** (`claude-opus-5-5`), Claude Code in a Windows terminal (earlier: Sonnet 5.5 on 2026-10-26, Opus 5.5 on 2026-11-09). The user is non-technical-friendly: explain plainly, give numbered steps, keep answers short, show a table when comparing.

**Tools the previous session used (re-check they are connected):**
- **Zoho CRM MCP** (`mcp__claude_ai_Zoho_CRM__*`) connected to the **MicroLoan org**, EU data centre. Good for `getFields`, `getRecord`, `executeCOQLQuery` (COQL has no `group by` on lookups), `createFields`. It **cannot** see functions, buttons, workflows or schedules.
- **Claude in Chrome** (`mcp__claude-in-chrome__*`, load via ToolSearch) to read and edit Zoho Setup pages in the user's logged-in browser. Org URL base: `https://crm.zoho.eu/crm/org20111555823/`. Useful paths: `settings/functions?viewId=901783000000653181`, `settings/modules/Contacts/buttons`, `settings/workflow-rules`, `settings/schedules`, `settings/functions/credits`.
- GitHub repo `vijayk2023/mlf-crm-widgets` (branch `main`), `gh` CLI available.

**Rules agreed with the user (do not break):**
1. **Never delete anything in Zoho**; the user does deletions. Read-only audits are fine.
2. Do not push to GitHub unless asked. (2026-11-25: push of the Q6 note with donor names was blocked by the classifier as sensitive data; user to push or ask for an anonymised copy.) The first push attempt was blocked by the permission classifier; the user ran `! git push origin main` themselves, later pushes worked when explicitly asked. If a push is denied, give the user the command, do not work around it.
3. Deluge files in `deluge/` are the source of truth. Edit the file, commit, then paste into Zoho. Commit labels: `type(scope): summary` (`feat fix chore docs`; `deluge widget crm docs`).
4. Before ending a session update this file, `progress.md`, `decisions.md`.
5. Do not try to get around a tool's blocked output (the JS tool blocks output that looks like code/cookie text); read via screenshots instead.

**Zoho syntax rules learned (D16):** function signature must be on line 1 (comments go inside the body); argument types are only `string,int,date,float,bool,map`; lists are passed as comma-separated strings. Setting editor code reliably: `document.querySelector('.CodeMirror').CodeMirror.setValue(...)` via the JS tool, then click in the editor and press `End space BackSpace` to trigger validation; error count shows bottom right. The Button config's argument-value picker would not open for Claude; the user maps `id` to Contacts - Contact Id by hand.

**Known-good test records (MLF org):**
| Contact | ID | Expected after recalculation |
|---|---|---|
| Jillian Atkins | 901783000002331815 | (2026-11-10) Lifetime £2,820; YTD £550; largest £500 on 2026-06-25; first gift 2007-12-19; last £5 on 2026-10-02; 2012 £0 year absent from chart. (2026-10-26 values were £2,300 / YTD £30 / largest 2025-12-18, before newer gifts.) |
| James Wilson | 901783000003579001 | (2026-11-10) One gift £11.99 on 2026-10-08: lifetime, YTD, largest, first, last all £11.99 / 2026-10-08. For a never-donor test use Titus Gwemende 901783000003919050 (£0). |
| Gillian Eatwell | 901783000002352993 | One £50 gift 2026-02-23: all of YTD, largest, first, last match it |

---
## Current state (2026-11-30, Session 9) - READ THIS FIRST
- **P18 DONE.** Widget uploaded (user) and added to Accounts as related list "Lifetime Giving" (Claude, Chrome); verified on Visa Europe (direct £22,281.06, soft £1,140.66, combined £23,421.72). Contacts widget shows soft credits (user check).
- Health checks 30/11 all at baseline; 17 soft-credit Accounts filled (£107,170.00); no blanks.
- 26/11 checks done 30/11: no schedule failures since 24/11; new Contact gifts refresh correctly. No Account/soft-credit gift since 25/11 yet: watch for it (WORKSPACE-PROGRESS health check 9).
- P19 done 30/11: Benevity matched gifts count once per side (company direct, employee soft; employee's own gift direct). No change.
- P12 done 30/11: obsolete schedules/functions deleted by the user (incl. mlf_refresh_pages, mlf_aggregate_contact_giving_test, mlf_backfill_soft_credit_amount); 5 nightly schedules + 11 mlf_* functions remain.
- P14 done 30/11: duplicate report `data/duplicates_review.xlsx` (local) from the user's export; 189 groups (A 54 no-gift + donor, B 106 split giving, C 29). New P20: user reviews and decides merges.
- P21 done 30/11: Accounts "Calculate Giving History" button (function `mlf_calculate_account_giving_history`), tested on Visa Europe. The `#` argument picker worked for Claude this time.
- Next: P20 (user review), P11, P9, P6; watch for the first Account/soft-credit gift (health check 9)., P12 (user), P14 (export), P11, P9, P6.

## Current state (2026-11-25, Session 8)
- **P18 deployed in Zoho except the widget (D25).** Live: `mlf_aggregate_contact_giving` and `mlf_aggregate_account_giving` write `Soft_Credit_Total` (blank Soft_Credit_Amount = whole gift); `mlf_donation_trigger_aggregation` also refreshes the payer Account and the soft-credit Contact/Account; `mlf_nightly_giving_refresh` picks up soft-credit Contacts in `changed`, counts soft credits in the budget, new mode `softcredit`; `mlf_nightly_account_giving_refresh` includes soft-credit Accounts. Every paste checked by fingerprint (live = repo before, editor = repo after), 0 errors.
- Filled: 243 Contacts with Soft_Credit_Total, sum GBP 325,567.28 = their soft-credited gifts (only Anonymous blank, by design). Accounts: Visa Europe done; the other soft-credit Accounts fill at 02:30 on 26/11.
- **Widget NOT deployed yet** (step 6): zip rebuilt in repo (`widgets/lifetime_giving/dist/lifetime_giving.zip`), entity-aware (Contacts/Accounts), soft credit panel + "Direct + soft credits".
- Test records: test Contact 901783000002343763 (direct GBP 15,470.75, soft GBP 16,486.79 / 10 gifts); Visa Europe (direct GBP 22,281.06, soft GBP 1,140.66 / 19); test Contact 901783000002331815 soft GBP 0.

## Current state (2026-11-25, Session 7)
- **P17 done (D24):** Donation `Soft_Credit_Amount` created and filled at 100% on all 5,194 soft-credited Donations (GBP 433,120.42, 0 errors, trigger []). Contacts/Accounts `Soft_Credit_Total` created, still empty: P18 fills them (needs user OK to change the giving functions; a blank Soft_Credit_Amount should count as the whole gift).
- Check on 26/11: nightly runs OK (5,194 Donations modified today, so the changed run sees many donors; budget defers); 223 new Accounts (A5) blank Lifetime Giving should be filled by 02:30.
- One-off function `mlf_backfill_soft_credit_amount` stays in Zoho (fills blanks only); user may delete.

## Current state (2026-11-25, Session 6)
- First night of the Account schedule and the budgeted Contact runs was clean: Failures tab has nothing from 25/11; 700 Accounts and 1,265 Contacts stamped; test records unchanged. P13/P15 follow-ups closed.
- P16 decided (D23): a soft credit to a missing Contact/Account creates it automatically (match by email / exact name first).
- P17 waiting on Nel: `docs/Q6-soft-credit-questions-for-Nel.md` (worked examples from live data). Existing fields `Soft_Credit_Contact` (5,049 Donations) and `Soft_Credit_Account` (145); none has both. Recommendation: one per gift, backfill 100%, separate Soft Credit Total.
- Licence paid_expiry 2026-11-28: if not renewed, schedules stop.
- Claude in Chrome needs `/chrome` in the session before its tools appear.

## Next steps (in order) - updated 2026-11-25 (Session 8)
1. **FIRST: P18 step 6, widget.** (a) User uploads `widgets/lifetime_giving/dist/lifetime_giving.zip`: Setup > Developer Hub > Widgets > Lifetime Giving > Edit > upload > Index `/app/widget.html` > Save (the browser tool cannot attach project files). (b) Add the widget to the Accounts page (related list, like "ZohoMLF Lifetime Giving" on Contacts) - Claude in Chrome or the user. (c) Check on test Contact 901783000002343763 (soft credit panel GBP 16,486.79) and Visa Europe (GBP 1,140.66).
2. 26/11 check: Failures tab (01:00/03:00 changed runs see ~1,566 donors, budgeted), Accounts blank Lifetime Giving 0 (223 A5 Accounts), all 17 soft-credit Accounts have Soft_Credit_Total, first real Donation after the trigger change refreshed its payer/soft-credit records.
3. P19 (Benevity read-only test), then P12 (user deletes), P14 (export), P11, P9, P6.

## Next steps (in order) - updated 2026-11-25 (Session 7)
1. Done 25/11: both repos pushed; Q6 note anonymised.
2. 26/11: check nightly runs + 223 blank Accounts filled. Tell import templates (T21): field names Soft Credit Contact / Account / Amount.
3. P18 (direct vs soft-credit totals, widget on Accounts), P19.
4. P12 user deletes old schedules; P14 needs Contacts export.

## Current state (2026-11-24)
- **Accounts now have a giving history (P15, D21).** Same 10 fields as Contacts, written by `mlf_aggregate_account_giving` (separate copy of the Contact calculation, by Account). Nightly `mlf_nightly_account_giving_refresh("nightly")` via schedule `mlf_nightly_account_0230` (Daily 02:30): all 447 Accounts with gifts + 253 blank/oldest. All 3,436 Accounts filled on 24/11 (2,989 at £0). Test Account: Visa Europe 901783000002330577 (baseline in WORKSPACE-PROGRESS section 3).
- Two copies of the calculation now exist (Contact and Account): change both together until P18 merges them.
- **Nightly Contact refresh has a statement budget (D22, P13 done):** 6 runs had stopped on the 200,000-statement limit; now each run keeps Contacts within ~150,000 estimated statements (30 per gift + 150 per Contact) and defers the rest. Extra schedule `mlf_nightly_changed_0300`. Check the Failures tab stays empty.

## Current state (2026-11-12)
- **Nightly giving refresh is live (D20).** `mlf_nightly_giving_refresh` + wrappers on 3 Daily schedules: 01:00 changed (donors with new/edited donations + blank Lifetime Giving), 01:30 and 02:00 rolling (800 Contacts each, oldest `Giving_Last_Updated` first; Anonymous excluded). Every Contact is re-checked about every 2 weeks.
- Blank Lifetime Giving = 0 since 10/11. Stamped per day: 1,721 (11/11), 1,617 (12/11).
- Watch: statement limit on rolling runs (Schedules > Failures) - P13.
- Repo commits d2e5a91, d504009 + docs are local; push is the user's (P7).
- ~9.8k Contacts have no Donation at all: blank Last Donation Date is correct for them.

## Current state (2026-11-10)
- **Overnight £0 backfill ran (10/11 01:00-06:00) and was audited read-only:** blank Lifetime Giving 8,894 -> **93**; £0 Contacts 1,013 -> 9,814; total Contacts 21,485. The 93 left are the highest IDs, because 11 runs x 800 = 8,800 is just short of 8,894 (capacity, not errors). Schedule Logs/Failures not read yet.
- Nothing written to Zoho on 2026-11-10. The 11 schedules and `mlf_fill_blank_giving_run` still exist (user deletes after P8 reaches 0).
- On resume, show the pending table and the SUGGESTED NEXT block from `WORKSPACE-PROGRESS.md` section 1 (see the resume rule in `CLAUDE.md`).

## Current state (2026-11-09)
- **Lifetime Giving £0 backfill (D19) is scheduled, not yet run.** 11 one-off schedules `mlf_fill_blank_giving_01..11` run on **10/11/2026 01:00-06:00** (every 30 min) the Schedule function `mlf_fill_blank_giving_run` -> standalone `mlf_fill_blank_giving("0")` (~800 Contacts per run) -> `mlf_aggregate_contact_giving(id, true)`. Before: 8,894 blank of 21,491 Contacts.
- Bulk batches 1-5 (pages 10-108) show "Completed 27/10/2026" on the Schedules page: P1 ran (the user created the schedules). Spot checks still owed.
- `mlf_refresh_pages` in the repo now passes `stampEmpty` true; **the Zoho copy is still the old (false) version**.
- Test contact for D19: Titus Gwemende 901783000003919050 (was all blank; now £0, stamped 2026-11-09).

## Current state (end of 2026-10-26)
- **Repo:** all of this session's work is committed locally on `main`; the final push was denied by the permission check and is run by the user (`! git push origin main`). Run `git status -sb` first: if it says `ahead`, push is still pending. Untracked: `widgets/income_stream/` (diagnostic and export zips, not part of this repo yet).
- **Zoho fields (Contacts, "Life Time Value" section):** the 6 original giving fields plus `Giving_YTD_Total`, `Largest_Donation_Amount`, `Largest_Donation_Date`, `First_Donation_Date`.
- **Zoho functions (9):** `mlf_aggregate_contact_giving` (standalone, all logic), `mlf_calculate_giving_history` (button wrapper), `mlf_donation_trigger_aggregation` (automation wrapper), `mlf_refresh_pages` (standalone bulk loop), `mlf_refresh_batch_1..5` (schedule wrappers, **not scheduled yet**). Repo copies in `deluge/`.
- **Zoho button:** one, "Calculate Giving History" (Contacts, In Record, details page) -> `mlf_calculate_giving_history`. Tested by the user.
- **Zoho workflow:** "Auto-Update Giving Summary" (Donation, create or edit, all donations) -> `mlf_donation_trigger_aggregation`. Active; keeps contacts current as donations change.
- **Schedules:** none exist. The user will create five one-off schedules for the batch functions (see `docs/zoho-setup-guide.md` section 6).
- **Widget:** the new version (zip `widgets/lifetime_giving/dist/lifetime_giving.zip`) is uploaded and verified on a populated contact.
- **Bulk recalculation:** Contacts pages **1-9 done** (1,800 contacts; 1,521 updated, 279 skipped as never-donors) by running `mlf_refresh_pages` from the function editor. Pages 10-108 are covered by the batch functions: batch 1 = pages 10-20, batch 2 = 21-40, batch 3 = 41-60, batch 4 = 61-80, batch 5 = 81-108. Never-donors are skipped by design (D14).

## Next steps (in order) - updated 2026-11-24
1. Read-only: first night of `mlf_nightly_account_0230` (Failures tab; 700 Accounts stamped). If it timed out, lower `maxAccounts` to 500 (user OK).
2. P13 Contact nightly Failures (18/11 and 13/11 low).
3. P16/P17 decisions, then P18 (direct vs soft-credit totals; widget on Accounts).

## Next steps (in order) - 2026-11-12
1. Read-only: Setup > Schedules > Failures for `mlf_nightly_*`; function Logs of `mlf_nightly_giving_refresh`; COQL stamped-yesterday count (expect ~1,600+). If a rolling run failed on the statement limit: propose cap 400 + rolling schedules 02:30/03:00 (user OK).
2. User deletes obsolete schedules/functions (P12).
3. Duplicate report once the user gives a Contacts export (P14).
4. User pushes this repo (P7).

## Next steps (in order) - 2026-11-10 (step 1 done; step 3 dropped)
1. **With user OK:** run `mlf_fill_blank_giving` with `0` once from the function editor (fills the remaining 93 blanks; one run takes up to 800). Then in Chrome: Schedules page (11 x Completed) and Logs/Failures of `mlf_fill_blank_giving_run`; COQL blank count (target 0); spot-check 3 of the 93 (K J Payling 901783000003563060, Toby Wines 901783000003544002, Cynthia Siwila 901783000002352285).
2. With user OK: Contacts workflow rule, On Create, `Lifetime Giving Total is empty` -> Field Update `Lifetime Giving Total = 0` (test on one test Contact; user deletes it).
3. With user OK: redeploy `mlf_refresh_pages` (stampEmpty true).
4. User: check the Zoho Campaigns segment count after the next CRM sync.
5. User deletes the 11 `mlf_fill_blank_giving_*` schedules and `mlf_fill_blank_giving_run` once done (keep `mlf_fill_blank_giving` for catch-up runs), plus the old `mlf_refresh_batch_*` schedules/functions if not wanted.

## Next steps (in order) - 2026-10-26 (steps 1 done per the Schedules page; step 2 still open)
1. **User:** create the 5 one-off schedules (guide section 6), staggered 30+ minutes apart, and let them run (about 8-10 min for batch 1, about 15-17 min for batches 2-4, about 25 min for batch 5, at roughly 0.22 s per contact).
2. **User or next session:** check each function's Logs/Failures and the Schedules page; spot-check 3-4 contacts across the page ranges (compare against the expected values method used for Jillian Atkins, via `getRecord` or COQL).
3. After a clean run, switch the schedules off or delete them and the five batch functions if not wanted (user deletes).
4. Later options: handle contacts with more than 200 donations (paging in `mlf_aggregate_contact_giving`); an annual January bulk run because YTD goes stale until a contact is recalculated; remove `cert.pem` and `key.pem` from git tracking; decide what to do with `widgets/income_stream/`.

## Known issues / not done
- `searchRecords(...,1,200)` reads only the first 200 donations per contact; a donor with more would get understated totals.
- YTD becomes stale each 1 January until a contact is recalculated (a donation edit or the button refreshes it).
- Never-donors show "No giving data yet, click Calculate" until someone clicks the button (then "No donation received to date").
- No list-view mass-action button exists (removed in the cleanup, D17).
- `cert.pem` and `key.pem` (local dev HTTPS) are committed under `widgets/lifetime_giving/`.
- External callers of the Zoho functions (Zapier, Make, REST) cannot be seen from Zoho's screens; none are known.

## Session log
### 2026-11-30 - Session 9: widget on Accounts, P19, P12, P14 (Opus 5.5)
Widget uploaded by the user and added to Accounts (related list "Lifetime Giving"), verified on Visa Europe. 26/11 checks clean. P19 Benevity counting verified (no change). P12: user deleted 16 schedules + 9 functions, checked live. P14: `scripts/duplicate_report.py` + report on the user's export (189 groups). Model Claude Opus 5.5; tools Zoho MCP, Claude in Chrome. No record writes; one approved layout change (Accounts related list).

### 2026-11-25 - P18 soft credit totals deployed (Opus 5.5)
Code (repo): soft credits in both aggregate functions, trigger, both nightly functions, `softcredit` mode, widget for Contacts + Accounts (e8668f8, 74057b2, fix 398dffe). Zoho (Chrome, user OK per step): 5 functions saved after fingerprint checks; tests on 2 Contacts, Visa Europe and one Donation via the trigger; dry runs; `softcredit` fill 110 + 107 + 24 = 241 updated, 0 errors. Bug found by COQL check: Contacts refreshed earlier today by the old code were skipped as "done today" (24, GBP 16,003.82); fixed and filled. Localhost fetch into the Zoho page is blocked (CSP): paste via setValue + fingerprint instead. Widget upload left for next session (step 6).
### 2026-11-25 - P17 soft credit amount, D24 (Opus 5.5)
Later: Q6 note anonymised (Employee A/B, Fundraiser C; commit 11f0408) and pushed. Older commits (f313394, 5ff3f00) still hold the names in git history: user chose NOT to rewrite history (2026-11-25). Keep donor names out of committed docs from now on (use labels or record ids).
User decided Q6 A/A/A (D24). Created Donation `Soft_Credit_Amount` and Contacts/Accounts `Soft_Credit_Total` (MCP). New one-off `mlf_backfill_soft_credit_amount` in Zoho (Chrome); COQL bracket bug fixed after a 0-row dry run; dry run 5,194 / GBP 433,120.42; 1 test record then real run 5,193 updated, 0 errors, trigger []; verified by COQL. Health drift: 223 new A5 Accounts blank until the 02:30 run.
### 2026-11-25 - First-night check, P16 decided, Q6 note (Opus 5.5)
Read-only: org guard, health checks (no drift), Accounts 700 / Contacts 1,265 stamped, Failures tab clean (Chrome after /chrome). D23 (P16 automatic creation). Q6 note for Nel with live soft-credit examples. No Zoho writes. Push blocked (donor names in the note).
### 2026-11-24 - Account giving history P15/D21 (Opus 5.5)
Created 10 Account giving fields (MCP), 3 functions (Chrome), dry run, Visa Europe test, 5 blank runs (3,435 Accounts, 0 errors), Daily 02:30 schedule. Totals reconcile to the penny with Account Donations. Next: first-night check, P13, P16/P17.

### 2026-10-26 - Giving widget enhancements (Sonnet 5.5)
Done: added YTD / largest / first-gift to the widget and the calculation; created 4 Contact fields; moved Deluge into git; fixed £0/negative handling (D9) and the "no donation received" state (D10, D11); refactored to one shared function with thin wrappers (D12-D17); audited every caller of the old functions; deployed and tested the new functions in Zoho; replaced the donation-trigger workflow function; recalculated Contacts pages 1-9; created the five batch functions; wrote `docs/zoho-setup-guide.md` and `docs/audit-2026-10-26.md`.
Handed back to the user: create the schedules, run them, verify, clean up.
Next session: follow "Next steps" above.

### 2026-11-09 - Lifetime Giving £0 for never-donors (Opus 5.5)
Need: Zoho Campaigns segments on Lifetime Giving miss Contacts whose value is blank. Found 8,894 blanks (no donations in samples). Wrote `mlf_fill_blank_giving` + schedule wrapper, flipped `mlf_refresh_pages` to stamp never-donors (D19); tested on Titus Gwemende via the button; created both functions and 11 overnight one-off schedules in Zoho via Chrome at the user's request. Next: verify the run on 10/11, then the on-create workflow rule and the `mlf_refresh_pages` redeploy (user OK each).

### 2026-11-10 - Audit of the overnight £0 backfill (Opus 5.5, read-only)
Org guard OK. Blanks 8,894 -> 93, £0 1,013 -> 9,814. The 93 left are the highest IDs: 11 runs x 800 cap = 8,800, just short. Test-contact baselines updated (Jillian and James have new gifts). No Zoho writes; schedule logs not read. Next: with user OK, one editor run of `mlf_fill_blank_giving("0")`, then the user deletes the schedules, then P9 / P10.

### 2026-11-10 - Nightly giving refresh D20 (Opus 5.5; docs closed 2026-11-12)
User saw ~9.8k Contacts with empty Last Donation Date: they have no Donation linked (blank is correct). Built `mlf_nightly_giving_refresh` (changed/rolling, -dry) + 2 schedule wrappers, synced the repo's shared function with the live hardened one, created all in Zoho, one real changed run (99 updated, 0 errors, blanks 93 -> 0), 3 Daily schedules from 11/11. Found the 27/10 batches 2-5 had failed on the statement limit. First two nights stamped 1,721 and 1,617 Contacts. Next: P13 check Failures, P12 user deletes, P14 duplicates, P7 push.
