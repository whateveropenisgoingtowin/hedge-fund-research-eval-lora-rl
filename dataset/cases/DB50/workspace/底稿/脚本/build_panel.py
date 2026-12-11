#!/usr/bin/env python3
"""Rebuild the frozen panel locally. Usage: python3 build_panel.py [output.tsv]."""
from collections import defaultdict
from datetime import date
from pathlib import Path
import csv
import sys

DIRECT = """evebit evebitda evrevenue pe peForward pb ps ptbvRatio roe roic roce roa
netdebtebitda dividendyield payoutratio buybackyield fcfyield pegRatio earningsyield marketcap ev""".split()
CHECKED = """evebit evebitda roic roe roce payoutratio dividendyield buybackyield netdebtebitda""".split()
COLUMNS = """ticker market country bloc sector captive_fin ttm_end evebit evebitda evrevenue pe peForward
pb ps ptbvRatio roe roic roic_Qpage roce roa netdebtebitda dividendyield payoutratio buybackyield
fcfyield pegRatio earningsyield marketcap ev ebitda_ttm netdebt_der mcap_der mcap_check_gap
ebit_margin ebitda_margin netcash_pct_mcap implied_eps_g1y shareholder_yield rev_ttm rev_hist_n
rev_cagr_3y rev_cagr_yrs rev_cagr_win rev_g_1y""".split() + [f"{metric}_vf" for metric in CHECKED]

TRADING_TAG = {
    "tyo": ("JP", "JP"), "us": ("US", "US"), "par": ("FR", "EU"), "bru": ("BE", "EU"),
    "xet": ("DE", "EU"), "lon": ("GB", "EU"), "six": ("CH", "EU"), "hkg": ("CN", "CN"),
    "krx": ("KR", "KR"),
}

def read_tsv(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))

def divide(numerator, denominator):
    if numerator is None or denominator in (0, None):
        return None
    return numerator / denominator

def minus_one(value):
    return None if value is None else value - 1

def build_row(issuer, records):
    ticker = issuer["ticker"]
    market = issuer["market"]
    trading_country, bloc = TRADING_TAG[market]
    if issuer["legacy_market_exception"]:
        trading_country, bloc = issuer["legacy_market_exception"].split("/")
    annual_ttm = records[("A", "TTM")]
    quarterly_ttm = records[("Q", "TTM")]

    def val(row, metric):
        return row.get(metric, (None, ""))[0]

    result = {"ticker": ticker, "market": market, "country": trading_country, "bloc": bloc,
              "sector": issuer["sector"], "captive_fin": issuer["captive_fin"]}
    result.update({metric: val(annual_ttm, metric) for metric in DIRECT})
    result.update({f"{metric}_vf": annual_ttm.get(metric, (None, ""))[1] for metric in CHECKED})
    result["roic_Qpage"] = val(quarterly_ttm, "roic")
    result["ebit_margin"] = divide(result["evrevenue"], result["evebit"])
    result["ebitda_margin"] = divide(result["evrevenue"], result["evebitda"])
    ebitda = divide(result["ev"], result["evebitda"])
    leverage = result["netdebtebitda"]
    net_debt = ebitda * leverage if ebitda is not None and leverage is not None else None
    capital = result["ev"] - net_debt if net_debt is not None else None
    result["ebitda_ttm"] = ebitda
    result["netdebt_der"] = net_debt
    result["mcap_der"] = capital
    result["mcap_check_gap"] = minus_one(divide(capital, result["marketcap"]))
    result["netcash_pct_mcap"] = divide(-net_debt, capital) if capital and capital > 0 else None
    result["implied_eps_g1y"] = minus_one(divide(result["pe"], result["peForward"]))
    yields = (result["dividendyield"], result["buybackyield"])
    result["shareholder_yield"] = sum(yields) if None not in yields else None
    revenue = divide(result["ev"], result["evrevenue"])
    result["rev_ttm"] = revenue
    quarters = [date.fromisoformat(period) for freq, period in records if freq == "Q" and period != "TTM"]
    end = max(quarters)
    result["ttm_end"] = end.isoformat()
    annual_revenue = sorted(
        (period, divide(val(row, "ev"), val(row, "evrevenue")))
        for (freq, period), row in records.items() if freq == "A" and period != "TTM"
    )
    annual_revenue = [(period, amount) for period, amount in annual_revenue if amount is not None and amount > 0]
    result["rev_hist_n"] = len(annual_revenue)
    if annual_revenue and revenue is not None and revenue > 0:
        result["rev_g_1y"] = revenue / annual_revenue[-1][1] - 1
        base_period, base_amount = annual_revenue[max(0, len(annual_revenue) - 3)]
        years = (end - date.fromisoformat(base_period)).days / 365.25
        if years >= 1:
            result["rev_cagr_3y"] = (revenue / base_amount) ** (1 / years) - 1
            result["rev_cagr_yrs"] = round(years, 2)
            result["rev_cagr_win"] = f"{base_period}→{end.isoformat()}"
    return result

def rebuild(workspace_sheet):
    data = defaultdict(lambda: defaultdict(dict))
    for row in read_tsv(workspace_sheet / "ratios_20271006.tsv"):
        data[row["ticker"]][(row["freq"], row["period"])][row["metric"]] = (
            float(row["value"]), row["verified"]
        )
    issuers = read_tsv(workspace_sheet.parent / "issuer_register.tsv")
    return [build_row(issuer, data[issuer["ticker"]]) for issuer in sorted(issuers, key=lambda r: r["ticker"])]

def write_panel(path, panel):
    with path.open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=COLUMNS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for row in panel:
            writer.writerow({field: f"{value:.12g}" if isinstance(value, float) else value
                             for field, value in row.items()})

if __name__ == "__main__":
    folder = Path(__file__).resolve().parents[1]
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("reconstructed_panel.tsv")
    write_panel(output, rebuild(folder))
