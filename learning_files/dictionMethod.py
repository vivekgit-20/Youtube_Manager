student={
    "name":"vivek",
    "subjects": {
        "phy":97,"chem":9,
        "math":95
        }
}
# print(student.keys())#Prints the  keys of dictionary
# print(len(student))
# # prints the total number of keys
# pairs=student.items() 
# print(pairs)
# print(student.values())
# print(student.get("subjects"))

student.update({"city": "delhi ,pune"})
print(student)