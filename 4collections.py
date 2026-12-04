## lists, dictionaries, tuples, sets

## lists are mutable
# my_list = [80, 92, 73, 100, 6]
# print(my_list)
# print(my_list[0])

# ##slice
# print(my_list[0:2]
# my_list.append(85)
# my_list.extend([90, 95])
# my_list.sort()
# my_list.pop(2)
# print(my_list)


# ## Tuples are immutable
# location = (12.9716, 77.5946)
# red = (255, 0, 0)
# print(location[0])     # 12.9716
# print(red[1])          # 0

# Dictionaries are mutable
# student = {
#     "name": "Ranganath",
#     "age": 25,
#     "city": "Bengaluru"
# }
# # print(student["name"])         # Ranganath
# student["age"] = 26
# student["course"] = "Python for AI"
# # print(student)
# # print(student.get("email", "Not provided"))
# # print(student["course"])


# # loop through dictionary
# for key, value in student.items():
#     print(f"{key}: {value}")


# sets are mutable and unordered
# tags = {"python", "ai", "python", "ml"}
# print(tags)
# print("python" in tags)  # True

# tags.add("data science")
# print(tags)
# tags.discard("ml")
# print(tags)


zoo = ["lion", "tiger", "bear", "elephant", "giraffe"]
zoo.pop(3)
zoo.append("zebra")
zoo.pop(0)
print(zoo)
print(zoo[0:3])