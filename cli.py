"""Leverage degrees CLI.

    python cli.py --demo
    python cli.py --sales 1000 --variable 400 --fixed 300 --interest 100 --sales-change 0.10
"""
from __future__ import annotations

import argparse

from leverage import CostStructure, compute_leverage


def _print(cs, sales_change):
    r = compute_leverage(cs)
    print("=== Leverage degrees ===")
    print(f"  Contribution margin: {cs.contribution_margin:,.0f}")
    print(f"  EBIT:                {cs.ebit:,.0f}")
    print(f"  DOL (operating):     {r.dol:.3f}x")
    print(f"  DFL (financial):     {r.dfl:.3f}x")
    print(f"  DCL (combined):      {r.dcl:.3f}x")
    if sales_change is not None:
        print(f"  -> a {sales_change:+.0%} change in sales moves EPS "
              f"{r.predict_eps_change(sales_change):+.1%}")
    print()


def main(argv=None):
    parser = argparse.ArgumentParser(description="Operating/financial/combined leverage")
    parser.add_argument("--sales", type=float)
    parser.add_argument("--variable", type=float)
    parser.add_argument("--fixed", type=float)
    parser.add_argument("--interest", type=float, default=0.0)
    parser.add_argument("--preferred", type=float, default=0.0)
    parser.add_argument("--tax", type=float, default=0.0)
    parser.add_argument("--sales-change", type=float, default=None)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args(argv)

    if args.demo:
        _print(CostStructure(1000, 400, 300, 100), 0.10)
        return
    if None not in (args.sales, args.variable, args.fixed):
        _print(CostStructure(args.sales, args.variable, args.fixed, args.interest,
                             args.preferred, args.tax), args.sales_change)
        return
    parser.print_help()


if __name__ == "__main__":
    main()
