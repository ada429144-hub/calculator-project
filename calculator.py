
def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if  b == 0:
        return "cannot be divided by Zero"
running = True
while running:
             print("Welcome to the calculator app")
             print("1) Add")
             print("2) Subtract")
             print("3) Multiply")
             print("4) Divide")
             try:
                calculate = input("What calculation do you want to enter?")
                number1 = float(input("Enter your first number? "))
                number2 = float(input("Enter your second number?"))
             except:
              print("Please enter a valid number")    
             if calculate == "1":
                   result =(add(number1,number2))
                   print(result)
                   with open("history.txt", "a") as file:
                        file.write(f"add{number1} + {number2} = {result}\n")
             elif calculate == "2":
                  result=(subtract(number1,number2))
                  print(result)
                  with open("history.txt", "a") as file:
                        file.write(f"subtract{number1} - {number2} = {result}\n")

             elif calculate == "3":
                  print(multiply(number1, number2))
                  with open("history.txt", "a") as file:
                        file.write(f"multiply{number1} * {number2} = {result}\n")
             elif calculate == "4":
                  if number2 == 0:
                       result =("Cannot divide by zero")
                       print(result)
                  else:
                       result= (number1/number2) 
                       print(result)
                  with open("history.txt", "a") as file:
                        file.write(f"divide{number1} / {number2} = {result}\n")     
             else:
                  print("Invalid calculation")


             repeat = input("Do you want to repeat any calculation? 'yes' or 'no' ")
             if repeat != "yes":
                  running = False
                  
    
     
            



