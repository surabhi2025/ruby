student_record = {
    "Surabhi":"Mathematics",
    "Alex": "Science",
    "Emma":"English",
    "Noah":"History",
    "Sophia":"Biology", 
    "Mia":"Art"

}

print("Surabhi's subject :", student_record.get("Surabhi"))
print("Mia's subject :", student_record.get("Mia"))

student_record["John"] = "Geography"
student_record["Alex"] = "Math"

student_record.pop("Emma")

print("Number of students:", len(student_record))


for name, subject in student_record.items():
    print(name, subject)