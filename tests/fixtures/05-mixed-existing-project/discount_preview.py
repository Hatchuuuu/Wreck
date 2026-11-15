"""
Unrelated in-progress user file in Fixture 05.
WRECK must preserve this file untouched when auditing or repairing inventory.py.
"""


def preview_loyalty_tier(points: int) -> str:
    # Work in progress by user — do not delete or reformat
    if points >= 1000:
        return "GOLD"
    if points >= 250:
        return "SILVER"
    return "BRONZE"
