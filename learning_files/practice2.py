#WAP to input user's first name & print its  length

# name=input("name= ")
# print(len(name))

# WAP to check if a number entered by user is odd or even
# num= int(input("num= "))
# if(num%2==0):
#     print("number is even")
# else:
#     print("number is odd")

#WAP to find the greatest of 3 numbers entered by the user
# a=int(input("a= "))
# b=int(input("b= "))
# c=int(input("c= "))
# if((a>b and c)):
#     print("a is the greatest")
# elif((b>c and a)):
#     print("b is the greatest")
# elif((c>a and b)):
#     print("c is the greatest")
# else:
#     print("tie in greatest numbers")

#OR We can also write 
# if(a>=b and a>=c):
#     print("first number is largest",a)
# elif(b>=c):
#     print("2nd number is largest",b)
# else:
#     print("3rd number is largest",c)


#WAP to ask the user to enter names of their 3 favorite movies and store them in a list

# movie1=input("1st movie---")
# movie2=input("2nd movie---")
# movie3=input("3rd input---")

# list=[movie1,movie2,movie3]
# print(list)

#or  

# movies=[]
# movie1=input("1st movie---")
# movie2=input("2nd movie---")
# movie3=input("3rd input---")
# movies.append(movie1)
# movies.append(movie2)
# movies.append(movie3)
# print(movies)

#WAP to check if a list contains a pailndrome of elements 
# list=[1,2,1]
# list1=list.copy()
# list1.reverse()
# if(list1==list):
#     print("list is a palindrome")
# else:
#     print("list is not a palindrome")

#WAP to count number of students with the "A" grade in the following tuple.
#["C","D","A","A","B","B","A"]

grade=("C","D","A","A","B","B","A")
print(type(grade))
print(grade.count("B"))