# class Student:

#     def __init__(self,name,marks):
#         self.name= name         #instance attribute
#         self.marks=marks        #instance attribute
#         print("adding new student in Database")

# s1=Student("karan",97)
# print(s1.name,s1.marks) #karan

# s2=Student("Akash",88)
# print(s2.name,s2.marks)

#Create student class that takes name & marks of 3 subjects as arguments in constructor.Then create a method to print the average.

# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks

#     def get_avg(self):
#         sum= 0 
#         for val in self.marks:
#             sum=sum+val
#         print("Hi",self.name,"you average score is ",sum/3)
# s1=Student("vivek",[90,98,97])
# s1.get_avg()

# s1.marks=[99] 
# s1.get_avg()

# Create account class with 2 attributes - balance & account no. , Create methods for debit , credit &  printing the balance.

class Account:
    def __init__(self,bal,acc):
        self.balance=bal
        self.account_no=acc
        

    #debit method
    def debit(self,amount):
        self.amount=amount
        self.balance=self.balance-amount
        print("Rs.",amount,"was debited")

    #credit method
    
    def credit(self,amount1):
        self.amount1=amount1
        self.balance=self.balance+amount1
        print("Rs.",amount1,"was credited")

    def get_balance(self):
        print(self.balance)


acc1=Account(10000,1234)
acc1.debit(1000)
acc1.credit(5000)
acc1.get_balance()