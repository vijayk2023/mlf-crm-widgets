# Project Scope - crm-giving-widgets

## Purpose
Show each donor's giving history on the Contact (Lifetime Giving widget) from totals stored on Contact fields and kept current by Deluge functions.

## In scope
- Lifetime Giving widget (`widgets/lifetime_giving/`), Deluge functions (`deluge/`), Contact giving fields, the "Calculate Giving History" button, the donation-trigger workflow, bulk recalculation.

## Out of scope (unless agreed)
- Donation import/sync (see other projects); income_stream diagnostic widgets (untracked, undecided).

## Goals and status (as of 2026-11-30, Session 9)
| Goal | Status |
|---|---|
| 1. Widget shows lifetime, YTD, Gift Aid, last/largest/first gift | Done, verified |
| 2. One shared calculation function + wrappers | Done (D12-D17) |
| 3. Live workflow keeps contacts current | Done |
| 4. Bulk recalculation of all Contacts | Replaced by goal 7 (27/10 batches 2-5 had failed on the statement limit) |
| 6. Every Contact has a Lifetime Giving value (£0 for never-donors) for Zoho Campaigns segments (D19) | Done: 0 blanks since 10/11; kept at 0 by the nightly changed run (on-create rule optional) |
| 5. Edge cases (>200 donations, January YTD refresh) | >200 done (hardened function, up to 2,000); YTD fixed within ~2 weeks by goal 7 |
| 7. Nightly refresh keeps Last Donation Date / totals current for every Contact (D20) | Live from 11/11/2026; statement budget D22; Failures tab clean from 25/11 |
| 8. Duplicate-contact report (review only) | Done 2026-11-30: report built (189 groups); merge decisions = P20 (your review) |
| 9. Accounts carry the same giving history as Contacts (peer #12, D21) | Done 2026-11-24: fields, functions, all Accounts filled, nightly 02:30 schedule (first night clean 25/11); widget on Accounts live 2026-11-30 (P18); manual "Calculate Giving History" button on Accounts 2026-11-30 (P21) |
| 10. Soft credits: separate totals, partial amount, Benevity (peer #6, P16-P19) | P16 decided (D23, automatic creation); **P17 done 25/11 (D24): one per gift, Soft Credit Amount backfilled at 100% on 5,194 Donations, Soft Credit Total fields created**; **P18 done 30/11 (D25): Soft Credit Total live, widget on Contacts and Accounts**; **P19 done 30/11: Benevity matched gifts count once per side** |

## Success criteria
- Every donor Contact has correct totals; spot checks match COQL.

## Open scope questions (see `WORKSPACE-PROGRESS.md` section 1)
- Fate of `widgets/income_stream/`; removing `cert.pem`/`key.pem` from git tracking.

## Stakeholders
Owner: Vijay Vasudevan. Users: MLF fundraising/donor care.
