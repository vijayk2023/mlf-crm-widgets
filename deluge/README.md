# Deluge functions

Source of truth for the Zoho CRM functions behind the giving widget. Edit the file here first, commit, then paste into Zoho
(Setup > Developer Space > Functions). **The first line must keep the Zoho function's own name** (see "Deploying").

## Structure (one calculation, thin wrappers)
| File | Type | Role |
|------|------|------|
| `mlf_aggregate_contact_giving.dg` | standalone | **All the logic.** Synced 2026-11-10 with the live hardened version (deployed 2026-10-27 from the crm-donations-giving project: COQL paging up to 2,000 donations, retries, returns `ERROR:` or `Skipped: more than 2000`). Calculates and writes the giving fields for one Contact. `stampEmpty` = true writes even with no donations (button); false skips them (bulk). |
| `mlf_calculate_giving_history.dg` | button | One-line wrapper used by **all three** "Calculate Giving History" buttons. |
| `mlf_calculate_account_giving_history.dg` | button | P21 (2026-11-30): wrapper behind the Accounts "Calculate Giving History" button (`id` = Accounts - Account Id) -> `mlf_aggregate_account_giving(id,true)`. |
| `mlf_donation_trigger_aggregation.dg` | automation | Wrapper called by the workflow rule "Auto-Update Giving Summary" on every Donation create/edit. Since P18 (D25, deployed 2026-11-25, matches Zoho): refreshes payer Contact, payer Account, soft-credit Contact and soft-credit Account. |
| `mlf_refresh_pages.dg` | standalone | Loops Contacts pages (200 per page) and calls the shared function with `stampEmpty` true (D19: never-donors get £0). |
| `mlf_fill_blank_giving.dg` | standalone | Backfill (D19): runs the shared function (stampEmpty true) on every Contact whose `Lifetime_Giving_Total` is blank, ~800 per run via COQL (`crm_coql`). Run with `0`, then the returned `lastId`, until `more: no`. Rerun with `0` to catch blanks later. |
| `mlf_fill_blank_giving_run.dg` | schedule | Wrapper: `mlf_fill_blank_giving("0")`, attached to the one-off overnight schedules. Throwaway after the backfill. |
| `mlf_nightly_giving_refresh.dg` | standalone | **Nightly refresh (D20).** Mode `changed` = donors whose Donations were created/edited since yesterday + blank Lifetime Giving; `rolling` = the 800 Contacts refreshed longest ago (all Contacts every ~2 weeks). Add `-dry` to list without writing. Excludes Anonymous. Counts Updated/Skipped/Errors separately. **Statement budget (D22):** counts each candidate's gifts and stops adding Contacts at ~150,000 estimated statements (30/gift + 150/Contact); the summary shows Selected, To refresh, budget, deferred, too big. P18 (D25): `changed` also takes soft-credit Contacts and the budget counts soft credits; mode `softcredit` (+`-dry`) refreshes every soft-credit Contact (skips those refreshed today with a total). |
| `mlf_nightly_changed_run.dg` | schedule | Wrapper: `changed`, Daily 01:00 and 03:00 (two schedules; the 03:00 run picks up donors deferred at 01:00). |
| `mlf_nightly_rolling_run.dg` | schedule | Wrapper: `rolling`, Daily 01:30 and 02:00 (two schedules). |
| `mlf_aggregate_account_giving.dg` | standalone | **Accounts (P15, D21; soft credits P18/D25).** Same calculation as the Contact function, reading Donations by `Account`; writes the same 10 giving fields on the Account. `stampEmpty` true gives £0 to Accounts without gifts. Separate file so the live Contact function stays unchanged. Both aggregate functions also write `Soft_Credit_Total` (D25). |
| `mlf_nightly_account_giving_refresh.dg` | standalone | **Nightly Account refresh (D21).** Mode `nightly` = every Account with gifts (447 on 24/11), then blank, then oldest-updated, cap 700; `blank` = only blank Accounts (one-off £0 backfill); add `-dry` to preview. |
| `mlf_nightly_account_run.dg` | schedule | Wrapper: `nightly`, Daily 02:30 (after the Contact runs). |
| `mlf_backfill_soft_credit_amount.dg` | standalone | **One-off (P17, D24, 2026-11-25).** Sets `Soft_Credit_Amount = Received_Amount` on every soft-credited Donation where it is blank; mode `dry` or `run`; COQL id cursor + bulk PUT 100, `trigger: []`. Ran 25/11: 5,194 filled (GBP 433,120.42), 0 errors. Re-runnable (fills blanks only); can be deleted. |
| `mlf_refresh_batch_1.dg` ... `_5.dg` | schedule | One-line wrappers: pages 1-20, 21-40, 41-60, 61-80, 81-108. Keep **off** unless a bulk run is wanted. |

Change the calculation in one file only. Retired copies (do not recreate): `mlf_lifetime_giving_aggregation`, `..._aggregation1`, `..._aggregation2`, `mlf_nightly_giving_refresh` (see decisions.md D12-D13).
The pre-refactor batch function is in git history at commit b1e0005.

## Deploying (in this order)
1. Create `mlf_aggregate_contact_giving` (standalone), test with **Execute** on a known contact.
2. Create `mlf_refresh_pages` (standalone). Test with pages `{1}` only.
3. Create `mlf_calculate_giving_history` (button). Repoint the buttons to it; test; then delete old functions.
4. Replace the code in `mlf_donation_trigger_aggregation` (the live workflow rule calls it).
5. Update the schedule wrappers, leave them off.

**Zoho syntax rules (D16):** signature on line 1 (comments go inside the body); argument types only `string,int,date,float,bool,map`; lists passed as comma-separated strings.
**Naming rule:** when pasting a repo file into a Zoho function, its first code line must carry that function's exact name, or the save may not take and old code keeps running. To confirm a paste worked, search the saved function for `received > 0` (shared function) or run the button on a contact with no donations: new code returns `Updated: ...`; the old copies returned `No donations found`.
**Calling syntax:** the wrappers call `standalone.mlf_aggregate_contact_giving(...)`. If Zoho's editor rejects it, use the form it suggests (e.g. `thisapp.standalone....`) and update the files.

## Commit labels
`<type>(<scope>): <summary>` - types `feat`, `fix`, `chore`, `docs`; scopes `deluge`, `widget`.
