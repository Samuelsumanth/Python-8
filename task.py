Student_Id = int(input("Enter the student Id: "))

Student_name = input("Enter your name: ")

Attendance = int(input("Enter your Attendance: "))

if Attendance >= 75:
    print("OK GOOD ATTENDANCE")

else:
    print("WARNING LOW ATTENDANCE")

response = "yes"
total = 0
scores_entered = 0
score = 0 

while response == "yes":
    score = int(input("Enter the score: "))
    total += score
    scores_entered += 1
    response = input("Do you want to enter another score ? (yes/no): ")

print("Thank You for entering the scores!")

if scores_entered > 0: 
    print("Total score:", total)
    print("Number of scores entered:", scores_entered)
    average = total / scores_entered
    print("Average score:", average)

    
    if score >= 85:
        print("Grade A")
    elif score >= 70 and score <= 84:
        print("Grade B")
    elif score >= 50 and score <= 69:
        print("Grade C")
    else: 
        print("Fail")

    if Attendance >= 75 and score >= 85:
        print("You will receive an award")
else:
    print("No scores were entered.") 