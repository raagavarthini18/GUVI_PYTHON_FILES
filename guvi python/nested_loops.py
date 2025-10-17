'''for i in range(34):
    for j in range(2):
        print(i,j)'''
'''for i in range(5):
    for j in range(5):
        print("*",end="")
    print()'''
'''for i in range(1,6):
    for j in range(i):
        print("*",end="")
    print()'''
'''def div():
    lst=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
    for i in lst:
        if i%3==0 and i%5==0:
            print("fizzbuzz")
        elif i%5==0:
            print("buzz")
        elif i%3==0:
            print("fizz")
        else:
            print(i)
div()'''
'''def get_data(*data):
    print(data)
get_data(2,3,1,4,5)'''
'''def profile(name ,age):
    print("my name is",name,"my age is",age)
profile("shyam",30)'''
'''def fact(n):
    if n==1:
        return 1
    else:
        return n*fact(n-1)
print(fact(5))'''
'''def reverse():
    string="apple"
    for i in string[::-1]:
        print(i[-1])
reverse()'''
'''exp=lambda x:x**3
print(exp(5))'''
lst=[1,2,3,4,5]
'''mul_by_5=list(map(lambda x:x*5,lst))
print(mul_by_5)'''
'''odds=list(filter(lambda x:x%2==0,lst))
print(odds)'''
