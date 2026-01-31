shopping_list = ["apples", "milk", "bread", "tomatoes"]
number_list = [2,3,5,7,11,13]
hetero_list = ["Manha", 13, 5.3, True]

size = len(hetero_list)
print(f"Size of the hetero list = {size}")

print(f"The first element's index value is 0 so the element is : {hetero_list[0]}")
print(f"the second element's index value is 1 so the element is : {hetero_list[1]}")
print(f"The third element's index value is 2 so the element is : {shopping_list[2]}")
print(f"So the last element f {shopping_list} is = {shopping_list[len(shopping_list)-1]}")
print(f"So the last element of the {number_list} is = {number_list[len(number_list)-1]}")

my_list = [10,11,20,22,30,33,40,44,50,55,60,66,70,77,80,88,90,99]
print(f"Slicing my arry : {my_list[1:8]}")
print(f"Slice from the beginning : {my_list[:8]}")
print(f"Slice till the end : {my_list[8:]}")