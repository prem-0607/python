# import keyword
# print(keyword.kwlist)
# #casting

# x=7.0
# y=2
# z=2
# b="90"
# print(int(x))
# print(float(y))
# print(complex(z))
# print(str(x))
# print(int(b))


#input Get

#name=input("Enter your Name")
#Age = int(input("Ent er your Age"))
# print(name)
# print(Age)
#print("My Name is:", name , "Age is:" ,Age)
#print(name,Age)

# numr1=int(input ("Enter the Value"))
# number2=int(input ("Enter the Value"))
# print(number1+number2)

# box1,box2,box3,box4 = input("Enter the 4 colors:").split(",")
# # print("my fav color is",box1)
# # print("light color is", box2)
# # print("Dark color is",box3)
# # print("real colors is",box4)
# print("my fav colrs is",box1,box2,box3, box4)

#List, tuple, set, dict

#List: Allow duplicate, mutable(Change value ), ordered

# Names=[ "Priya", "Abi","sri","Hari"]

# #tuple: Allow duplicates, immutable(cannot change value), ordered

# Names=("Priya", "Abi", "Sri", "Har")

# #set: No duplicate, unordered, Mutable

# Names = {"priya", 2, "Abi", "Hari"}

# #Dictionary: Unordered, Mutable, Key-Value pair,No duplicate key

# Names = {
#     "Name":"Priya",
#     "Age": 23
# }


#Arith
# x=44
# y=55
# print(x+y)

# a=15
# b=10
# print(a-b)

# c=23
# d=23
# print(c*d)

# h=30
# p=3
# print(h/p)

# x=5
# y=7
# print(x**y)

# x=10
# y=3
# print(x%y)

# X=17
# y=2
# # print(X//y)

# x=20
# x+=10
# print(x)
# x-=10
# print(x)
# x*=2
# print(x)
# x/=4
# print(x)
# x%=4
# print(x)
# x**=10
# print(x)
# x//=100
# print(x)

# x=10
# x&=3
# print(x)

# x=3
# y=4
# print(x==y)

# x=4
# y=4
# print(x!=y)

# x=10
# y=14
# print(x>=y)
# print(x<=y)
# print(x>y)
# print(x<y)

# a=10
# v=12

# x=10
# y=15
# print(x<y and y<x)

# a=[1, 2, 3]
# b=[1,2,3]
# print(id(a))
# print(id(b))

# a=10
# b=10
# print(id(a))
# print(id(b))



# x=10
# y=10
# z=x
# print(x is z)
# print(x is y)
# print(x==y)

# x=[1,2, 3, 4]
# y=[1, 2, 3, 4]
# z=x
# print(x is z)
# print(x is y)
# print(x==y)

# x=[1,2, 3, 4]
# y=[1, 2, 3, 4]
# z=x
# print(x is not z)
# print(x is not y)
# print(x!=y)

# x=["red", "pink", "yellow"]
# print("red" in x)
# print("pinkey" not in x)
# print ("red" not in x)


#print(12<<3)


#conditional statement

# a=100
# b=100
# if b<a:
#   print("B is big")
# elif a==b:
#   print(" A and B Same") 
# elif a!=b:
#   print("Different")
# else:
#   print("B is small")

# temp=int(input("Enter Tamil marks"))
# temp1=int(input("Enter Eng marks"))
# temp2=int(input("Enter maths marks"))
# total=temp+temp1+temp2
# avg=total/3
# if temp>=35 and temp1>=35 and temp2>=35:
#     print("Pass")
# if avg>=90:
#  print("A")
# elif avg<90:
#  print("B")

# else:
#  print("Fail")
#  print("No grade")

# number=int(input("Enter a number"))
# if number%2==0:
#  print("is a even")
# else:
#   print("is a odd") 

# marks=int(input("Enter u marks")) 
# if marks>=90:
#  print("A")
# elif marks<90 and marks>80:
#  print("B")
# elif marks>35 and marks>=35:
#  print("C")
# else:
#  print("Grde Invaild")

# year=int(input("Enter te year"))
# if year%4==0 and year%100!=0:
#     print(" is a leaf year")
# else:
#     print("is a not leap year")

# fruits=["Apple", "Fig", "Graphs"]
# for x in fruits:
#  print(x)

# total_sum=0
# for number in range(1, 101):
#  total_sum+=number
#  print(f"number:{total_sum}")

# for i in range(1, 11):
#  for j in range(1, 11):
#   product=i*j
#   print(f"Total {product}")
#   print()

#string
# str1="Priya"
# str2="Dharshini"
# str3=str1 + str2
# print(str3)

# str1="Priyadharshini"
# count=0
# for letter in str1:
#  count+=1
# print(count)

# str2="Jeya"
# for letter in str2:
#  print(letter)

# person1="ZyanMalik"
# start=0
# end=4
# substring=" "
# for i in range(start, end):
#  substring+=person1[i]
#  print(substring)

    
