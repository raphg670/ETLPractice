"""
# Greeting Name
name= input("What is your name?")
print(f"Hello {name}! I hope you are doing well today!")

# Two numbers into a sum
firstn=int(input("Enter your first number: "))
secondn=int(input("Enter your second number: "))

print(firstn+secondn)

#Odd or even
num= int(input("Input a number: "))
def oddoreven(num):
    if num % 2==0:
        return f"{num} is even"
    if num % 2==1:
        return f"{num} is odd"

print(oddoreven(num))

num= int(input("enter a number: "))
def mtable(num):
    for i in range(1, 11):
        print(f"{num} x {i} = {i * num}")
    
mtable(num)

# Guessing game
import random
guess= int(input("guess the number: "))
def guessgame(guess):
    secret=random.randint(1,10)
    while guess!=secret:    
        if guess>secret:
            print("too high")
        elif guess<secret:
            print('too low')
        guess=int(input("Try again: "))
    return "congrats"
    
print(guessgame(guess))

import statistics as st
number= []
for i in range(5):
    num= int(input('Enter a number: '))
    number.append(num)

print(min(number))
print(max(number))
print(st.mean(number))

# create a new list including only user inputs of words less than 4 letters
list=[]
for i in range(5):
    word=(str(input('Enter a string: ')))
    if len(word)<4:
        list.append(word)

print(list)

sentence= input('Enter a sentence: ')
total= sentence.count('a')+sentence.count('e')+sentence.count('i')+sentence.count('o')+sentence.count('u')

print(total)

total=[]
while True:
    response= input('Enter a name: ')
    if response == 'stop':
        break
    total.append(response)
    print(len(total))

print(total)

info={}
for i in range(3):
    name=input("Give me a name: ")
    age=int(input("What is their age: "))  
    info[name]=age

for name in info:
    print(f"{name} is {info[name]} years old")

menu={}
for i in range(3):
    food= input("Name of food: ")
    price=int(input("How much is it: "))
    menu[food]=price

for food in menu:
    print(f"{food} costs ${menu[food]}")

total=0
for food in menu:
    menu[food]=+total

import statistics as st
transcript= {}
for i in range(4):
    subject=input("What is the subject? ")
    score= int(input("What was your score? "))
   transcript[subject]=score


menu={"pizza": 5, "hotdog": 2, "fried chicken": 4}
menu['soda']=2

for food in menu:
    print('food:', food, '\nprice:', menu[food])

total=0
for food in menu:
    total= total+ menu[food]
    if menu[food]<3:


print(total)

cheap=[]
if menu[food]<3:
    cheap=cheap + 
"""
friends= {'Carson':21,
          'Jaehoon': 22,
          'James':20}

friends['Raph']=21
"""
plus21=0
for friend in friends:
          if friends[friend]>=21:
                plus21=plus21+ 1
print(plus21)
"""
oldest=0
for friend in friends:
        if friends[friend]>oldest:
                oldest= friends[friend]

print(f"print {friend} is the oldest at {friends[friend]}")
        





