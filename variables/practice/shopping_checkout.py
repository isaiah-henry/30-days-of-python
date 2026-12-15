"""Calculate an order subtotal and add delivery once per order."""

product_name = input("Product name: ")
price_per_unit = float(input("Price per unit: "))
quantity_purchased = int(input("Quantity purchased: "))
subtotal = price_per_unit * quantity_purchased
delivery_fee = float(input("Delivery fee: "))
final_order_total = subtotal + delivery_fee

print("product_name: ", product_name)
print("price_per_unit: ", price_per_unit)
print("delivery_fee", delivery_fee)
print("Subtotal: ", round(subtotal, 2))
print("Total: ", round(final_order_total, 2))
