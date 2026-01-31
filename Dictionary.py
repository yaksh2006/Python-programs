Dictionary = {
    # cost and prices
    "Bottle": 30,
    "Bag": 500,
    "Pen": 10,
    "Table": 200,
    "Bed": 3000,
    "T-shirt": 100,
    "Cup-board": 1000
}
print(Dictionary)
print(Dictionary.keys())
print(Dictionary.values())
Dictionary.update({"Bottle": 35, "kambal": 700})
print(Dictionary)
print(Dictionary.get("Pen1")) #print none
print(Dictionary["Pen1"]) #return error