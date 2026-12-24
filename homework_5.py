#1
a = int(input ("შეიყვანეთ რიცხვი: "))
fac = 1
for i in range(5, 0, -1):
    fac = fac * i 
print(f"{a}-ის ფაქტორიალი არის: {fac}")


#2
for i in range(1, 10):
    for j in range(1, 10):
        print(f"{i} x {j} = {i * j}")   


#3
a = 5
b = 10
c = 20
payment = 0

while payment < 50:
    money = int(input(f"გადასახდელი თანხა არის 50 ლარი, შეიტანეთ {a}, {b}, {c} ლარიანი კუპიურები: "))

    if money != a and money != b and money != c:
        print("კუპიურა არ არის ვალიდური, გთხოვთ შეიტანოთ", a, b, c, "ლარიანი კუპიურები")

    else:
        payment += money

        if payment < 50:
            print("შეტანილი თანხა არ არის საკმარისი, გთხოვთ დაამატოთ", 50 - payment, "ლარი")

if payment > 50:
    print("გადახდა წარმატებით შესრულდა, გთხოვთ აიღოთ ხურდა", payment - 50, "ლარი")

else:
    print("გადახდა წარმატებით შესრულდა")
