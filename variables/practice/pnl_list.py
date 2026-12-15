"""Summarise a week of fictional trading results in pounds."""

mon = 12500
tue = -4800
wed = 8700
thu = -6200
fri = 15300

week = [mon, tue, wed, thu, fri]

print("Total Weekly PnL:", sum(week))
print("Highest Daily PnL:", max(week))
print("Lowest Daily PnL:", min(week))
print("Number Of Trading Sessions:", len(week))
print("Average Daily PnL:", sum(week) / len(week))
print("Absolute Value Of Worst Daily Loss:", abs(min(week)))
print("Daily PnL Values Sorted From Lowest To Highest:", sorted(week))
