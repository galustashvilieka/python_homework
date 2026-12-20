w = float(input("შეიყვანეთ თქვენი წონა (კგ):"))
h = float(input("შეიყვანეთ თქვენი სიმაღლე (მ):"))
BMI = w/ (h** 2)
if BMI < 19:
    print("თქვენი სხეულის მასის ინდექსი: Underweight.")
elif BMI >= 19 and BMI <= 25:
    print("თქვენი სხეულის მასის ინდექსი: Normalweight.")
else:
    print("თქვენი სხეულის მასის ინდექსი: Overweight.")


