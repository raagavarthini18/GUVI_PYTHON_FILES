class student:
    def __init__(self,name,age,mark):
         self.name=name 
         self.age=age
         self.mark=mark
    def get_mark(self):
         print ("the student name is",self.name,"mark",self.mark)
s1=student("saravana",15,99)
s2=student("ram",15,95)
s1.get_mark()
s2.get_mark()