companies={"apple":"AAPL", "amazon":"AMZN" , "tesla":"TSLA" ,"google":"GOOG" }
stock_prices = {
    "AAPL": 180,"TSLA": 250,"GOOG": 2800,"AMZN": 3500}
total=0
portfolio={}

print("---------------STOCK PORTFOLIO TRACKER-------------------")

while True:
    company_name=input("Enter Company Name: ").lower()
    if company_name in companies.keys():
        symbol=companies[company_name]

        while True:
            try:
                shares=int(input("Enter the number of shares: "))
                if shares<1:
                    print("Enter a  number greater than or equal to 1.")
                else: break
            except ValueError:
                print("Invalid input. Please enter an integer for the number of shares.")

        portfolio[company_name]=portfolio.get(company_name,0)+shares
        price=stock_prices[symbol]*shares
        total=total+price


        choice=input("do you wish to add another company:(yes/no): ?").lower()
        if choice=="no":
            print("--------------------PORTFOLIO SUMMARY---------------------------")
            for company,shares in portfolio.items():
                symbol=companies[company]
                price=stock_prices[symbol]*shares
                print(f"{company.capitalize()}: {symbol} : {shares} shares--- {price:.2f}$")
            print("the total invesement is:",total,"$")
            break

    else:
        print("the company name doesn't exist")





