sentence = "Python is an interesting programming language"
# დაბეჭდეთ სტრინგის სრული სიგრძე.
print(len(sentence))
# დაბეჭდეთ პირველი 10 სიმბოლო.
print(sentence[:10])
# დაბეჭდეთ ბოლო 10 სიმბოლო.
print(sentence[-10:])
# შეცვალეთ interesting სიტყვით powerful.
sentence = sentence.replace("interesting", "powerful")
# დაბეჭდეთ მიღებული ტექსტი მთლიანად დიდი ასოებით.
print(sentence.upper())
# დაბეჭდეთ მიღებული ტექსტი მთლიანად პატარა ასოებით.
print(sentence.lower())

name = input("შეიყვანეთ თქვენი სახელი: ")
surname = input("შეიყვანეთ თქვენი გვარი: ")
age = int(input("შეიყვანეთ თქვენი ასაკი: "))
city = input("შეიყვანეთ თქვენი საცხოვრებელი ქალაქი: ")
favorite_language = input("შეიყვანეთ თქვენი საყვარელი პროგრამირების ენა: ")
hobby = input("შეიყვანეთ თქვენი ჰობი: ")

print( "================== MY PROFILE ================== \n " )

print ("Name:", name, surname)
print ("Age:", age)
print ("City:", city)
print ("Favorite Language:", favorite_language)
print ("Hobby:", hobby) 