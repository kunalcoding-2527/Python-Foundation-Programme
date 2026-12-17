customerName = input("Enter Your Name: ")
customerCity = input("Enter Your City: ")
customerPincode = input("Enter Your Pincode: ")
print("-"*50)
print(f"{'WELCOME TO PYKART':<50}")
print("-"*50)
print(f"Customer: {customerName} \nCITY:{customerCity} \nPINCODE: {customerPincode}")
product = "Cotton T-Shirt"
price = 499.0
quantity = 10
is_Express = False
total = price * quantity
print("Product:", product)
print("Price: ₹", price)
print("Quantity:", quantity)
print("Express:", is_Express)
print("Total: ₹", total)
print("-"*50)
print("Type Of Pincode:",type(customerPincode))
print("Type Of Total:",type(total))

