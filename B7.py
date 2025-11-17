a = input("Nhập 1 chuỗi số thập phân: ")
b = float(a)
if b >= (int(b) + 0.5):
    print(f"Số sau khi làm tròn và chuyển thành số nguyên: {int(b) + 1}")
else:
    print((f"Số sau khi làm tròn và chuyển thành số nguyên: {int(b)}"))