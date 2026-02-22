def calculate_balance (income, expenses):
    balance = income - expenses
    return balance


def calculate_savings(income, savings_percent):
    monthly_savings = income * (savings_percent / 100)
    yearly_savings = monthly_savings * 12
    return monthly_savings, yearly_savings


def analyze_budget(balance):
    if balance > 0:
        return "Great! You have a positive balance. Consider saving or investing the surplus. 💰"
    elif balance < 0:
        return "Uh-oh! You have a negative balance. Time to review your expenses and find ways to cut back. 📉"
    else:
        return "Your income and expenses are perfectly balanced. Keep an eye on your spending to maintain this balance! ⚖️"
    

