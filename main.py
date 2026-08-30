# Write a program to demopstrate exeption handling.
try:
    a=int(input("Enter a number: "))
except ValueError:
    print("Enter a number only")
else:
    print("Entered number: ",a)
finally:
    print("I don't care")