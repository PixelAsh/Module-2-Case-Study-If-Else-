#Student Name: Ashton Sizemore
#FileName: module2casestudy
#Description: Will test student names and GPAs and let the user know if they made the Dean's List or the Honor Roll

while True:
    lastname = input("Write your last name: ")
    if lastname == "ZZZ":
        continue
    else:
        break
firstname = input("Write your first name: ")
while True:
    GPAfloat = float(input("Enter your GPA: "))
    if GPAfloat >= 3.5:
        print("Congrats! You have made the Dean's List!")
        break
    elif GPAfloat >= 3.25:
        print("Congrats! You made the Honor Roll")
        break
    elif GPAfloat < 3.25:
        print("Oof, sorry bud")
        break