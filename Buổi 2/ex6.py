
while True:
    a = int(input("nhập một số a: "))
    b = int(input("nhập một số b: "))

    if(a < 1 or b < 1):
        print("A và B là Số Dương ~ ")
        continue

    if(a >= b):
        print("Nhập giá trị (a < b) với a, b > 0 !!!")
    else:
        break

print(f"Vậy các số thuộc khoảng {a} - {b} là:")
for i in range (a, b+1, 1):
    is_Prime  = True
    for j in range (2, int((i ** 0.5))+ 1, 1):
        if(i % j == 0):
            is_Prime = False
            break
    if(is_Prime):
        print(i)