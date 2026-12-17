productPrice =float(input("Enter The Product Price: "))
theQuantity = int(input("Enter The Quantity:"))
couponCode = input("Enter The Coupon Code:").strip().upper()
Subtotal = productPrice*theQuantity
print(f"Product Price: (Rs) {productPrice} \nQuantity: {theQuantity} \nCoupon Code: {couponCode}")
if Subtotal>=500 and couponCode=="NEW10":
    print("Coupon Applied: 10% Off")
    Discount = Subtotal*10/100
    NewSubtotal = Subtotal-Discount
    if NewSubtotal>=499:
        deliveryCharges = 0.0
    else:
        deliveryCharges = 40.0
    theQuantity = round(theQuantity//3,2)
elif Subtotal<500 and couponCode=="NEW10": 
    print("Coupon Application Failed: Minimum Purchase of Rs. 500 Required")
    moreAmount = 500-Subtotal
    print(f"Please add more Items upto the Rs.{moreAmount} to your cart to avail the coupon!!")
    Discount = 0.0
    NewSubtotal = Subtotal
    deliveryCharges = 40.0 
    theQuantity = 0
else:
    print(f"Coupon Code Invalid!! \nNo Discount Applied")
    Discount = 0.0
    NewSubtotal = Subtotal
    deliveryCharges = 40.0
    theQuantity = 0
print("*"*60)
print(f"Subtotal: (Rs) {Subtotal} \nDiscount: {Discount}  ")
print("Delivery Charges: Rs.", deliveryCharges)
print("Free Gifts: ",theQuantity)
toPay = round(NewSubtotal+deliveryCharges, 2)
print("To Pay: Rs", toPay)


