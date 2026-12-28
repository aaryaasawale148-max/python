student = {
    "name": "Rahul",
    "age": 20,
    "city": "Pune"
}
print("Original Dictionary:", student)

student["marks"] = 85
print("After Adding:", student)

student["age"] = 21
print("After Updating:", student)

student.pop("city")
print("After Removing:", student)

print("Student Name:", student["name"])

print("Length:", len(student))
