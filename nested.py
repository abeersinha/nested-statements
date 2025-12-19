a = input("enter if you have a medical cause yes or no: ")
b = int(input("enter your attendance: "))
if a == "yes":
    print("you are allowed to sit in the exam")
else:
    if b >= 75:
        print("you are allowed to sit in the exam")
    else:
        print("you are not allowed to sit in the exam")
        