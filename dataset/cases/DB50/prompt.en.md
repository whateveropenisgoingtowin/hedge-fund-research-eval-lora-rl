# Compare regional EV/EBIT multiples

The portfolio manager wants to know how Japan's EV/EBIT (enterprise value divided by earnings before interest and taxes) compares with the US and Europe. Use the 6 October 2027 archive of 69 issuers to prepare a table of regional median multiples and a short methodology note for the investment review.

## Define the comparison and recalculate the medians

Use the formal regression sample (Sample 2) to determine which issuers to include. Group them by where they principally operate and recalculate the issuer count and median EV/EBIT for Japan, the US, Europe, China and Korea. An issuer's listing market may differ from its principal operating market, and quotations in the same archive batch can come from different trading dates. Keep each issuer's valuation basis as fixed in the archived panel.

## Check the supporting records

The issuer register is `issuer_register.tsv`. The `底稿/` folder contains regression output, the valuation panel, per-issuer frozen quote records and company exhibits. Use these records to check operating geography, sample eligibility and quote timing. When records conflict, explain which evidence you used and how the choice affects the comparison. Base all calculations and judgments on the supplied materials.

## Submit the median table and methodology note

Submit two UTF-8 files at the working directory root.

- `可比中位表_20271022.csv` with the header `bloc,n,evebit_median`. Order the rows JP, US, EU, CN and KR. Report medians to four decimal places.
- `口径说明_20271022.md` in English or Chinese, at most 20 lines. Explain the sample, valuation dates, evidence choices and material corrections. Cite file names and locations. In the last line, report Japan's discount or premium to each of the US and Europe as `Japan's median / comparison market median - 1`. Express both results as percentages to one decimal place.
