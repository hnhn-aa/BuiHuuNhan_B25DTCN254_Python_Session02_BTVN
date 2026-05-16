

n = int(input("vui lòng nhập một số: "))

result = ""
if (n % 3 == 0 and n % 5 == 0):
    result = "Số vừa nhập vừa chia hết cho 3 và 5"
elif(n % 3 == 0):
    result = "Số vừa nhập vừa chia hết cho 3"
else:
    result = "Số vừa nhập vừa chia hết cho 5"
print(result)