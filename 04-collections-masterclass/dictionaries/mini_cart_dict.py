prdoct = {
    "apple": 3,
    "banana": 5,
    "milk": 2
}

price ={"apple":120,
        "banana":30,
        "milk":10}
total =0

for product,quantity in prdoct.items():
    total+=quantity*price[product]

print(total)