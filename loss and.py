"""# Profit or Loss Calculator

cost_price = float(input("Geli qiimaha aad ku iibsatay (Cost Price): "))
selling_price = float(input("Geli qiimaha aad ku iibisay (Selling Price): "))

if selling_price > cost_price:
    profit = selling_price - cost_price
    print("Waxaad heshay PROFIT (Faa'iido) =", profit)

elif selling_price < cost_price:
    loss = cost_price - selling_price
    print("Waxaad gashay LOSS (Khasaaro) =", loss)

else:
    print("Profit iyo Loss midna ma jiro (No Profit No Loss)")"""
    # Profit & Loss Calculator

# Input
# Profit & Loss Calculator

# # Gelinta xogta
buy_price = float(input("Qiimaha aad ku iibsatay hal xabbo: "))
quantity = int(input("Tirada xabbaha aad iibsatay: "))
sell_price = float(input("Qiimaha aad ku iibinayso hal xabbo: "))

# Xisaabinta
total_cost = buy_price * quantity
total_revenue = sell_price * quantity
profit_loss = total_revenue - total_cost

# Natiijada
print("\n--- Natiijo ---")
print(f"Wadarta lacagta aad ku iibsatay: {total_cost}")
print(f"Wadarta lacagta aad ku iibisay: {total_revenue}")

if profit_loss > 0:
    print(f"Faa'iido (Profit): {profit_loss}")
elif profit_loss < 0:
    print(f"Khasaare (Loss): {abs(profit_loss)}")
else:
    print("Ma jirto faa'iido iyo khasaare (Break-even)")
