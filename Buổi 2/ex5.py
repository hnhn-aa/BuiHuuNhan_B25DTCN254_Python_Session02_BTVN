
while True:
    n = int(input("vui lòng nhập một số: "))
    if(n < 1):
        print("Nhập số dương cho tao !!!")
    else:
        break

result = 1
for i in range (1, n+1,1):
    result *= i

print(f"Lũy thừa của {n} số là: {result}")