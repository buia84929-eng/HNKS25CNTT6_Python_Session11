# tuple
# students = (1,2,3) 
# print(type(students))

# dictionary
students = {
    "name" : "An",
    "age" : 18
}

#  Hiển thị
# print(students["name"])
# print(students.get("name"))

# Thêm data
students["class"] = "CNTT6"
print(students)

# Update
students["age"] = 19
print(students)

# Delete
age = students.pop("age")
print(students)

del students["age"]
print(students)

