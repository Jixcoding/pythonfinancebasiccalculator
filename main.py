
from calculator import analyze_budget, calculate_balance, calculate_savings


income = float(input("What's your monthly income? 📝"))
expenses =float (input("What's your monthly expenses? 📝"))
balance = calculate_balance(income, expenses)
analyze_message = analyze_budget(balance)


savings_percent = float(input("What's your savings percentage? 📈"))
monthly_savings, yearly_savings = calculate_savings(income, savings_percent)


print(f"Your monthly savings: ${monthly_savings:.2f}")
print(f"Your yearly savings: ${yearly_savings:.2f}")

print(f"Your monthly income is: ${income:.2f}")
print(f"Your monthly expenses are: ${expenses:.2f}")
print(f"Your monthly balance is: ${balance:.2f}")
print(analyze_message)