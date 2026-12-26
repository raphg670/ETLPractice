# Print and Variables Practive
"""
address= "datawithbaraa.com"
print("info@"+ address, 
      "\nsupport"+ address,
      "\nwww."+ address
      )

# Input
name= input("Enter your Name:")
country='Germany'
print(name, "comes from", country)


#Data Types
a=10 #int
b=3.15 #float
c="Hello" #str
d=['Hi',2,True, 5, 'Bot']#str
e="1234" #str
f= True
g= False
h= None
print(type(d[2]))

# Capitalizes the first letter of a string
x=input("type something lowercase:")
def firstcapital(x):
    return x[0].upper()+x[1:]

print(firstcapital(x))

#reverses a string
x='cat'
def reverse(x):
    beginning=x[0]
    end= x[::-1]
    if beginning>end:
        return end
    elif beginning<end:
        return beginning

print(reverse(x))


text='hi'
number=10

print(len(text))
number.bit_count()

#Functions Practice
age= 15
height= 5.8
name= 'Raph'
student= True
empty= None

print(age, 'is a', type(age), 'that is', len(str(age)), 'characters long.')
print(height, 'is a', type(height), 'that is', len(str(height)), 'characters long.')
print(name, 'is a', type(name), 'that is', len(name), 'characters long.')
print(student, 'is a', type(student), 'that is', len(str(student)), 'characters long.')
print(empty, 'is a', type(empty), 'that is', len(str(empty)), 'characters long.')


# Types
name='Baraa'
print(type(name))

age=24
print(type(age))
print("Your age is:", age)


#Math
password='123a'

"""
# Passworkd project
print('Password should:\n\t- have at least 8 characters\n\t- have 4 numbers\n\t- Have a capital letter\n\t- Have a special character')
x=input('Enter your password:')
def password(x):
    if len(x)<8:
        return ("Your Password is less than 8 characters")
    number=0
    for char in x:
        if char.isdigit():
            number+=1
    if number<4:
        return ("Your password does not have 4 numbers")
    letter=0
    for let in x:
        if let.isupper():
            letter+=1
    if letter<1:
        return ("Your password does not have a capital letter")
    special=0
    for char in x:
        if char=='!':
            special+=1
        elif char=='#':
            special+=1
    if special<1:
        return ("Your passsword does not have a special character")

    return("Password confirmed")

print(password(x))
"""
# Math
text="
Python is easy to learn.
Python is powerful.
Many people love python.
"
lowertext= text.lower()
print(lowertext.count("python"))

# Transformations
price='1234,56'
print(price.replace(",","."))

#Python Challenge
number='+49 (176) 123-4567'
print(number.replace('+','').replace('(','').replace(')', '').replace('-', '').replace(' ', ''))


# Concatenating strings

first_name= 'Michael'
last_name='Scott'
full_name=first_name+' '+last_name
print(full_name)

def full_name(x, y):

name= 'Raph'
age=21
is_student=False
print("My name is "+ str(name) + ", I am "+str(age)+" years old, and student status is " + str(is_student) + ".")
print(f"My name is {name}, I am {age} years old, and student status is {is_student}.")

print(f"2+3={2+3}")
print(f"{{This is me}}")

def reversestr(x):
    return x[-1::-1]

print(reversestr("fat cat"))


"968-Maria, ( D@t@ Engineer );; 27y. ""
"""