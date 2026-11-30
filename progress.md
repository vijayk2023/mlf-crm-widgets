# Progress / Change log

Newest first. One entry per meaningful change; commit labels follow `type(scope): summary`
(types `feat` `fix` `chore` `docs`; scopes `deluge` `widget` `crm` `docs`).
Per-session status and next steps live in [sessions.md](sessions.md); the reasoning behind changes is in [decisions.md](decisions.md).

## 2026-11-30 (Session 9) - P18 step 6, widget
- `crm` user uploaded `widgets/lifetime_giving/dist/lifetime_giving.zip` (Developer Hub > Widgets > Lifetime Giving); user confirmed soft credits show on Contacts.
- `crm` (Chrome, user OK): Accounts related list "Lifetime Giving" added (Visa Europe record > Add Related List > Widgets > Lifetime Giving > Install > Save). Verified on Visa Europe: £22,281.06 direct, YTD £553.69, largest £4,000, first 11 Sep 2017, soft credits £1,140.66, direct + soft £23,421.72. P18 closed.
- `crm` health checks (read-only): Contacts soft 243 / £325,567.28; Accounts soft 17 / £107,170.00 (all filled); blank Lifetime Giving 0 (Contacts and Accounts); Contacts £0 9,700; stamped 1,220 (29/11), 1,509 (30/11); Accounts 700 (30/11); test records unchanged.
- `crm` 26/11 checks (read-only, 30/11): Schedules > Failures newest entry is still 24/11 01:02 (none since); 13 Donations created since 25/11, all Contact-only (no Account, no soft credit), and the 3 newest donors show their new gift (Last Donation Date/Amount, Giving_Last_Updated 29-30/11). The payer-Account/soft-credit trigger path still awaits the first real Account or soft-credited gift (health check 9).
- `crm` P19 (read-only, 30/11): Benevity counting verified (see WORKSPACE-PROGRESS P19): 397 gifts profiled; no payer Contact+Account overlap, no self soft credit; matched-gift pair (employee £20 + Apple £20 match) and Visa Europe / test Contact stored totals = COQL sums. No change needed.
- `crm` P12 (user deleted, Claude checked live 30/11): 16 one-off schedules and 9 functions removed (batch 1-5, fill_blank_giving_run, refresh_pages, aggregate_contact_giving_test, backfill_soft_credit_amount). Remaining: 5 Daily nightly schedules (on) and 11 `mlf_*` functions. Repo `.dg` files kept for history.
- `feat` P14: `scripts/duplicate_report.py` (839e78b; tested on a synthetic file); run on the user's export (21,254 Contacts): 189 shared-email groups (A 54 / B 106 / C 29); output `data/duplicates_review.xlsx` (git-ignored). New P20: user review and merge decisions.
- `feat(deluge)` P21 (14137bb): `mlf_calculate_account_giving_history` (Button) -> `mlf_aggregate_account_giving(id,true)`. `crm` (Chrome, user OK): function created (paste = repo file, 0 errors; Run on Visa Europe: Success, same totals); Accounts button "Calculate Giving History" (In Record > Details, Standard layout, all 6 profiles, id = Accounts - Account Id); clicked on Visa Europe: Updated, same totals. Accounts module has no workflow rules.

