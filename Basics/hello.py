print("Hello world")


# variables : variables are used to store data in a program 

# datatypes : python has following types of datatypes 

name = "Sagar" # string
age = 25     # integer 
height = 5.9 # float
complex = 2 + 5j #complex number
is_logged_in = True # boolean
is_on_subscription = False #boolen

papers = ["Networking","Complier Desing","Cloud computing",24,age,[1,2,3]] # list

hobbies = ("Reading","Travelling","Coding") # tuple

user = {
    "name" : "Sagar",
    "RollNO" : 2211138,
    "course" : "B.Tech",
    "branch" : "IT"
} # dictionary


my_set = {1,2,3,4,5,5,5,5} # set

print("Name : " + name)
print(f"Age : {age} ")
print(f"Height : {height} ")
print("User",user)
print("Papers :",papers)
print("Hobbies :",hobbies)
print("Complex Number :",complex)
print("Set :",my_set)
print("Is Logged In :",is_logged_in)
print("Is On Subscription :",is_on_subscription)


if age > 18:
    print("You can get ticket")
else:
    print("You cannot get ticket")    


for i in name:
    print(i)


print("Numbers from 0 to 4")
for x in range(5):
    print(x)


while age < 30:
    print("Your age is less than 30")
    age += 1    

def greet_user(username):
    print(f"Hello {username}, welcome to Python programming!")  

greet_user(name)        


def sum(number1,number2):
    return number1 + number2


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print(f"The sum of {num1} and {num2} is {sum(num1,num2)}")