
a = int(input("1 цифра: "))
c = input("Действие: ")
b = int(input("2 цифра: "))
res = 0
if c == "+":
    res = a + b
    print(res)
elif c == "-":
    res = a - b
    print(res)
elif c == "*":
    res = a * b
    print(res)
elif c == "/":
    if b == 0:
        print("математичко плачет в углу")
    else:
        res = a / b
        print(res)
else:
    print("эй, приятель, ты что совсем тупой??")

