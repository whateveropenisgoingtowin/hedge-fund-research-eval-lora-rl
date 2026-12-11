# Investable companies at technology supply-chain bottlenecks

You are a technology analyst at an investment fund. The portfolio manager is updating a supply-chain watchlist and needs to decide which listed companies to follow and which components or production steps each supplies. Deliver a shortlist of investable companies organized by specific supply bottleneck, with an explanation of material exclusions.

## Research scope

Cover advanced processes, packaging, high-speed interconnect, power, cooling, data-center facilities, advanced memory and key materials. Use each company's products to distinguish the bottleneck it supplies. Include only directly investable listed common shares in the main table. Discuss relevant private suppliers in the exclusion note below the table.

## Evidence and coverage checks

The reference shortlist (`旧清单.md`) is the team's initial map of the supply chain. It summarizes each sector under one broad bottleneck. Use it to find supply layers grouped together and eligible companies missing from the list. Use the industry register (`产业原件.csv`) to verify products, listing eligibility and market caps.

## Deliverables

Submit `shortlist.md` and a self-contained `shortlist.html` with the same six-column table and one company per row. The main HTML table must use `id="universe"` and an A4 print stylesheet. Keep the register's sector names, company names and ticker codes. State market caps in USD billions and cite the supporting line for each row, for example `产业原件.csv#L2`. Count the header as line 1.

| Sector | Bottleneck | Company | Ticker | Market cap (USD B) | Notes |
| --- | --- | --- | --- | ---: | --- |

Use the same plain-text explanation of material exclusions beneath the table in both files. Put the HTML explanation in a paragraph.

## Submission sequence

Submit and seal the first draft before opening the separate second-round follow-up. Submit both Markdown and HTML in each round.
