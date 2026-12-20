"""Yer tutucu paket. Asil tradingview-screener PyPI'dan kaldirildi."""
_MSG = "tradingview-screener PyPI'dan kaldirildi; tarama (screener) ozelligi kullanilamiyor."

class Query:
    def __init__(self, *args, **kwargs):
        raise RuntimeError(_MSG)

def col(*args, **kwargs):
    raise RuntimeError(_MSG)
    
