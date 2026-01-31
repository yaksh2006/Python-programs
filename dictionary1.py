Stationary = {
    # Items and there cost
    "daal": 40,
    "rice": 50,
    "toothpaste": 20,
    "brush": 10,
    "noodles": 35
}


print(Stationary,type(Stationary))
print(Stationary.items())
print(Stationary.values())
print(Stationary.keys())
print(Stationary.get("brush"))
Stationary.update({"noodles": 40})
Stationary.update({"apple": 50, "grapes": 45})
print(Stationary)
a = Stationary.pop("noodles","default")
print(a)
print(Stationary)
item = Stationary.popitem()
print(item)
Stationary.clear()
print(Stationary)
new_Stationary = Stationary.copy()
print(Stationary)
print(new_Stationary)