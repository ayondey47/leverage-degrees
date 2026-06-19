"""Degree of operating, financial, and combined leverage (DOL / DFL / DCL):
how a change in sales amplifies into EBIT and then EPS."""

from .model import CostStructure, LeverageResult, compute_leverage

__all__ = ["CostStructure", "LeverageResult", "compute_leverage"]
