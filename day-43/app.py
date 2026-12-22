# core data structure

# demoList = [80,90,72]
# print(demoList,type(demoList))

# point = (3,5)
# print(point,type(point))

# studentCard = {
#     "name" : "Kanhaji",
#     "age" : 18
# }

# print(studentCard,type(studentCard))

# tags = {"python", "js","ai","python"}
# print(tags,type(tags))

# iteration and comprehensions

# scores = [80,95,72] #in js we call array, in python we have list and array separatly



# passed = [score for score in scores if score >= 80]

# for score in enumerate(scores):
    # if(score>=80):
    # print(score)

# print(passed)

# enumerate it works when we need each items position

# newScores = list(enumerate(scores))
# print(newScores)


# names = ["Alice", "Bob", "Charlie"]
# scores = [85, 92, 78]

# for name, score in zip(names, scores):
#     print(f"{name}: {score}")

# Output:
# Alice: 85
# Bob: 92
# Charlie: 78



students =[
    {"name":"kanhaji","score":100},
    {"name":"kuchu","score":50}
]

# def helperfunc(students):
#     return students["score"]

# def orderByFunc(students):
#     return sorted(students,key=helperfunc,reverse=True)

# print(orderByFunc(students))


ranked = sorted(students,key=lambda student:student["score"], reverse=True)

print(ranked)