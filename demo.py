firstnumber = 10  # Khai báo biến kiểu số nguyên
secondnumber = 10.6  # Khai báo biến kiểu số thực
userName = "Nguyen Van A"  # Khai báo biến kiểu chuỗi
isMarried = True  # Khai báo biến kiểu boolean

print("First Number:", firstnumber)
print("Second Number:", secondnumber)

# Nối chuối trong python
print(f"User Name: {userName},năm nay tôi : {firstnumber} tuổi")

# Ép kiểu dữ liệu
print(str(123))  # Ép kiểu số nguyên sang chuỗi

# Kiểm tra kiểu dữ liệu
print(f"type of firstnumber: {type(firstnumber)}")


# Nhập xuất dữ liệu
# numberA = input("Enter number A:")
# numberB = input("Enter number B:")
# print(
#     f"Kiểu dữ liệu là: {type(numberA)}, {type(numberB)}")

# print(f"{numberA} + {numberB} = {int(numberA) + int(numberB)}")

a = 10
print(f"Địa chỉ của biến a trước: {id(a)}")
a = 20
print(f"Địa chỉ của biến a sau: {id(a)}")
b = a
print(f"Địa chỉ của biến a trong bộ nhớ: {id(a)}")
print(f"Địa chỉ của biến b trong bộ nhớ: {id(b)}")
print(id(a) == id(b))

if 5 > 2:
    print("Đúng")
else:
    print("Sai")