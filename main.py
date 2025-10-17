gradeList = []

def FormValid(quest,expected):
    questReturn = input(quest)
    if expected == "num":
        if int(questReturn):
            return int(questReturn)
        else:
            print("error! has to be a number")
            return FormValid(quest,expected)
    
    if expected == "num5":
        if int(questReturn):
            if int(questReturn) >= 5:
                return int(questReturn)
            else:
                print("has to be more than 5")
                return FormValid(quest,expected)
        else:
            print("error! has to be a number")
            return FormValid(quest,expected)

    if expected == "gpa":
        if float(questReturn) and float(questReturn) >= 0 and float(questReturn) <= 4:
            return float(questReturn)
        else:
            print("error! has to be between 0 and 4")
            return FormValid(quest,expected)

print("welcome to a very correct very cool very verbose gpa calc gng")
numOfClasses = FormValid("How Many classes do you have? (has to be more than 4) ", "num5")

for i in range(1, numOfClasses+1):
    gradeList.append(FormValid(f"What grade did you get in class {i}? ","gpa"))

gpa = sum(gradeList)/len(gradeList)

print(f"You have a {gpa} GPA!")

if len(gradeList) >= 2:
    semseter = FormValid("Which semseter would you like to see? 1 or 2 ", "num")
    semsterOne = sum(gradeList[:round(len(gradeList)/2)])/len(gradeList[:round(len(gradeList)/2)])
    if semseter == 1:
        print(f"Your First semster GPA is {semsterOne}")
    else:
        semsterTwo = sum(gradeList[round(len(gradeList)/2):])/len(gradeList[round(len(gradeList)/2):])
        print(f"Your second semster GPA is {semsterTwo}")

desiredGPA = FormValid("What is your desired GPA? ", "gpa")
amountHelped = 0

if gpa >= desiredGPA:
    print("You already met your goal!")

for i in range(len(gradeList)):
    print(f"If you improved your grade in class {i+1} to a 4.0 your gpa would be {gpa+((4.0 - gradeList[i])/len(gradeList))}")
    if gpa+((4.0 - gradeList[i])/len(gradeList)) >= desiredGPA:
        amountHelped +=1 
        print("This would have you meet your goal")
if amountHelped == 0:
    print("your gpa is cooked... lol")
if amountHelped >= 2:
    print("you have many options to get your gpa up!")