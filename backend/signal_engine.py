
from silver_price import get_silver_price
from utils import extract_weight

def calculate_profit(deal):

    weight=extract_weight(deal["title"])

    if not weight:
        return None

    silver=get_silver_price()

    melt=weight*silver

    profit=melt-deal["price"]

    deal["weight"]=weight
    deal["profit"]=round(profit,2)

    return deal

def profit_score(deal):

    profit=deal.get("profit",0)

    score=min(100,max(0,int(profit)))

    return score
