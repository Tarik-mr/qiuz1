# Author: ChatGPT
# Description: A simple quiz program that greets the user, asks 3 questions, and shows the final score.

# Greeting
name = input("What is your name? ")
print(f"Welcome, {name}! Let's start the quiz.\n")

score = 0

# Question 1 (Python basics)
print("Question 1: What keyword is used to define a function in Python?")
answer1 = input("Your answer: ").strip().lower()

# Accept "def"
if answer1 == "def":
    print("Correct!\n")
    score += 1
else:
    print("Incorrect. The correct answer is 'def'.\n")

# Question 2 (Silly fact)
print("Question 2: How many legs does a spider have?")
answer2 = input("Your answer: ").strip()

# Accept "8" or "eight"
if answer2 == "8" or answer2.lower() == "eight":
    print("Correct!\n")
    score += 1
else:
    print("Incorrect. The correct answer is 8.\n")

# Question 3 (General knowledge)
print("Question 3: What is the capital of France?")
answer3 = input("Your answer: ").strip().lower()

# Accept "paris"
if answer3 == "paris":
    print("Correct!\n")
    score += 1
else:
    print("Incorrect. The correct answer is Paris.\n")

# Final message
print(f"{name}, your final score is {score} out of 3.")