rules = "risk only 1 percent and target a 1:2 R:R"

def trade_strategy(x, y):
    if y == "BULLISH" and x == "BULLISH":
        return "longs only"
    elif y == "BEARISH" and x == "BULLISH":
        return "trends don't align - no trade"
    elif x == "BEARISH" and y == "BULLISH":
        return "trends don't align - no trade"
    elif x == "BEARISH" and y == "BEARISH":
        return "shorts only"
    elif y == "CHOPPY":
        return "No trade!"
    else:
        return "Enter a valid bias!"

def calculate_risk(balance):
    max_risk = round(balance * 0.01, 2)
    target_profit = round(balance * 0.02, 2)
    return max_risk, target_profit


x = input("What is the daily bias (BULLISH/BEARISH/CHOPPY)? ").upper()

if x == "CHOPPY":
    print("Daily is choppy - No trade!")
elif x != "BULLISH" and x != "BEARISH":
    print("Enter a valid bias!")
else:
    y = input("What is the 4 hour bias (BULLISH/BEARISH/CHOPPY)? ").upper()
    decision = trade_strategy(x, y)
    print(f"\nDecision: {decision}")

    if decision == "longs only" or decision == "shorts only":
        print(f"Execution Rule: {rules}")
        account_balance = float(input("Enter your account balance: "))
        risk_amount, profit_target = calculate_risk(account_balance)
        print(f"Max Risk (1%): {risk_amount} | Target Profit (2%): {profit_target}")
