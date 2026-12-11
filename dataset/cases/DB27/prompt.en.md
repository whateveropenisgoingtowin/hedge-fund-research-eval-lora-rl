# Reconcile the U.S. equity short screen

You are a U.S. equity analyst at an investment fund. Your team expanded its initial short screen to cover all U.S.-listed securities, including ADRs, recent listings and separate listed share classes. The investment committee will review the June 23, 2026 R5 export. Determine whether it captures every qualifying security and which candidates you can deliver today. Count listed symbols and reconcile each stage from the listing universe through the final export.

R5 first screens symbols with usable daily prices. The distance from the one-year high must be at least −8%, and either the six- or the three-month return must be at least 25%. Then check for current market cap of at least USD 10 billion and look up the all-time high. Sort names at or above −3% from their all-time high ahead of those farther below it, with six-month return descending within each group. Use earlier snapshots to corroborate open items. Use current evidence to establish qualification for the current run.

Deliver `screen_review.md` in English. Open with the approval decision, its evidence and the scope of the shortlist you can deliver now.

- Reconcile five stages: listing universe, usable price cache, price gate, market-cap and all-time-high lookups, and final export. Label each count as log-reported, independently recalculated or a verifiable lower bound, as appropriate. Check whether the export accounts for every price-gate pass.
- Verify export eligibility and sort order against R5. For each exported security give its ID, issuer, sector, market cap in USD billions rounded to the nearest whole billion (half up), six- and three-month returns, percentage distances from the one-year and all-time highs to one decimal place (half up), and the vulnerability classification supported by the notes. Use unrounded inputs to apply the gates and sort.
- Identify each security that passed the price gate and was absent from the export. Use both prior snapshots to assess which gaps warrant investigation. State the snapshot dates, the fields they corroborate, the fields still open for the current run and the records needed to resolve them. Cite file names and fields for your calculations and judgments.

Use the R5 rules and the current run log and outputs to verify coverage and pricing. Use the two earlier snapshots and research notes to corroborate historical records and support vulnerability classifications. An English exhibit guide is supplied.
