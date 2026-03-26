from array2D import slice_me

family = [[1.80, 78.4], [2.15, 102.7], [2.10, 98.5], [1.88, 75.2]]

wrong_data1 = ["string", 1, 1.1, 3]
wrong_data2 = [[1, 1], [22.1, 1], [3.33, 3.14, 1]]

print(slice_me(family, 0, 2))
print(slice_me(family, 1, -2))
print(slice_me(family, 0, 0))
print(slice_me(family, 1, -2))

print()
print("wrong data type:")

print("it's 1D array")
print(slice_me(wrong_data1, 1, 2))

print()
print("diffrent list size")
print(slice_me(wrong_data2, 0, 1))

print()
print("wrong start idx number")
print(slice_me(family, "start", 1))
print()
print("wrong end idx number")
print(slice_me(family, 0, "end"))
