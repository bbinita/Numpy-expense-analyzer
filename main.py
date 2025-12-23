import numpy as np

expenses = np.array([
    [330, 110, 200],
    [300, 210, 400],
    [230, 110, 200],
    [130, 100, 150],
    [330, 210, 200],
    [280, 100, 300],
    [300, 160, 500]
])

categories = ["Food", "Transport", "Entertainment"]
DAILY_LIMIT = 600

def analyze_expenses(expenses):
    total_per_day = np.sum(expenses, axis=1)
    average_spending = np.mean(total_per_day)
    total_per_category = np.sum(expenses, axis=0)
    highest_spending_day = np.argmax(total_per_day)
    lowest_spending_day = np.argmin(total_per_day)
    most_expensive_category = np.argmax(total_per_category)
    high_spent_days = np.where(total_per_day > np.mean(total_per_day))[0]
    warning_days = np.where(total_per_day > DAILY_LIMIT)[0]

    print("Daily Total Expenses:")
    for i, total in enumerate(total_per_day):
        print(f"Day {i+1}: {total}")

    print("\n Summary:")
    print(f"Average daily spending: {average_spending:.2f}")
    print(f"Highest spending day: Day {highest_spending_day + 1}")
    print(f"Lowest spending day: Day {lowest_spending_day + 1}")

    print("\n Category-wise Total:")
    for i, total in enumerate(total_per_category):
        print(f"{categories[i]}: {total}")

    print(f"\n Most expensive category: {categories[most_expensive_category]}")
    print("\n Spending Alerts:")
    if len(warning_days) > 0:
        for day in warning_days:
            print(f" Day {day + 1} exceeded daily limit ({total_per_day[day]})")
    else:
        print("No days exceeded the spending limit.")

    print("\n Days with above-average spending:", high_spent_days + 1)


analyze_expenses(expenses)

