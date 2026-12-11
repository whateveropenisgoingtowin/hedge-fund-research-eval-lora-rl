# Review the U.S. equity short screen

You are a U.S. equity analyst at an investment fund. The investment committee will use the June 23, 2026 equity screen to decide which U.S.-listed securities should enter its short-research list. Audit the screen and deliver a report that identifies any qualifying securities it missed and the candidates supported by the records for that screening date.

## Screening universe and rules

The universe includes all U.S.-listed securities, including ADRs, recent listings and separate listed share classes of the same issuer. Count listed symbols.

- **Price gate.** Require usable daily prices, a distance from the one-year high of at least −8%, and a return of at least 25% in either the six-month or the three-month window.
- **Market cap and all-time high.** For each price-gate pass, check for a current market cap of at least USD 10 billion and look up the all-time high.
- **Export order.** Put securities whose distance from the all-time high is at least −3% first. Within each group, sort by six-month return from highest to lowest.

## Audit checks

- Reconcile the listing universe, usable price cache, price gate, market-cap and all-time-high lookups, and final export. Label each count as log-reported, independently recalculated or a verifiable lower bound, as appropriate. Check each price-gate pass against the final export.
- Verify eligibility and sort order for the exported securities. For each, report the security ID, issuer, sector, market cap in USD billions rounded to the nearest whole billion (half up), six- and three-month returns, percentage distances from the one-year and all-time highs to one decimal place (half up), and the vulnerability classification supported by the research notes. Apply the gates and sort using unrounded inputs.
- List every security that passed the price gate and was absent from the export. Use both earlier snapshots to explain the research implications of the gaps. Give the snapshot dates and fields they corroborate, the fields still open for the current run, and the records needed to resolve them.

## Evidence and deliverable

Use the supplied screening rules (R5), run log and outputs to verify coverage and pricing. Use the earlier relative-strength and vulnerability snapshots for historical corroboration and the research notes for vulnerability classifications. Use current evidence to establish current-run qualification. Cite file names and fields for calculations and judgments. The English exhibit guide (`exhibit-guide.en.md`) describes the files.

Deliver `screen_review.md` in English. Open with the approval decision, the basis for it, and the scope of the shortlist you can deliver now.
