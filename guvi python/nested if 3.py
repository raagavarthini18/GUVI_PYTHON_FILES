mark=int(input("enter the total mark scored:"))
mathmark=int(input("enter math mark:"))
physicsmark=int(input("enter physics mark:"))
if mark>180:
    if mathmark>85:
        if physicsmark>80:
            print("the student is eligible for admission")
    else:
        print("math mark is not enough")
else:
    print("total mark is not enough")
