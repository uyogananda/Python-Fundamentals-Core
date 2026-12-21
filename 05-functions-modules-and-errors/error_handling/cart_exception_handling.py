cart={"apple":120,
      "banana":40,
      "mangeo":70,
      "orange":80}

fruit=input("Enter Fruit name :")
try:
    store=cart[fruit]
    quantity=int(input("Enter Quantity :"))
    if quantity<0:
        raise ValueError("Quantity will be grater than zero :")
    total=store*quantity

except KeyError:
    print("Error: Product is not Available")
except ValueError as e:
    print("Error :",e)


print("Total Bill", total)