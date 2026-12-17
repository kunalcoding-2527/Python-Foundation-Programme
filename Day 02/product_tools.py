product = {"name": "Running Shoes", "price": 2499, "cost_price":1500}
viewed = {"P101", "P102", "P103"}
bought = {"P102"}
wishlist = {"P103", "P106"}
print("Product:", product.get("name"))
print("Discount:", product.get("Discount",0))
product.update({"price": 1500})
print("Updated:",product)
Public = product.copy()
Public.pop("cost_price")
print("Public:", Public)
print("Recommended:", sorted(viewed.difference(bought)))
print("All Interested:", sorted(viewed.union(wishlist)))
