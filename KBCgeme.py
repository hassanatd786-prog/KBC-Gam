print (" thanks for playing this game. Firstly fill the form.  when you play this game you will earn money , when you answer 1 question you will earn 1$.")

name = input("Enter your name: ")
print("Welcome", name)

b = input("Enter your age: ")
print("My age is", b)

print("Finally you enter the game")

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

#  Question 2
print("\n Question 2 for 10000")
print("which language is used in python programming?")
print("1. Python")
print("2. HTML")
print("3. CSS")
print("4. js")

answer = input("Enter your answer (1-4): ")

if answer == "1":
    print("correct Answer")
    money = 10000
else:
     print("Wrong Answer")
     print("Game over")
     exit()


    # Question 3
print("\n Question 3 for 30000")    
print("who is the founder of Microsoft")
print("1. Elon Musk")
print("2. Bill Gates ")
print("3. steve jobs")
print("4. Newton")

answer =input("enter your answer (1-4):")

if answer == "2":
    print("correct Answer")
    money = 30000
else:
    print ("Wrong Answer")
    print("Gam Over")
    exit()

print("\n congratulations", name )
print("you are KBC WINNER!")
print("total money won: Rs.", money)    