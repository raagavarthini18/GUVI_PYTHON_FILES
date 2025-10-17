x=int(input("enter any number:"))
y=int(input("enter any number:"))
z=input("enter the operation:")
if z=='add':
    print("the sum is:",x+y)
elif z=='subract':
    print("the difference is:",x-y)
elif z=='multiply':
    print("the product is:",x*y)
elif z=='divide':
    print("the division is:",x//y)
else:
    print("the operation cannot be performed") 
