setups = [("EURUSD", 450), ("GPBUSD", -220), ("XAUUSD", 800), ("USDJPY", -100), ("US500", 0)]
def categorize_trades(trades):
    x = []
    y = []
    z = []
    results = {"Profit": x,
               "Loss": y,
               "Break even": z}
    for pair, pnl in trades:
        if pnl > 0:
            x.append(pair)
        elif pnl < 0:
            y.append(pair)
        else:
            z.append(pair)
    return results

print(categorize_trades(setups))
