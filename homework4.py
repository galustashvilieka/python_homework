w = float(input("შეიყვანეთ თქვენი წონა (კგ):"))
h = float(input("შეიყვანეთ თქვენი სიმაღლე (მ):"))
BMI = w/ (h** 2)
if BMI < 19:
    print("თქვენი სხეულის მასის ინდექსი: Underweight.")
elif BMI >= 19 and BMI <= 25:
    print("თქვენი სხეულის მასის ინდექსი: Normalweight.")
else:
    print("თქვენი სხეულის მასის ინდექსი: Overweight.")

n1 = float(input("შეიყვანეთ პირველი რიცხვი:"))
n2 = float(input("შეიყვანეთ მეორე რიცხვი:"))  
o = input("შეიყვანეთ არითმეტიკული ოპერაცია (+, -, *, /):")
print("შედეგი:", eval(str(n1) + o + str(n2)))

n1 = float(input("შეიყვანეთ პირველი რიცხვი:"))
n2 = float(input("შეიყვანეთ მეორე რიცხვი:")) 
n3 = float(input("შეიყვანეთ მესამე რიცხვი:"))
if n1 == n2 or n2 == n3 or n1  == n3:
    print("შეიყვანეთ განსხვავებული რიცხვები.")
elif n1 > n2 > n3:
    print("ყველაზე დიდი რიცხვია", n1)
elif n2 > n1 > n3:
    print("ყველაზე დიდი რიცხვია", n2)
else:
    print("ყველაზე დიდი რიცხვია", n3)