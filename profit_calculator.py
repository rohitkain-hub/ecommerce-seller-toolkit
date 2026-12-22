def calculate_profit():
    print("E-commerce Seller Profit Calculator")

    sales = float(input("Selling price (INR): "))
    cost = float(input("Product cost: "))
    packing = float(input("Packing cost: "))
    shipping = float(input("Shipping cost: "))
    fees = float(input("Marketplace fees: "))
    ads = float(input("Advertising cost: "))
    returns = float(input("Expected return loss per order: "))

    total_cost = cost + packing + shipping + fees + ads + returns
    profit = sales - total_cost
    margin = (profit / sales * 100) if sales > 0 else 0

    print(f"Total Cost: INR {total_cost:.2f}")
    print(f"Net Profit: INR {profit:.2f}")
    print(f"Profit Margin: {margin:.2f}%")

if __name__ == "__main__":
    calculate_profit()
