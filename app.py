# print("hii kanhaji , how are you!")


# variable & basic types

#name = "Kanhaji" # string
#age = 25 # int
#height = 6.2 #float
#is_learning = True # boolean

#print(type(is_learning))

#basic operations

# print(2**3)

# js - Math.floor()

# string

# first_name = "kanhaji"
# age =18
# js- `` ""+""
# print(f"{first_name}, how are you, does you age is {age}")

# message = "hello,    "

# js - message.length
# print(message.strip())
# print(len(message.strip()))


# txt = "Kaise Ho Kanhaji"
# print(txt)

# js = txt.toLowerCase()

# print(txt.lower())

# print(txt.replace("Kaise Ho","How are you"))


# age = int(input("what you age !"))
# print(type(age),age)

# in js we if , else if , else.
# in python we have if elif else

# temp = 9

# if(temp >=25 and temp <=100):
    # print("you are allow")
# elif (temp<18 and temp>=5):
    # print("underage")
# else :
    # print("invalid age")


# in js we have array -> [1,23,4.5,"string"]

# simiarly in python we have "list" -> [] 

listOfLang = ["python", "js",18,18.1]

# print(listOfLang,type(listOfLang))

# in js -> for(let i=0;i<arr.length;i++)

# for l in listOfLang:
    # print(l,type(l))

# for table in range(1,11):
    # print(10," * ",table," = ",table*10)

#while loop

#js version
# let i=0
# while(i<=10){
#     console.log(i)
#     i++
# }

# py version
# count = 0
# while (count<3) : 
#     print(count)
#     count+=1

#dictionaires.  more or less similar like objects in js 

# person = {
#     "name" : "kanhaji"
# }

# print(person["name"])
# print(person.get("name"))

#functions

# in js version

# function sikhRaheHai(){

# }

# sikhRaheHai()

# in python version

# def sikhRaheHai(a):
#     return f"hello {a} ";


# print(sikhRaheHai("kanhaji"))

# def add(a,b=1):
#     return a+b;

# print(add(1,2))


# errors and exceptionss.  its more similar in js like try and catch

# try {
        
#     } catch (error) {
        
#     }

# try:
#     number = int(input("enter a number = "))
# except ValueError:
#     print("that wasn't a valid number")
# else:
#     print(f"you enter this number {number}")


import math

print(math.sqrt(25))