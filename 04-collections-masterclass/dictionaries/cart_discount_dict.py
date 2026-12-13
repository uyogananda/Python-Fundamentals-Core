cart = {
    "apple": 10,
    "banana": 5,
    "milk": 2
}

prices = {
    "apple": 100,
    "banana": 40,
    "milk": 60
}

total=0
for product,quantity in cart.items():
    total+=quantity*prices[product]

print("Total Bill :-",total)

if total>1000:
    print("Discount is Applied [25%] ")

    discount=total*0.25
    total=total-discount

print(total)

