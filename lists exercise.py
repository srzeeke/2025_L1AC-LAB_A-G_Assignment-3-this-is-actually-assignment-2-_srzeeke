#3 Lists exercise
# starts with items prices
cart = [10,25,30,15,40]
print("Initial cart:", cart)

# the costumer adds another item counting 50
# use .append (append means add on)
cart.append(50)
print("After adding 50:", cart)

# they realized they dont want the item that costs 15 cents, so remove it
# .remove to remove
cart.remove(15)
print("After removing 15:", cart)

# they add a discount coupon worth 20 at position 2 in the cart
# .insert to keep discount as a seperate negative item
cart.insert(2, -20)
# another approach: cart[2] = cart[2] * 0.8 with 0.8 being the price u have to pay (only 80%) if you got 20% off 
print("After adding -20 discount at position 2:", cart)

# later, they shop more and add[5,60,35] to the cart
# .extend for adding new stuff
cart.extend([5, 60, 35])
print("After extending with [5, 60, 35]:", cart)

# sort the cart in descending order
# .sort is always ascending on default, to do descending u have to put reverse in it
sorted_cart = sorted(cart, reverse=True)
print("Original cart:", cart)
print("Sorted (descending):", sorted_cart)
# another approach
cart.sort(reverse=True)
print("Sorted in descending order:", cart)

# print the cart, top 3 most expensive items, and the 2 cheapest items.
print("Final cart:", cart)
print("Top 3 most expensive items on the cart's price:", cart[:3]) # same as cart[0:3]
print("2 cheapest items:", cart[-2:])
# same as cart[-2:len(cart)]
# cart[-2:len(cart)] means:
# - Start at index -2 (2nd from the end)
# - End at index len(cart) (end of the list)