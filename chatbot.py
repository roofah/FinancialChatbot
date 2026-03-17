import pandas as pd

df = pd.read_csv("financials.csv")

metrics_map = {
    "revenue": "Total Revenue",
    "net income": "Net Income",
    "assets": "Total Assets",
    "liabilities": "Total Liabilities",
    "operating cash flow": "Operating Cash Flow"
}

def get_financial_data(company, year, metric):
    row = df[(df['Company'].str.lower() == company.lower()) & (df['Fiscal Year'] == year)]
    if row.empty:
        return None
    return row.iloc[0][metric]

def get_trend(company, metric):
    company_df = df[df['Company'].str.lower() == company.lower()]
    if company_df.empty:
        return None
    company_df = company_df.sort_values('Fiscal Year')
    values = company_df[metric].tolist()
    trend = []
    for i in range(1, len(values)):
        change = values[i] - values[i-1]
        trend.append(f"{change:+}")
    return trend

def get_highest(year, metric):
    year_df = df[df['Fiscal Year'] == year]
    if year_df.empty:
        return None
    max_row = year_df.loc[year_df[metric].idxmax()]
    return f"{max_row['Company']} with {max_row[metric]} million USD"

def advanced_chatbot():
    print("Welcome to Advanced Financial Chatbot!")
    print("Ask about Microsoft, Tesla, Apple (2022-2024).")
    print("Metrics: Revenue, Net Income, Assets, Liabilities, Operating Cash Flow")
    print("You can also ask for trends or highest values across companies.")
    print("Type 'exit' to quit.\n")
    
    while True:
        user_query = input("You: ").lower()
        if user_query == "exit":
            print("Chatbot: Goodbye!")
            break
        
        if "trend" in user_query:
            for key in metrics_map:
                if key in user_query:
                    company = [c for c in ["microsoft", "tesla", "apple"] if c in user_query]
                    if not company:
                        print("Chatbot: Please specify a company for trend analysis.\n")
                        break
                    company = company[0]
                    metric = metrics_map[key]
                    trend = get_trend(company, metric)
                    if trend:
                        print(f"Chatbot: Year-over-year change in {metric} for {company.capitalize()}: {', '.join(trend)}\n")
                    else:
                        print("Chatbot: Data not found.\n")
                    break
            continue
        
        if "highest" in user_query or "largest" in user_query:
            for key in metrics_map:
                if key in user_query:
                    year = [int(s) for s in user_query.split() if s.isdigit()]
                    if not year:
                        print("Chatbot: Please specify a year for comparison.\n")
                        break
                    year = year[0]
                    metric = metrics_map[key]
                    result = get_highest(year, metric)
                    print(f"Chatbot: Highest {metric} in {year} is {result}\n")
                    break
            continue
        
        found = False
        for key in metrics_map:
            if key in user_query:
                found = True
                try:
                    company = [c for c in ["microsoft", "tesla", "apple"] if c in user_query][0]
                    year = int([p for p in user_query.split() if p.isdigit()][0])
                    metric = metrics_map[key]
                    value = get_financial_data(company, year, metric)
                    if value:
                        print(f"Chatbot: {metric} of {company.capitalize()} in {year} is {value} million USD.\n")
                    else:
                        print("Chatbot: Data not found.\n")
                except:
                    print("Chatbot: Please ask like 'Microsoft total revenue 2024'.\n")
                break
        
        if not found:
            print("Chatbot: Sorry, I can only answer predefined metrics, trends, or highest comparisons.\n")

if __name__ == "__main__":
    advanced_chatbot()
