n=int(input("enter student number:"))
name=input("enter student name:")
marks=(10,20,30)
total=0
for i in marks:
    total+=i
avg_marks=total/3
print("all student details")
print("student number : ",n)
print("student name : ",name)
print("average marks of a student : ",avg_marks)