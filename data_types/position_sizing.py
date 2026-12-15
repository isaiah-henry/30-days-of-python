"""Size a hypothetical position using a fixed risk limit and whole shares."""

account_balance = 25000
risk_percentage = 0.02
maximum_risk_per_trade = account_balance * risk_percentage
entry_price = 125
stop_loss_price = 117
target_price = 145

risk_per_share = entry_price - stop_loss_price
max_no_shares = int(maximum_risk_per_trade // risk_per_share)
total_capital_required = max_no_shares * entry_price
total_profit = max_no_shares * (target_price - entry_price)
total_loss = max_no_shares * risk_per_share
reward_to_risk_ratio = total_profit / total_loss

print("max monetary risk = £", maximum_risk_per_trade)
print("risk per share = £", risk_per_share)
print("max no shares =", max_no_shares)
print("total capital required = £", total_capital_required)
print("total profit = £", total_profit)
print("total loss = £", total_loss)
print("reward to risk ratio =", reward_to_risk_ratio)
