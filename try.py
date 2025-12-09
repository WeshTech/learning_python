try:
    choise = int(input("Please enter the end number "))
except ValueError:
    print("Hey, that is not a Number! ")
    choise = 0

def crack(param):
    print(f"Hello there, here is the parameter: {param}")

crack(choise)