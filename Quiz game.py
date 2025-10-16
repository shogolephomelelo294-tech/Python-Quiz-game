score = 0
num = input("Would you like to play a quiz game? Y/")
if num == "Y":
    print("Great, let's play then.")
else:
    print("Okay buddy.")
    quit()

num2 = input("What is the capital city of Limpopo? ")
if num2 == "polokwane" or num2 == "Polokwane":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

num3 = input("What does FNB stands for? ")
if num3 == "first national bank" or num3 == "First National Bank":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

num4 = input("What does GMO stands for? ")
if num4 == "genetically modified organism" or num4 == "Genetically Modified Organism":
    print("Correct")
    score += 1
else:
    print("Incorrect!")

num5 = input("Who is the founder of Facebook? ")
if num5 == "mark zuckerberg" or num5 == "Mark Zuckerberg":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

num6 = input("What does API stands for? ")
if num6 == "application programming interface" or num6 == "Application Programming Interface":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

num7 = input("Where will World Cup 2026 be hosted? ")
if num7 == "usa" or num7 == "USA":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

num8 = input("What is the currency of South Africa? ")
if num8 == "zar" or num8 == "ZAR" or num8 == "rand" or num8 == "Rand":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

print(f"Your score is: {score}")
