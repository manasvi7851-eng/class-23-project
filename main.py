list = [1,34,5,6,8,3,2,87,6,0]
new_list = [x for x in list if x%3 == 0]
print(new_list)
mydictionary = {str(x) :x**2 for x in list}
print(mydictionary)
mydictionary1 = {str(x) :x**2 for x in list if x%2 == 0}
print(mydictionary1)