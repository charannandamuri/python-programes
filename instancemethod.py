class Student :
    def _init_(self,name,marks):
        self.name = name
        self.marks =  marks
    def display(self):
        print('hi',self.name)
        print('your marks',self.marks)
    def grade(self):
        if self.marks >= 60:
          print("you are the first")
        elif self.marks >=50:
          print("you are second")
        elif self.marks >=35:
          print("your are third")
        else :
            print("you are fail")
n = int (input("enter the number of students :"))
for i in range(n):
    name = input('enter name :')
    marks = int(input('enter the marks :'))
    s =Student(name,marks)
    s.display()
    s.grade()
    print()