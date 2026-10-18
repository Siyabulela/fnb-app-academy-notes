name = input("Please enter your name: ")
subject_one = float(input("Please enter your marks for subject one: "))
subject_two = float(input("Please enter your marks for subject two: "))
subject_three = float(input("Please enter your marks for subject three: "))

average = (subject_one + subject_two + subject_three) / 3
grade = None
status = "Pass"
comments = ""

if average >= 80:
     grade = "A"
elif average >= 70 and average <= 79:
     grade = "B"
elif average >= 60 and average <= 69:
     grade = "C"
elif average >= 50 and average <= 59:
     grade = "D"
else:
    grade = "F"
    status = "Fail"

if subject_one < 40 or subject_two < 40 or subject_three < 40:
    comments = "needs intervention"

print("--------------")
print(f"School  Report for {name}")
print(f"Subject 1 marks: {subject_one}")
print(f"Subject 2 marks: {subject_two}")
print(f"Subject 3 marks: {subject_three}")
print(f"Average Got: {average}")
print(f"Grade Got: {grade}")
print(f"Status Got: {status}")

if len(comments) > 0:
     print(f"Comments: {comments}")

