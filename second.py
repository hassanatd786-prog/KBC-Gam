# a = input( "enter your name: " )
# print("my name is " , a)

# b = input("enter your age: ")
# print("my age is " , b)    

# # c = input("enter your city: ")
# print("my city is " , c)

# x = input("enter first number: ")
# y = input("enter second number: ")  
# x1 = int(x)
# y1 = int(y)
# print("the sum is " , x1 + y1)

print("================================")
print("   KAUN BANEGA CROREPATI (KBC)  ")
print("================================")

name = input("Enter your name: ")
print("Welcome", name)

age = input("Enter your age: ")
print("Your age is", age)

print("\nLet's Start the Game!")
print("----------------------")

money = 0

# Question 1
print("\nQuestion 1 for Rs.1000")
print("What is the capital of Pakistan?")
print("1. Karachi")
print("2. Islamabad")
print("3. Lahore")
print("4. Peshawar")

answer = input("Enter your answer (1-4): ")

if answer == "2":
    print("Correct Answer!")
    money = 1000
else:
    print("Wrong Answer!")
    print("Game Over")
    exit()

# Question 2
print("\nQuestion 2 for Rs.5000")
print("Which language is used in Python programming?")
print("1. Python")
print("2. HTML")
print("3. CSS")
print("4. SQL")

answer = input("Enter your answer (1-4): ")

if answer == "1":
    print("Correct Answer!")
    money = 5000
else:
    print("Wrong Answer!")
    print("You won Rs.", money)
    exit()

# Question 3
print("\nQuestion 3 for Rs.10000")
print("How many days are there in a week?")
print("1. 5")
print("2. 6")
print("3. 7")
print("4. 8")

answer = input("Enter your answer (1-4): ")

if answer == "3":
    print("Correct Answer!")
    money = 10000
else:
    print("Wrong Answer!")
    print("You won Rs.", money)
    exit()

# Question 4
print("\nQuestion 4 for Rs.50000")
print("Who is the founder of Microsoft?")
print("1. Elon Musk")
print("2. Mark Zuckerberg")
print("3. Bill Gates")
print("4. Steve Jobs")

answer = input("Enter your answer (1-4): ")

if answer == "3":
    print("Correct Answer!")
    money = 50000
else:
    print("Wrong Answer!")
    print("You won Rs.", money)
    exit()

# Question 5
print("\nQuestion 5 for Rs.100000")
print("What is 10 x 10 ?")
print("1. 50")
print("2. 100")
print("3. 110")
print("4. 120")

answer = input("Enter your answer (1-4): ")

if answer == "2":
    print("Correct Answer!")
    money = 100000
else:
    print("Wrong Answer!")
    print("You won Rs.", money)
    exit()

print("\nCongratulations", name)
print("You are the KBC Winner!")
print("Total Money Won: Rs.", money)