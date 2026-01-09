print('Hello guys')

#print on same line
print('good',end='')         #good morning
print('morning')

print('good',end=',')        #good,morning
print('morning')

#types of keyword
import keyword
print(keyword.kwlist)

#string basic
name ='tom'
print(name)                     # tom
print(type(name))               # class<'str'>

#concatenation
x= 'hi'
y='guys' 
print(x + y)                    #higuys

#getting input 
name = input()                  #ram
print("Hi,",name)               #Hi ram

idno = int(input("enterr your id.no:"))   #enterr your id.no:45
print("Your id number is " , idno)        #Your id number is 45

user = str(input("Enter your name :"))     #Enter your name : haru
print("Welcome,",user)                     #Welcome,haru

salary = float(input("enter your 1 day salary:"))
attendance =int(input("how many days are you worked:"))
print("your total montnly salary is ",salary*attendance)

#split function
n1,n2,n3=(input('Enter any 3 names :').split( ))
print(n1)
print(n2)
print(n3)

#square root
num=int(input("Enter any number:"))
square=num*num
print("square root of the given number ",num ,"is :",square)

#other method for square root
num1=int(input("Enter any number:"))
square=num1**0.5
print("square root of the given number ",num1 ,"is :",square)

#cube root
num2=int(input("Enter any number:"))
cube=num2**3
print("cube root of the given number ",num2 ,"is :",cube)

#area of triangle
base = float(input("Enter base of the triangle:"))
height = float(input("Enter height of the triangle:"))
area =0.5*base*height
print( "area of the triangle is:", area)           

#string functions
     #strip()
word ="     EveryDay is a gOod dAy!!   "
print(word.strip())

     #upper()
word ="EveryDay is a gOod dAy!!"
print(word.upper())
     
     #lower()
word ="EveryDay is a gOod dAy!!"
print(word.lower())
     
     #capitalize()
word ="everyDay is a gOod dAy!!"
print(word.capitalize())

     #title()
word ="EveryDay is a gOod dAy!!"
print(word.title())
     
     #center()
word ="EveryDay is a gOod dAy!!"
print(word.center(30))


#for loop 
for x in "hello":
    print(x)

# slicing 
word1 ="hello guys"
print(word1[0:9])
print(word1[::-1])
print(word1[0:])
print(word1[3:8])
print(word1[-1])
print(word1[0])
print(word1[:3])



s= "Life is good "
print("Life" in s)             
print(" hello" in s)
print(s.count('o'))
print(s.endswith('d'))
print(s.endswith('e'))
print(s.startswith('e'))
print(s.startswith('L'))
print(s.find("g"))
print(s.find("y"))
print(s.replace('o','d'))
print(word,s)
print(word + s)

#string formatting

print('{} and {} are frnds'.format('ram', 'tom'))
print("{0} and {1} are frnds".format('ram','tom'))
print("{1} and {0} are frnds".format('ram','tom'))



#keyword arguments

print('{a},{b},{c}'.format(a='bun',b='butter',c='jam'))
vessel=4
price1 = 80
price2 = 70
order ="your total vessel is {} for plate price is {}, for bowl price is {} total amount is {} " 
print(order.format(vessel, price1, price2, price1+price2))


import calendar
year=int(input("enter the year:"))
month=int(input("enter the month:"))

print(calendar.month(year,month))

#even or odd

a =int(input('enter the number:'))
if(num%2==0):
    print("the given number you entered is even")
else:
    print("the given number you entered is odd")

#biggest number among 3

g =int(input('enter the number1:'))
h =int(input('enter the number2:'))
i =int(input('enter the number3:'))

if(g>h and g>i):
    print("g is greater among three number")
if(h>g and h>i):
    print("h is greater among three number")
if(i>g and i>h):
    print("i is greater among three number")

#eligible for voting or not
v =int(input('enter your age:'))
if(v>=18):
    print("You are eligible")
else:
    print("You are not eligible")

#guess the number
f =int(input('Guess a number:'))
if(f>15 and f<20) :
    print("Your guess is correct")
else:
    print("Your guess is incorrect")

#pass or fail based on regno
regno=int(input("Enter your register no:"))
if regno in [2,20,50,49,37]:
    print("pass")
else:
    print("fail")



