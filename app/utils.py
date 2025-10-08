import re

def parse_money(value: str) -> float:
    if not value:
        return 0.0
    return float(re.sub(r"[^0-9.]", "", value))
