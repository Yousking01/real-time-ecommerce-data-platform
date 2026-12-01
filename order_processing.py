# Projet: Real-Time E-Commerce DATA Platform
# Task: DE-001 - Order Processing

order_id = "ORD-001"
custumer_name = "Alex Johnson"
product_name = "Laptop"
unit_price = "45000"
quantity ="2"
discount_rate = "10"
delivery_fee = "500"
is_paid = True

# 1. Convert data types
order_id = str(order_id)
custumer_name = str(custumer_name)
product_name = str(product_name)
unit_price = int(unit_price)
quantity = int(quantity)
discount_rate = int(discount_rate)
delivery_fee = int(delivery_fee)
is_paid = bool(is_paid)

# Calcutate gross amount
gross_amount = unit_price * quantity

print(f"Gross Amount: {gross_amount} RUB")

# Calculate discount amount
discount_amount = (gross_amount * (discount_rate/100))

print(f"Discount Amount: {discount_amount} RUB")

# Calculate amount after discount
amount_after_discount = gross_amount - discount_amount

print(f"Amount after discount: {amount_after_discount} RUB")

# Calculate final amount
final_amount = amount_after_discount + delivery_fee

print(f"Final Amount: {final_amount} RUB")


# Validate the final amount
if final_amount > 50000:
    print(f"Validation Status: {is_paid}")

# Display order report
print(f"Convert data types: {order_id} \n {custumer_name} \n {product_name} \n {unit_price} \n {quantity} \n {discount_amount} \n {delivery_fee} \n {is_paid}")
print(f"Gross Amount: {gross_amount} RUB")
print(f"Discount Amount: {discount_amount} RUB")
print(f"Amount after discount: {amount_after_discount} RUB")
print(f"Final Amount: {final_amount} RUB")

# Display Final amount data type
print(f"Data Type: {final_amount} | Type: {type(final_amount).__name__}")
