list1 = [1,2,3]
list2 = [4,5,6]
def addition(num1,num2):
    return num1+num2
result = map(addition,list1,list2)
print(list(result))