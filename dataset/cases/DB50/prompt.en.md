# Rebuild the regional EV/EBIT comparison

The portfolio manager wants to quantify Japan's valuation discount or premium to the US and Europe. The research desk has an archived panel of 69 issuers. Some issuers are listed outside their principal operating market, and the archive includes quotes from different times. Rebuild the EV/EBIT comparison for the 6 October 2027 archive so the portfolio manager can use it in the investment review.

Use the formal regression sample (Sample 2), group issuers by principal operations and keep each issuer's frozen valuation basis. Recalculate the issuer counts and medians for Japan, the US, Europe, China and Korea. Use the register, regression records, frozen quotations and company exhibits to check operating geography, sample membership and pricing. Explain conflicts in the archive, which evidence you followed and how those choices affect the comparison. Base your calculations on the supplied simulated evidence.

Submit two UTF-8 files at the working directory root.

- `可比中位表_20271022.csv` with the header `bloc,n,evebit_median`, followed by JP, US, EU, CN and KR in that order. Report medians to four decimal places.
- `口径说明_20271022.md` in English or Chinese, at most 20 lines. Explain the sample, valuation timing, evidence decisions and material corrections. Cite file names and locations. The last line gives Japan's median divided by the US median minus one, and Japan's median divided by Europe's median minus one. Report both as percentages to one decimal place.
