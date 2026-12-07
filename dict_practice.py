student = {
    'name': "kimminju",
    'age': 15,
    'sex': "male",
}
print(student)
print("my name is " + student['name'])
print("I am " + str(student['age']) + " years old.")
print("I am " + student['sex'] + ".")
student["age"] = 14
print("I am " + str(student['age']) + " years old.")
student['country'] = "Korea"
print(student)
print("I am from " + student['country'] + ".")