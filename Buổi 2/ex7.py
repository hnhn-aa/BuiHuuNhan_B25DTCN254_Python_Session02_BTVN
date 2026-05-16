a = int(input("Vui lòng nhập cạnh a: "))
b = int(input("Vui lòng nhập cạnh b: "))
c = int(input("Vui lòng nhập cạnh c: "))

if (a + b > c) and (a+ c > b) and (b + c > a):
    print("là 3 cạnh tam giác !")
else:
    print("KHÔNG là 3 cạnh tam giác !")