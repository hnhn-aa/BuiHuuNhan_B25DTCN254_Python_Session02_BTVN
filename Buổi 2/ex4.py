n = int(input("vui lòng nhập một số: "))

result = ""

# for i in range (0, )
# print(result)
number_temp = n
number_1 = 0
while (number_temp > 0):
    temp = number_temp % 10
    number_1 = (number_1 * 10) + temp
    number_temp //= 10


if(number_1 == n):
    print("Đây là số đối xứng")
else:
    print("Đây KHÔNG là số đối xứng")