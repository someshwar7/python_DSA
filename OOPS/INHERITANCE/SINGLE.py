class person:
    def name(self,n):
        name=input()
        return name
class student(person):
    def students_details(self,n):
        for i in range(n):
            tam=int(input())
            eng=int(input())
            math=int(input())
            sci=int(input())
            soc=int(input())
            sum=tam+eng+math+sci+soc
            tot=sum/5
            print(sum)
obj=student()
n=int(input())
obj.name(5)
obj.students_details(n)
