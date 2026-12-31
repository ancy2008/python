# name="abi"
# age=18
# height=159.0


# fruits=["apple","mango","orange"]
# colours=("red","blue","pink")

# profile={name:"abi",age:18,height:159.0}

# hobbies={"reading","writing",}

# 'is_student_there_true'

# print(name,type(name))
# print(age,type(age))
# print(height,type(height))


# print(f'my name is {name} and my age is {age} and my height is {height}')
# print( f'my favourite fruit is {fruits}')
# print(f'my favourite colour is{ colours}')
# print(f'my profile is {profile}')
# print(f' my hobbies are {hobbies }')




# name=input("enter your name : ")
# print(f'hello {name}')

# clg_name=input("enter your college name : ")
# print(clg_name)

# number1=float(input("enter the number:"))
# print(f'hello{number1}')
# number2=float(input('enter the number:'))
# print(f'hello{number2}')
# print(number1+number2)

# name1=("abi")
# name2=('sv')
# print(name1+name2)

# number1=int(input("enter the number:"))
# print( f'hello{number1}')
# number2=int (input('enter the number:'))
# print (f'hello{number2}')
# print(number1+number2)


# a=5
# b=2
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print (a%b)
# print (a//b)
# print(a**b)

# a=10
# b=5
# print(a==b)
# print(a!=b)
# print(a>b)
# print(a<b)
# print(a>=b)
# print(a<=b)

# a=10
# b=5
# print(a>5 and b<10)
# print(a>5 and b>10)
# print(a>5 or b>10)
# print(a<5 or b>10)
# print(not(a>5))
# print(not(b>10))

# a=10 
# print(a)

# # a=a+5
# a+=5
# print(a)

 
# a-=5
# print(a)

# a*=5
# print(a)

# a/=5
# print(a)

# a%=5
# print(a)

# a**=5
# print(a)

    
# a=0

# if a>0:
#      print( "a is positive ")  
# elif a==0:
#      print(" a is neutral")
# else:
#     print("a is negative")      
     
# age=18
# if age>=18:
#     print(" eligible to vote ")
# else:
#     print("not eligible to vote")
     
# a=40 
# b=20
# if a>b:
#      print("a is greater than b")
# else:
#     print(" b is greater")      
    
# a=13
# b=19 
# if a<=b:
#    print(" teenager")
# else:
#      print("not a teenager")
     
# a=21
# if a%3==0 and a%7==0:
#      print("divisible")
# else:
#      print("not divisible")     
     
# a=48
# if a%2==0:
#      print(" even")
# else:
#      print("odd")          


# citizen="india"
# age=20

# if citizen=="india":
#      if age>=18:
#         print("eligible for vot")
#      else:
#           print("not eligible for vot")  
# else:
#      print("you are not a citizen of india")
     
# student="grade"
# mark =50

# if mark>=50:
#      if mark >=90:
#           print("excellent")
#      else:
#           print("pass")
# else:
#      print("fail")                
# age =60

# if age<5:
#    print(" free ticket")
# elif age>5 and age<12: 
#      print("child ticket")
# elif age>13 and age<59:
#      print("adult ticket")
# else:
#      print("senior citizen")            
     
# age=30
# if age<0:
#     print ("age cannot be negative")
# elif age>90:
#      print("too old to vote")
# elif age<18:
#      print("not eligible to vote")
# elif age>=18:
#      print("eligible for vote")
# else:
#      print("in valied")                     


# for i in range(1,11):
#      print(i)

# for i in range(1,21):
#      if i%2==0:
#         print(i)
        
        
# word="programming"
# for i in (word):
# #      print (i)         
      
# for i in range (1,21,2):
#      print(i)

# for i in range (2,21,2):
#      print(i)


# i=1

# while i<=5:
#     print(i)
#     i+=1
    
# i=1

# while i<=15:
#     print(i)
#     i+=2
    
# i=10
# while i>=1:
#     print(i)
#     i-=1    



# for i in range(1,10):
#     if i==6:
#         continue
#     print(i)
    
# for i in range(-3,5):
#     if i==0:
#         break
#     print(i)
    
# for i in range(1,100):
#         if i==42:
#             break
#         print(i)


# for i in range (1,20,3):
#     if i==20:
#         continue
#     print(i)
    
    
# for i in range(1,50):
#     if i==31:
#         break
#     print(i)
    
    
# email="ancydv2008@gmail.com"
# for i in (email):
#     if i=="@":
#         continue
#     elif i==".":
#         break
#     else:
#          print(i)


# def Greet(name,rollnum):
#     print("Hello",name,rollnum)


# Greet("abishek",2)
# Greet("bob",3)


# def welcome():
#     print("welcome to python programming")
    
# welcome()

# def student_mark(name,mark):
#     print(name,mark)
    
# student_mark("anu",65)
    
    
# def area(length,breadth):
#     result=length*breadth

#     print(result)
    
# area(20,12)

# def calculate_grade(name,mark1,mark2,mark3,mark4,mark5):
#     total=mark1+mark2+mark3+mark4+mark5
#     print(total)
#     if total>=450:
#         grade="A"
#         print(f'{name} your grade is A')
#     elif total>=400:
#         grade="B"
#         print(f'{name} your grade is B')
#     elif total>=300:
#         grade="C"
#         print(f'{name} your grade is C')
#     else:
#         grade="fail"
#         print(f'{name} your grade is fail')
        
# calculate_grade("ashik",99,85,77,60,49)


# a=8

# def details(a,b):
#     print("hello",a)
#     c=a+b
#     print(c)
# details(5,5)

# add,sub,div,mul

# def addition(a,b):
#     c=a+b
#     print(c)
# addition(8,4)

# def subtraction(a,b):
#     c=a-b
#     print(c)
# subtraction(8,4)

