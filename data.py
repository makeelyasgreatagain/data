import pandas as pd
import matplotlib.pyplot as plt



data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Income": [1200, 1300, 1100, 1500, 1600, 1400],
    "Outcome": [900, 1000, 950, 1100, 1200, 1150],
    "Debt": [5000, 4800, 4600, 4400, 4200, 4000]
}

df = pd.DataFrame(data)


df["Net"] = df["Income"] - df["Outcome"]
total_income = df["Income"].sum()
total_outcome = df["Outcome"].sum()
total_net = df["Net"].sum()

print("Total Income:", total_income)
print("Total Outcome:", total_outcome)
print("Net Balance:", total_net)
print("Final Debt:", df['Debt'].iloc[-1])




plt.figure(figsize=(10,5))
plt.plot(df["Month"], df["Income"], marker="o", label="Income")
plt.plot(df["Month"], df["Outcome"], marker="o", label="Outcome")
plt.plot(df["Month"], df["Net"], marker="o", label="Net Balance")
plt.title("Monthly Financial Trends")
plt.xlabel("Month")
plt.ylabel("Amount ($)")
plt.legend()
plt.grid(True)
plt.show()


plt.figure(figsize=(8,5))
plt.plot(df["Month"], df["Debt"], marker="s", color="red", label="Debt")
plt.title("Debt Over Time")
plt.xlabel("Month")
plt.ylabel("Debt ($)")
plt.legend()
plt.grid(True)
plt.show()


plt.figure(figsize=(8,5))
bar_width = 0.35
x = range(len(df))
plt.bar(x, df["Income"], width=bar_width, label="Income")
plt.bar([i + bar_width for i in x], df["Outcome"], width=bar_width, label="Outcome")
plt.xticks([i + bar_width/2 for i in x], df["Month"])
plt.title("Income vs Outcome")
plt.ylabel("Amount ($)")
plt.legend()
plt.show()


plt.figure(figsize=(6,6))
plt.pie([total_income, total_outcome, df['Debt'].iloc[-1]], 
        labels=["Income", "Outcome", "Debt"], autopct="%1.1f%%", startangle=140)
plt.title("Overall Financial Distribution")
plt.show()
