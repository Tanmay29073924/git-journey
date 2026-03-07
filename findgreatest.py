marks_db={"tanmay": 90, "aniket": 85, "pratik": 92, "shivam": 88}
greatest_mark=0
for name,marks in marks_db.items():
    if marks>greatest_mark:
        greatest_mark=marks
        greatest_name=name
print("The student with the greatest marks is: ",greatest_name," with marks: ",greatest_mark)
 