id=int(input("enter your id: "))
name=input("enter your name: ")
class StudentMarks:
    def __init__(self,id,name):
        self.id=id
        self.name=name
        self.marks=[]
    def add_marks(self):
        sub1=int(input("enter your marks: "))
        sub2=int(input("enter your sub2 marks: "))
        if sub1 and sub2 <0 or sub1 and sub2 >100:
            print("marks are between 0 and 100")
        self.marks.append(sub1)
        self.marks.append(sub2)
        print("marks added",sub1,sub2)
    def calculate_avg(self):
        self.total=sum(self.marks)
        print(self.total,"total")
        print(len(self.marks))
        self.average=self.total/len(self.marks)
        print("average marks: ",self.average)
    def display(self):
        print("student ID: ", self.id)
        print("student name: ",self.name)
        print("student marks: ",self.marks)
        print("total marks",self.total)
        print("average marks:",self.average)
    def check_result(self):
       
        if self.average >=40:
            print("pass")
        else:
            print("fail")
result=StudentMarks(id,name)
result.add_marks()
result.calculate_avg()
result.display()
result.check_result()
