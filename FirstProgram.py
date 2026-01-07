

'''str = input("First Name:")
print(str)
print(len(str))'''


'''str = "$i am$ $sabbir$ $alam$"


print(str.count("$"))'''


'''num = int(input("Number:"))

if( num % 2== 0):
    print("EVEN")
elif(num % 2!= 0):
    print("ODD")
else:
    print("There is no EVEN & ODD numbers")'''

'''A = input("A:")
B = input("B:")
C = input("C:")

if( A>B and A>C ):
    greatest = A
    print("The Greatest Value is:", greatest)
elif( B>A and B>C ):
    greatest = B
    print("The Greatest Value is:", greatest)
elif( C>A and C>B ):
    greatest = C
    print("The Greatest Value is:", greatest)
else:
    print("There are equal  Greatest Value")'''

    
'''A = "i am a boy. who want to live a happy family. i am sabbir alam alif. what do you want to do with me"

print(A.count("a"))'''


'''marks = [10,20,30,40,50]
marks.append(40)
marks.sort(reverse=True)
print(marks)'''


'''marks = (10,20,30,40,50,60,)

print(marks.count(30))'''


'''list = []
user = input("Three Favourite movies name:" )
list.append(user)
print(list)'''

'''num = int(input("NUMBER:"))

if (num % 2 == 0):
    print("EVEN")
elif (num % 2!=0):
    print("ODD")
else:
    print("There is no EVEN or ODD number")'''


'''marks = int(input("Marks:"))

if( marks >= 80):
    print("A+")
elif( marks >= 70):
    print("A")
elif( marks >= 60):
    print("B")
elif( marks >= 50):
    print("C")
else:
    print("Fail")'''


'''add = "1.Add"
print(add)
subtract = "2.Subtract"
print(subtract)
multiple =  "3.Multiple"
print(multiple)
divide =  "4.Divided"
print(divide)

user = (input("Enter a Choice:"))

num1 = float(input("Number 1:"))
num2 = float(input("Number 2:"))



if( add = num1 + num2 ):
    print("Addition:")
elif( subtract = num1 - num2):
    print( "Subtraction:")
elif( multiple = num1 * num2):
    print("Multiply:")
elif( divide = num1 / num2 ):
    print("Division:")
else:
    print("Invalide Option")'''

'''print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divided")

user = int(input("Enter Your Choice(1-4):"))

if(user >= 1 and user <= 4):
    num1 = float(input("Enter Number 1 :"))
    num2 = float(input("Enter Number 2:"))

elif( user == 1 ):
    print("Addition:", num1 + num2 )
elif( user == 2):
    print("Subtraction:", num1 - num2 )
elif( user == 3):
    print("Multiply:", num1 * num2 )
elif( user == 4):
    print("Result:", num1 / num2)
else:
    print("Invalid Option")'''


'''student  = [1,2,3,4,5,6,78,]
print(student[2])
student[2] = "Alif"
print(student)'''

'''list = []

user = input(" 3 Favourite Movies: ")

list.append(user)

print(list)'''


'''list = [1,2,3,3,2,1]

list.reverse()
print(list)'''


'''list = ["C","D","A","A","B","B","A"]
print(list.sort())'''

'''dict = {

    "name" : "SABBIR",
    "age" : 23,
    "status" : "single",
    "Future" : "ON going"
   
}

dict["name"]= "Alam"
dict["status"]= "mingle"
print(dict)'''



'''student= {
    "name": "Sabbir",
    "age" : 23,
    "section": "E",
    "batch": 41,
    "Subject" : {
        "physics": 80,
        "math": 80,
        "english": 80,
    }
}

new_student= {"name":"Alif", "age": 23,"section": "F"}
student.update(new_student)
print(student)'''

'''collection = set()

collection.add(1)
collection.add(6)
collection.add(7)
collection.add(8)
collection.add(10)

print(collection)'''

'''set = {1,2,3,4,4,7,9}

set.add(5)
set.add(6)
set.add(8)
set.add(10)

set.clear()
print(set)
print(type(set))'''


'''collection = set()

collection.add(1)
collection.add(2)
collection.add(3)
collection.add(4)
collection.add(4)
collection.add(7)
collection.add(6)
collection.add(5)

print(collection)

collection.remove(4)
print(collection)

collection.pop()
print(collection)

collection.pop()
print(collection)

collection.pop()
print(collection)

collection.clear()
print(collection)

print(type(collection))'''


'''set_1 = {1,2,3,4,4,5,6,7,9}
set_2 = {2,4,6,8,10}


print(set_1.intersection(set_2))'''


'''dict = {
     "cat": "A small animel", 
    "table": ["A piece of furniture",  "list of facts & figurs"]

     
}

print(dict.keys())
print(dict.values())
print(dict.items())
print(dict.get("cat"))
print(dict)'''

'''list_1 = {"python", "java", "c++", "python", "javascript"}
list_2= {"java", "python", "java", "c++", "c"}

new_list = list_1.union(list_2)

print(len(new_list)) '''


'''Physics = int(input())
Chamestry = int(input())
biology = int(input())

subject = {
    "physics": Physics,
    "chamestry" : Chamestry,
    "biology" : biology,
}


print(subject)'''


'''marks_1 = int(input())
marks_2 = int(input())
marks_3 = int(input())'''

'''Physics = int(input("Physics: "))
Chamestry = int(input("Chamestry: "))
biology = int(input("Biology: "))



subject = {
    
}

subject.update({ "physice": Physics})
subject.update({"chamestry": Chamestry})
subject.update({"biology": biology})


print(subject)'''

'''set_1 = {9,"9.0"}

print(set_1)'''



