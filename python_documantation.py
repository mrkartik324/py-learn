#use print('' and "" works fine but use "" for mor pricison and accuracy) function for print the statement in console

print("hello world")
print('hello world')


# python is dynamicly type language means we not need to specify the data_type to variable
#variable means addrees that contain some vlaue we named that address that name is called as variable or simply say that variable store values at some address
# assinged variable also called as bound variable  

message = "hello kartik"
print(message)

#Rules for nameing convection for variable 
#1) we can use any letter,numbers and underscore but not space and keywords_of_python
#2) name dose not start with number its okay to start with underscore

#***** data_types in python ******

#=============================||
#       ||1)Strings           ||
#=============================||

#strings have two types

#                           1.single_quated ' '
string = 'hello single_quated'
print('hello "kartik"')
#print('hello 'kartik'')--> This is give error but double_quated in single_quated works fine vice-versa

#                           2.double_quated " "
string1 = "hello double_quated"
print("hello 'kartik'")
#print("hello "kartik"") --> This gives error

#some methods for strings
#'kartik' is diffrent from 'kartik '  becuase 'kartik ' have one space at last called as whitesapce striping
name = " kartik "
url = "https://kartik.com"
file= "hemu.txt"
print(name.title()) #This method convert all first letters to capital
print(name.upper()) #This method convert all charcter to uppercase
print(name.lower()) #This method convert all charcter to lowercase
print(name.rstrip()) #This method remove whitespace after the right side end if any
print(name.lstrip()) #This method remove whitespace before the latter or left side at starting if any
print(name.strip()) #This methos remove whitespace both side if any
print(url.removeprefix('https://')) #remove https://
print(file.removesuffix('.txt')) #remove .txt

#'kartik' is diffrent from 'kartik '  becuase 'kartik ' have one space at last called as whitesapce striping
#string interpolation for variable,using f-string called as format string
print(f"hello my love {name}")

#\n(newline charcter) and \t(tab charcter)
print("hello\nkartik\nmy love") #use \n for start the newline
print("hello\tkartik\tmy_love") #use \t for space in strings


#==========================||
#      2) numbers          ||
#==========================||

#numbers have 2 types

# 1.Integers (whole numbers ex.5)
# 2.Floats (having decimal points ex.5.55)

#opration on numbers
#(+)-->addition  (-)-->substraction (*)-->multipication (/)-->divide (**)-->expotional ex.5**2=25
#(//)--> use for give output in integet give floor vlaue (&)-->and (|)--> or (^)-->xor (==,!=,<=,>=)-->equlity and unequlity oprator (is)--> is check that objects of sides is match or not
#In devide we always gets float results and any float and int opration we always get float results

# _ is ignored in numbers we write if we want ex.14_0000_55
count=500_00_0
print(count) # Double __ gives error

#const is not avilable in python thats why we use named convection all const values written in full uppercase ex.name

#multiple assignment works on python 
x,y,z = 5,10,20
print(f"x={x},y={y},z={z}")


#=======================||
#         Lists         ||
#=======================||

#List in python is ordered colloction of data same as array in c or c++ start from 0th index
#List also have spical index -1,-2,-3 ..... more , -1(last element of list), -2(second last), -3(third last)
#duplicates values allows in the list like arrays
names = ["kartik","hardik","shraddha","deepa"]
print(f"{names[0]} is sibling of {names[2]}")

print(names[1].upper())
print(names) #--> this print the wall list with structure

names[1] = "kartik"

# ;list is dynamic , we can add the elements dynamicly at the run-times

names.append("misti")
print(names) #--> we get misti in list at last 

#we can insert at any specific location if we want using insert() function
names.insert(1,"maitry")
print(names) #--> we get second place occupy by maitry and all the element after that digit shift to right

#Removing the elements from the list
#method 1. del statement

del names[0]
print(names)

#method 2. pop(), remove last element if position is not given
names.pop()
print(names)
names.pop(1)
print(names)

#method 3. remove(),it's used for removed by value not position
names.remove("deepa")
print(names)

names.append("kartik")
names.append("hardik")
names.append("deepa")

#Organizing the list
print("orignal list")
print(names)

#1.sort , this permnetly change the list
print("sorted list")
names.sort()
print(names)

print("reversed sorted list")
names.sort(reverse=True)
print(names)
#print(sort(names)) #--> this gives error

#2.sorted() , its only show sorted list but dosnt change actual list

print("orignal list")
print(names)

#names.sorted() --> this gives error
print("sorted list")
print(sorted(names))

#3.reverse() , to reverse the list
names.reverse()
print(names)
#print(names.reverse())

#4.len() , to find the length of list
print(len(names))


#************************
#**     for loop       **   
#************************

for name in names:
    print(f"{name} is here")
    
    print("hello") #-->also body of loop becuase of indetention
#indetention is importnt is python body of loop always start from the belove the variable start , (:) is use to tell the interpreter that is start of body of loop
#intended line after the for loop consider as body you dont wana add in loop thaen remove indetention

#range(), --> its give range from start to end-1
sqs = []
first = list(range(6)) #--> print 0 to 5
second = list(range(1,6)) #--> print 1 to 5
third = list(range(1,10,2)) #--> this add 2 in all number upto 9 

for value in first:
    sqs.append(value**2)

print(first)    
print(sqs)


print(second)
   
print(third)

#simple stats on list

print(min(sqs))
print(max(sqs))
print(sum(sqs))

#list comprehensions , write arthmetic and for loop in same line

sqss = [value**2 for value in range(1,6)]
print(sqss)

# slicing the list

print("orignal list")
print(names)

print(names[0:3])
print(names[1:3])
print(names[:3])
print(names[2:])
print(names[-2:])
print(names[:-2])

#coping whole list using slicing

siblings = names[:]
print(siblings)

# siblings = names, --> this make both objects same then any chage in any list reflects both same too same

#list is mutable(means data can be change)
#tuple,--> is immutable(data dosnt change) same as list only use braket insted of squres braket
tuple = (1,) # write coma after the data that heps to recognise as tuples
namest = ("kartik","hardik")
print(namest)
print(namest[0])

#namest[0] = "you" --> gives error

#we dosnt change data of tuples but if we re assing the whole tuple than data is change

print("orignal namest")
print(namest)

namest = ("shraddha","deepa")
print("modified namest")
print(namest)




