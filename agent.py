import pandas as pd

class ExpenseAgent:

    def __init__(self, df):
        self.df = df

    def analyze_expenses(self):
        return self.df.groupby('category')['amount'].sum()

    def find_high_spending(self):
        summary = self.analyze_expenses()
        return summary.idxmax(), summary.max()

    def generate_suggestions(self):
        category, amount = self.find_high_spending()

        if category == "Food":
            return "Reduce online food orders. Try cooking more at home."
        elif category == "Shopping":
            return "Avoid impulse buying. Set a strict shopping budget."
        elif category == "Entertainment":
            return "Limit entertainment expenses to weekends."
        elif category == "Bills":
            return "Monitor electricity and utility usage to save costs."
        else:
            return f"You are spending a lot on {category}. Try reducing it."

    def budget_alert(self, budget):
        total = self.df['amount'].sum()
        if total > budget:
            return "⚠️ Budget exceeded!"
        return "✅ Within budget"

    def run_agent(self, budget):
        steps = []

        steps.append("Step 1: Reading expense data...")
        summary = self.analyze_expenses()

        steps.append("Step 2: Identifying highest spending category...")
        category, amount = self.find_high_spending()

        steps.append("Step 3: Generating suggestions...")
        suggestion = self.generate_suggestions()

        steps.append("Step 4: Checking budget limits...")
        alert = self.budget_alert(budget)
import pandas as pd

class ExpenseAgent:

    def __init__(self, df):
        self.df = df

    def analyze_expenses(self):
        return self.df.groupby('category')['amount'].sum()

    def find_high_spending(self):
        summary = self.analyze_expenses()
        return summary.idxmax(), summary.max()

    def generate_ai_insights(self, budget):
        summary = self.analyze_expenses()
        total = self.df['amount'].sum()

        insights = []

        # Insight 1
        category, amount = self.find_high_spending()
        insights.append(f"🔍 Highest spending is in **{category} (₹{amount})**.")

        # Insight 2
        if total > budget:
            insights.append("💸 You are exceeding your budget. Immediate control is needed.")
        else:
            insights.append("✅ Your spending is currently within budget.")

        # Insight 3
        if len(summary) > 3:
            insights.append("📊 Your expenses are spread across multiple categories.")
        else:
            insights.append("⚠️ Your spending is concentrated in few categories.")

        # Suggestions
        suggestions = []

        if category == "Food":
            suggestions.append("🍽️ Try reducing online food orders.")
        elif category == "Shopping":
            suggestions.append("🛍️ Avoid impulse purchases.")
        elif category == "Entertainment":
            suggestions.append("🎬 Limit entertainment expenses.")
        else:
            suggestions.append(f"⚡ Optimize spending in {category}.")

        suggestions.append("💡 Set weekly spending limits.")
        suggestions.append("📉 Track daily expenses to avoid overspending.")

        return insights, suggestions

    def run_agent(self, budget):
        steps = []

        steps.append("Reading expense data...")
        summary = self.analyze_expenses()

        steps.append("Analyzing spending patterns...")
        category, amount = self.find_high_spending()

        steps.append("Generating AI insights...")
        insights, suggestions = self.generate_ai_insights(budget)

        steps.append("Evaluating budget status...")
        total = self.df['amount'].sum()

        return steps, summary, category, amount, insights, suggestions, total
        return steps, summary, category, amount, suggestion, alert