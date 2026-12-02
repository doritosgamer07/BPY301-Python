shop = "Zheng Rong Hub"
item1, price1, qty1 = "Kopi O", float("2.50"), int("3")
item2, price2, qty2 = "Teh Tarik", float("3.00"), int("2")
item3, price3, qty3 = "Roti Canai", float("4.20"), int("1")

total1 = price1 * qty1
total2 = price2 * qty2
total3 = price3 * qty3
subtotal = total1 + total2 + total3

print(shop)
print(f"{item1}: RM {price1} x {qty1} = RM {total1:.2f}")
print(f"{item2}: RM {price2} x {qty2} = RM {total2:.2f}")
print(f"{item3}: RM {price3} x {qty3} = RM {total3:.2f}")
print(f"Subtotal: RM {subtotal:.2f}")
print(f"Tax: RM {subtotal * 0.06:.2f}")
print(f"Total: RM {subtotal * 0.06 + subtotal:.2f}")
