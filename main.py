id = input("Mã bệnh nhân:")
body_temperature = float(input("Nhiệt độ cơ thể:"))
heart_rate = int(input("Nhịp tim:"))

print("--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")

print(f"Mã bệnh nhân: {id}")
print(f"Nhiệt độ cơ thể: {body_temperature} độ C")
print("Kiểu dữ liệu hệ thống ghi nhận:",type(body_temperature))
print(f"Nhịp tim: {heart_rate} nhịp/phút")
print("Kiểu dữ liệu hệ thống ghi nhận:",type(heart_rate))
