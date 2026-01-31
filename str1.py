def duplicate_number(number):
    return list(set(number))

pizza=[1,1,2,3,3,4,5,6,7,8,9,0]
unique_number=duplicate_number(pizza)
print("Unique number is",unique_number)