# def multiplication(a,b):
#     c=a*b
#     print(c)
# multiplication(8,4)


# def division(a,b):
#     c=a/b
#     print(c)
# division(8,4)    



# def calculation(a,b):
#     c=(a+b)
#     d=(a-b)
#     e=(a*b)
#     f=(a/b)
#     print(c,d,e,f)
    
# calculation(21,20)  

# def student_marks(name,marks):
#     print(name,marks)
# student_marks("anu",92)
# student_marks("ashik",80)    


# def area(length,breadth):
    
#     result = length*breadth
#     print(result)
# area(2,8)

# def cube(num):
#     return num*num*num
# result=cube(5)
# print(result)


# def average(x,y,z):
#     return(x+y+z)/3
# result=average(10,20,30)
# print(result)

# def sum_numbers(n):
#     total=0
#     for i in range(1 , n+1):
#         total= total +i
#     return total 
# result =sum_numbers (10)
# print (result)

# def greetuser(get,a,b):
#     add= a+b
#     get(add)
# def display(v):
# greetuser(display,33,8)

# def greatuser(get,add):
#     name="ancy"
#     get(name)
# def display(name):
#     print("saygoodbye",name)  
# greatuser(display,"goodbye","name")    




# def add(a,b):
#     return a+b
# res1=add(12,2)
# def sub(a,b):
#     return a-b
# res2=sub(12,2)
# def divi(a,b):
#     if b!=0:
#      return a/b
#     else :
#      return " division is not possible by zero" 
# res3=divi(12,0)
# def multi(a,b):
#     return a*b
# res4=multi(12,2)
# print("add=",add(12,2))
# print("sub=",sub(12,2))
# print("divi=",divi(12,0))
# print("multi=",multi(12,2))


# def  vote(age):
#     if age <0:
#         return " invalid age"
#     elif age>90:
#         return "you'r too senoir too vote "
#     elif age>=18:
#         return"eliigible to vote"
#     else :
#         return"not eligible too vote"
# age=int (input("enter your age:"))
# result =vote (age)
# print (result)

# def sum_even_numbers(numbers):
#     total=0
#     for num in numbers:
#         if num%2==0:
#             total=total+num
#     return total
# numbers=[10,13,15,18,20,23]
# result=sum_even_numbers(numbers)
# print("sum of even numbers:",result)




# fruits=["apple","orange","grapes","mango","banana"]
# print(fruits[2])

# fruits[4]="dragon fruit"
# print(fruits)
# fruits.append("ramputan")
# print(fruits)
# fruits.remove("apple")
# print(fruits)

# names=[" abi","annie","ancy","manoj","godwin"]
# print(names)

# print(names[4])
# names[3]="aji"
# print (names)
 
# names.append("ram")
# print(names)
# names.remove("abi")
# print(names)



# fruits=["mango","apple","orange","grapes","pine apple"]
# print(fruits)
# numbers=[1,2,3,4,5,6,7,8,9,0]
# print(numbers[0])
  
# fruits.append("water melon")
# print(fruits)
# fruits.remove("grapes")
# print(fruits)
# print(len(fruits))

# numbers=[1,2,3,4,5,6,7,8,9,0]
# print("maximun:",max(numbers))
# print("minimum:",min(numbers))
# print("sum of numbers:",sum(numbers))

# fav_numbers=(1,2,3,4,5,6)
# print(fav_numbers)
# print(fav_numbers[0])
# print(fav_numbers[1])
# print(fav_numbers[2])
# print(fav_numbers[4])
# print(fav_numbers[5])
# print(len(fav_numbers))


# student_info=("anu",21,"cse","NMCC")
# print(student_info)
# print(student_info[0])
# print(student_info[1])
# print(student_info[2])
# print(student_info[3])
# for detail in student_info:
#  print(detail)


# employee={"name":"priya","age":22,"gender":"female","department":"CSE"}
# print(employee)
# employee["location"]="chennai"
# employee["salary"]=4000
# del employee["department"]

# roll_numbers={11,12,13,14,15}
# print(roll_numbers)
# roll_numbers.add(16)
# roll_numbers.remove(12)
# print(17 in roll_numbers)
# set1={1,8,3,9,5}
# set2={5,6,7,8,9,}
# print("union:",set1|set2)
# print("intersection:",set1&set2)
# print("difference:",set1-set2)



# student_names=["anvika","ziyara","liyara","yazhini.","nila"]
# for name in student_names:     
#     print(name)
    


# numbers=[1,13,23,33,43]
# numbers.append(66)
# print(numbers)
# numbers.remove(23)
# numbers.sort()
# print(numbers)



# numbers=[1,2,3,4,5,6,7,8,9,0]
# print("maximum:",max(numbers))
# print("minimun:",min(numbers))
# print("sum of all numbers:",sum(numbers))

# fruits=("appie","mango","orangr","kiwi","grapes")
# print(fruits)
# print(fruits[0])
# print(fruits[4])
# print(len(fruits))


# numbers=(1,2,3,4,5,6,7,8,9,)
# print(numbers)

# student={"name":"anvika","age":12,"department":"CSE","marks":98}
# for name in student :
#     print (student)


# items={"bag":200,"dress":250,"chappal":300,"schoolbag":450}
# print(items)
# print("hightest_product:",max(items))


# a=(10,20,30,40,50)
# b=(30,40,60,70,25)
# print("union:",a|b)
# print("intersection:",a&b)
# print("difference:",a-b)


# Student_names=["annie","aji","bavana",]
# print(Student_names)
# student_ages=(19,18,17)
# print(student_ages)
# student_marks={"maths":100,"maths":99,"maths":98}
# print(student_marks)
# student_dept=("CSE")
# print(student_dept)


print(" hello world")
