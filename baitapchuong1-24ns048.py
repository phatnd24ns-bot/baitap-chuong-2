import math

# Bài 6
r = float(input("Nhập bán kính hình trụ: "))
h = float(input("Nhập chiều cao hình trụ: "))
V = math.pi * r**2 * h
print("Thể tích hình trụ =", V)

# Bài 7
a = float(input("Nhập cạnh a: "))
b = float(input("Nhập cạnh b: "))
c = float(input("Nhập cạnh c: "))
A = float(input("Nhập góc A (radian): "))
B = float(input("Nhập góc B (radian): "))
C = float(input("Nhập góc C (radian): "))
S = 0.5 * a * b * math.sin(C)
print("Diện tích tam giác =", S)

# Bài 8
canh = float(input("Nhập cạnh tam giác đều: "))
p = (3 * canh) / 2
S_heron = math.sqrt(p * (p - canh) * (p - canh) * (p - canh))
print("Diện tích tam giác đều =", S_heron)

# Bài 9
a = b = c = canh
A = B = C = math.pi / 3
S2 = 0.5 * a * b * math.sin(C)
print("Kết quả Bài 7 (tam giác đều) =", S2)
print("So sánh Bài 7 và Bài 8:", "Giống nhau" if abs(S2 - S_heron) < 1e-6 else "Khác nhau")

# Bài 10
chieu_dai = float(input("Nhập chiều dài phòng: "))
chieu_rong = float(input("Nhập chiều rộng phòng: "))
dien_tich = chieu_dai * chieu_rong
print("Diện tích phòng =", dien_tich)

# Bài 11
dai = float(input("Nhập chiều dài cánh đồng (m): "))
rong = float(input("Nhập chiều rộng cánh đồng (m): "))
dien_tich = dai * rong
mau_anh = dien_tich / 43560
print("Diện tích cánh đồng =", mau_anh, "mẫu Anh")

# Bài 12
tien_bua_an = float(input("Nhập chi phí bữa ăn: "))
thue = tien_bua_an * 0.05
tien_boa = tien_bua_an * 0.18
tong = tien_bua_an + thue + tien_boa
print("Thuế: %.2f" % thue)
print("Tiền boa: %.2f" % tien_boa)
print("Tổng cộng: %.2f" % tong)

# Bài 13
n = int(input("Nhập số nguyên dương n: "))
tong = n * (n + 1) / 2
print("Tổng các số từ 1 đến n =", tong)

# Bài 14
a = int(input("Nhập a: "))
b = int(input("Nhập b: "))
print("Tổng =", a + b)
print("Hiệu =", a - b)
print("Tích =", a * b)
print("Thương =", a / b)
print("Phần dư =", a % b)
print("log10(a) =", math.log10(a))
print("a^b =", a ** b)

# Bài 15
M = float(input("Nhập khối lượng nước (gram): "))
deltaT = float(input("Nhập độ thay đổi nhiệt độ (°C): "))
C = 4.186
Q = M * C * deltaT
chi_phi = Q * 2.777e-7 * 8.9
print("Năng lượng (Joules):", Q)
print("Chi phí (cent):", chi_phi)

# Bài 16
d = float(input("Nhập độ cao vật rơi (m): "))
vi = 0
a = 9.8
vf = math.sqrt(vi**2 + 2 * a * d)
print("Vận tốc khi chạm đất =", vf, "m/s")

# Bài 17
Ta = float(input("Nhập nhiệt độ không khí (°C): "))
V = float(input("Nhập tốc độ gió (km/h): "))
WCI = 13.12 + 0.6215*Ta - 11.37*(V**0.16) + 0.3965*Ta*(V**0.16)
print("Chỉ số gió lạnh =", round(WCI))
