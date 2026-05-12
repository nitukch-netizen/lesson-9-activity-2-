myset = {1,2,2,3,4,4,4}
print('Set:', myset)

myset.add(5)
print('updated set:', myset)
set1 = myset
set2 = {2,4,4,6}

print("\nset 1", set1)
print("set 2:", set2)
print("difference")
print(set1.difference(set2))
print("Symmetric difference:")
print(set1.symmetric_difference(set2))