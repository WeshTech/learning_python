fnumber = input("What is the first number? ")
snum = input("What is the second number? ")

if fnumber > snum:
    print("The first number is larger!!")
elif snum > fnumber:
    print("The second number is larger")
else:
    print ("The numbers are the same")

score = int(input("What is you grade? "))

if score > 80 and score < 100:
    print("You have scored and A")
elif score > 70 and score < 80:
    print("You have scored a B")
elif score > 60 and score < 70:
    print("You have scored a C")
elif score > 50 and score < 60:
    print ("You have scored a D")
elif score > 99:
    print("Your grade is invalid...")
else:
    print("You have Failed...")