## 2026-11-25 (Session 8) - P18 soft credit totals
- `feat(deluge)` e8668f8, 74057b2 (user approved changing the 5 live functions, incl. paying-Account refresh in the trigger): Soft_Credit_Total in both aggregate functions; trigger refreshes payer Account + soft-credit Contact/Account; nightly runs pick up soft-credit recipients and budget for them; `softcredit` mode; widget entity-aware with soft credit panel.
- `crm` step 1 deployed: `mlf_aggregate_contact_giving` (live code fingerprint = repo before paste; pasted code fingerprint = repo file; 0 errors; saved). Test runs: test Contact 901783000002331815 unchanged + Soft_Credit_Total 0; soft-credited test Contact 901783000002343763 direct £15,470.75 unchanged, Soft_Credit_Total £16,486.79 (10) = COQL expectation. Verified by COQL.
- `crm` step 2 deployed: `mlf_aggregate_account_giving` (live fingerprint = repo before; pasted = repo file; 0 errors; saved). Test run Visa Europe 901783000002330577: direct £22,281.06 / YTD £553.69 / largest £4,000 2018-12-21 / first 2017-09-11 unchanged; Soft_Credit_Total £1,140.66 (19) = COQL expectation. Verified by COQL.
- `crm` step 3 deployed (dry runs only, nothing written): `mlf_nightly_account_giving_refresh` (4 in-editor edits; result fingerprint = repo file; 0 errors). `nightly-dry`: 700 (with gifts/soft credits 475 = 471 payer + 17 soft-credit Accounts - 13 overlap; blank 199; oldest 26). `mlf_nightly_giving_refresh` (full paste; fingerprint = repo file; 0 errors). `softcredit-dry`: 243 found (Anonymous excluded), 25 already today, 218 selected, 110 within budget (145,620), 108 deferred -> real fill needs 2 runs. `changed-dry`: 1,566 changed donors (today's 5,194 Soft_Credit_Amount edits), 253 done today, 800 selected, 388 within budget (149,880), 412 deferred (03:00 run and rolling catch up).
- `crm` step 4 (user OK): `softcredit` real runs: 110 updated (41 s) + 107 updated (37 s), 0 errors. COQL check found 24 soft-credit Contacts still blank (GBP 16,003.82): refreshed at 01:00 by the pre-P18 code, so the "already done today" skip passed over them. `fix(deluge)` 398dffe: softcredit skip now needs Giving_Last_Updated = today AND Soft_Credit_Total not null (COQL tested via MCP; in-editor edit; fingerprint = repo; 0 errors; saved). Dry run 24 = the gap list; real run 24 updated, 0 errors, 14 s. Verified: 243 Contacts with Soft_Credit_Total > 0, sum GBP 325,567.28 = SUM(Soft_Credit_Amount) of their Donations (5,037); only Anonymous (excluded, >2,000 gifts) has none; blank Lifetime Giving still 0; spot checks OK.
- `crm` step 5 deployed: `mlf_donation_trigger_aggregation` (automation, behind live workflow "Auto-Update Giving Summary"; workflow rule not changed). Live code before = repo old copy (fingerprint 435473124, so the README "draft" warning is resolved); pasted = repo file; 0 errors; saved. Test: Run on Donation 901783000002406055 (Visa Europe pays, soft credit to test Contact 901783000002343763; a direct Run, not an edit, so no other workflow fired): "Payer account: Updated" Visa Europe £22,281.06 / soft £1,140.66 (19) and "Soft credit contact: Updated" £15,470.75 / soft £16,486.79 (10), both unchanged. Next real Donation still to be checked.

## 2026-11-25 (Session 6)
- `crm` check (read-only): first night OK: 700 Accounts and 1,265 Contacts stamped 25/11; Failures tab has no entries from 25/11; blanks 0; test records unchanged.
- `docs` D23: P16 - missing soft-credit Contact/Account created automatically.
- `docs` P17: `docs/Q6-soft-credit-questions-for-Nel.md` with worked examples (live COQL: 5,049 Soft_Credit_Contact, 145 Soft_Credit_Account, none both).

## 2026-11-24 (Session 5)
- `crm` P13 (read-only): Schedules > Failures: 6 nightly statement-limit stops (rolling 13/11 x2, 18/11, 19/11 x2; changed 24/11); no data gap.
- `fix(deluge)` 4ff2023: statement budget in `mlf_nightly_giving_refresh` (D22). Live code matched the repo before the paste; saved in Zoho (0 errors). Dry runs: rolling 601 of 800 (budget 149,760), changed 47 of 63. Real rolling run: 601 updated, 0 errors, 150 s.
- `crm` (Claude, Chrome, user OK): schedule `mlf_nightly_changed_0300` -> `mlf_nightly_changed_run`, Daily 03:00 from 25/11/2026.
- `crm` (Claude, MCP `createFields`, user OK): 10 Account giving fields (same API names/types as Contacts) on the Standard Account layout.
- `feat(deluge)` dea4a31: `mlf_aggregate_account_giving`, `mlf_nightly_account_giving_refresh`, `mlf_nightly_account_run` (D21).
- `crm` (Claude, Chrome, user OK): created the 3 functions in Zoho (Standalone, Standalone, Schedule; 0 errors). Dry run `nightly-dry`: 700 to refresh (447 with gifts, 253 blank), nothing written. Test: `mlf_aggregate_account_giving("901783000002330577", true)` on Visa Europe -> Updated, all fields match the offline calculation. Not scheduled yet.
- `crm` (Claude, Chrome, user OK): 5 runs of `mlf_nightly_account_giving_refresh("blank")`: 700/700/700/700/635 updated, 0 errors. Result: 0 blank Accounts, 447 with totals, 2,989 at £0; Account Lifetime sum £13,972,263.96 = sum of Account Donations. Spot checks Gift Aid (885 gifts) and BP Foundation match COQL.
- `crm` (Claude, Chrome, user OK): schedule `mlf_nightly_account_0230` -> `mlf_nightly_account_run`, Daily 02:30 Europe/London from 25/11/2026, never ends.

## 2026-11-12
- `crm` check (read-only): nightly schedules ran: 1,721 Contacts stamped 11/11, 1,617 on 12/11; blank Lifetime Giving 0. Failures tab not yet read (P13).

## 2026-11-10 (Session 4)
- `fix(deluge)`/`feat(deluge)` d2e5a91, d504009: `mlf_aggregate_contact_giving.dg` synced with the live hardened version (deployed 27/10 from crm-donations-giving); new `mlf_nightly_giving_refresh` (changed/rolling, -dry), wrappers `mlf_nightly_changed_run`, `mlf_nightly_rolling_run`; `.gitignore` adds data/, *.csv, *.xlsx. D20.
- `crm` (Claude, Chrome, user-approved): created the 3 functions in Zoho; dry runs OK; real changed run 99 updated / 0 errors (39 s); blanks 93 -> 0 (P8 done). Created Daily schedules `mlf_nightly_changed_0100`, `mlf_nightly_rolling_0130`, `mlf_nightly_rolling_0200` (from 11/11/2026).
- `crm` discovery: Schedules > Failures shows `mlf_refresh_batch_2..5` (27/10) stopped on the 200,000-statement limit, although the list says "Completed".

## 2026-11-10
- `crm` audit (read-only, Zoho CRM MCP): overnight backfill result: blank `Lifetime_Giving_Total` 8,894 -> 93; = 0 1,013 -> 9,814 (+8,801); Contacts 21,485. Remaining 93 = highest IDs (11 runs x 800 = 8,800 cap). Schedule logs not yet read. No writes.
- `docs`: test-record baselines updated (Jillian Atkins £2,820 / YTD £550 / largest £500 2026-06-25; James Wilson £11.99 on 2026-10-08); SUGGESTED NEXT block in `WORKSPACE-PROGRESS.md`; resume rule in `CLAUDE.md`.

## 2026-11-09
- `feat(deluge)` ec5a92f, ee33898: `mlf_fill_blank_giving` (standalone backfill) and `mlf_fill_blank_giving_run` (schedule wrapper); `mlf_refresh_pages` now stamps never-donors (`stampEmpty` true). D19.
- `crm` (Claude, Chrome): read-only counts: 21,491 Contacts, 8,894 blank `Lifetime_Giving_Total` (all also blank `Giving_Last_Updated`), 1,013 at 0; 73 sampled blanks had no Donation records.
- `crm` test: button "Calculate Giving History" on Titus Gwemende 901783000003919050 (all giving fields blank before) -> Lifetime/YTD/Last amount £0, Giving_Last_Updated 2026-11-09. Left as is (desired result).
- `crm` (Claude, Chrome): created functions `mlf_fill_blank_giving` (Standalone) and `mlf_fill_blank_giving_run` (Schedule, code verified), and 11 one-off schedules `mlf_fill_blank_giving_01..11` on 10/11/2026 at 01:00, 01:30 ... 06:00 (Europe/London), all enabled. **Not yet run.**
- `crm` discovery: Schedules page shows `mlf_refresh_batch_1..5` all "Completed" 27/10/2026 (switched off), so the P1 bulk recalculation ran; spot checks (P2) still to do.
- **Not deployed yet:** `mlf_refresh_pages` change (stampEmpty true) is in the repo only.

## 2026-10-26
- `crm` (Claude): created Schedule-category functions `mlf_refresh_batch_1..5` in Zoho (syntax-checked, saved; **not run, not scheduled**). Batch 1 now starts at page 10 (pages 1-9 already done). Repo files synced. User will create the one-off schedules (guide section 6). D18 recorded.
- `docs`: sessions.md rewritten with a "START HERE" handoff for the next session (model, tools, rules, test records, Zoho syntax quirks); CLAUDE.md and project memory point to it.
- `crm` BULK RUN IN PROGRESS (Claude, via Functions > MLF Refresh Pages > Execute, 200 contacts per page, `stampEmpty` false so never-donors are skipped): **Contacts pages 1-9 done** (1,800 contacts: 1,521 updated, 279 skipped). p1: 69 upd/131 skip, 32s; p2-4: 525/75, 124s; p5-9: 927/73, 216s. About 0.22 s per donor contact. **Remaining: pages 10-108** (~19,800 contacts, ~75 min). Safe to rerun any page (idempotent). Function credits page showed no drawdown (25,460 of 25,500 unused).
- `docs`: setup guide now has a map of which function is used where in Zoho (button, workflow rule, schedules, widget, layout); D17 records the cleanup decision.
- `crm` (done by the user): created the single button "Calculate Giving History" (In Record, details page) calling `mlf_calculate_giving_history`; tested. `docs`: setup guide updated to the real UI labels.
- `crm` (done by the user): deleted the three old Contacts buttons, the six schedules and the old batch/nightly/button functions. Re-audit: 5 functions left; old `mlf_lifetime_giving_aggregation` unassociated; no buttons, no schedules; workflow rule intact.
- `crm` (done by Claude via browser, tested with Execute): created `mlf_aggregate_contact_giving` (standalone), `mlf_calculate_giving_history` (button) and `mlf_refresh_pages` (standalone, syntax-validated only, **not executed**); replaced the code of `mlf_donation_trigger_aggregation` with the wrapper (the live workflow rule now uses the shared calculation; old code is in the function's Revisions). Tests: Jillian Atkins (lifetime £2,300, YTD £30, largest £500 on 2025-12-18, first 2007-12-19) and James Wilson (no donations, stamped). Buttons NOT yet repointed (argument picker would not open in automation). Repo files corrected for Zoho syntax (D16).
- `docs`: read-only audit of all callers of the giving functions (docs/audit-2026-10-26.md). Found the live workflow rule "Auto-Update Giving Summary" -> `mlf_donation_trigger_aggregation` (old logic). Added draft wrapper `deluge/mlf_donation_trigger_aggregation.dg` (D15).
- `feat(deluge)`: refactor to one shared function (D12-D14): `mlf_aggregate_contact_giving` (renamed from `mlf_lifetime_giving_aggregation_all`), `mlf_calculate_giving_history` (button), `mlf_refresh_pages`, and `mlf_refresh_batch_1..5` as wrappers. Written in repo; **not yet deployed in Zoho**. Old batch/nightly schedules were switched off by the user.
- `crm`: found the Details button called a stale copy `mlf_lifetime_giving_aggregation_all1` (early return, no >£0 filter); replaced with the latest repo code (line 1 renamed). Verified on James Wilson (no donations). `docs`: added the line-1 naming rule to deluge/README.md.
- `test`: D9-D11 version deployed in Zoho; Jillian Atkins retest passed (user-confirmed).
- `feat(deluge)` / `feat(widget)`: first/last/largest ignore £0 and negative records, £0-only years dropped from the breakdown; function always writes (clears stale values, stamps Giving_Last_Updated) when a contact has no donations; widget shows "No donation received to date" only for calculated contacts (D9-D11). Repacked `dist`.
- `test`: verified on Jillian Atkins (178 gifts, 2007-2026): YTD £30, largest £500 on 2025-12-18 (tie with 2022-07-12 resolved to the later), first gift 2007-12-19. User confirmed it worked. Widget display also verified in the browser on Gillian Eatwell.
- `crm`: replaced the function behind the Contacts button **Calculate Giving History** (Record - Details, Standard) with the repo version; previous code not kept. Verified on Gillian Eatwell: YTD, largest and first-gift fields populated correctly (single £50 gift, 2026-02-23).
- `feat(deluge)`: return message now includes YTD, largest and first gift so a run shows at once whether the new code is live.
- `docs`: added progress.md, decisions.md, sessions.md, CLAUDE.md, docs/zoho-setup-guide.md.
- `chore(widget)` 008c545: repacked `widgets/lifetime_giving/dist/lifetime_giving.zip` from `app/` (was the 17 Sep build).
- `feat(widget)` b62c92f: Lifetime Giving widget shows YTD, Gift Aid, Last gift, Largest gift (amount + date) and First gift in a 2x2 grid; `renderWidget` now takes one object. Tiles for largest/first/last hide when their date is empty.
- `feat(deluge)` 3449d62: `mlf_lifetime_giving_aggregation_all` now writes `Giving_YTD_Total`, `Largest_Donation_Amount`, `Largest_Donation_Date`, `First_Donation_Date`; removed the duplicated `updateRecord` call.
- `chore(deluge)` edcd0e0: imported the live function verbatim as a baseline (`deluge/`).
- `crm`: created 4 custom fields on Contacts (currency x2, date x2) in the MicroLoan org, then moved to the Life Time Value section. Not in git (CRM config).
  IDs: YTD 901783000003879001, Largest amount ...009, Largest date ...017, First date ...025.

## Before 2026-10-26
- 11f1df6 fix: add ZohoCRM.min.js auth layer and correct SDK version to 1.0.5
- 03ed696 feat: switch widget to URL params (removes SDK dependency)
- 3f66214 chore: remove node_modules from tracking
- 5d1b737 chore: add root index.html to activate GitHub Pages
- 2bebe5d feat: lifetime-giving widget

## 2026-11-25 (Session 7) - P17 soft credit amount
- D24 recorded (user: one per gift; backfill 100%; separate Soft Credit Total, Lifetime Giving stays direct).
- Created by MCP `createFields`: Donation `Soft_Credit_Amount` (901783000005510001), Contacts `Soft_Credit_Total` (901783000005511001), Accounts `Soft_Credit_Total` (901783000005512001); currency, 2 dp.
- New standalone `mlf_backfill_soft_credit_amount(mode)` (dry/run) created in Zoho; first dry run returned 0 because COQL rejected 3 conditions in one bracket (HTTP 400): fixed to 2 per bracket. Dry run: 5,194 / GBP 433,120.42.
- Test record 901783000002401129 updated by API (trigger []) to GBP 25, verified. Real run: 5,193 updated, 0 errors, 31 s. COQL: 5,194 with amount, 0 blank, sums equal (GBP 433,120.42). Payer Contact Giving_Last_Updated unchanged (no workflow fired).
- Health check drift noted: 223 Accounts created on 25/11 (A5 org Contacts) have blank Lifetime Giving; the 02:30 nightly run should fill them (blank slot 253).
