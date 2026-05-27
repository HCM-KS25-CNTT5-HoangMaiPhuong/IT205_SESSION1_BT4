print("===== HỆ THỐNG CHUẨN HÓA SINH HIỆU =====")

# Nhập dữ liệu ban đầu dưới dạng chuỗi
patient_code = input("Nhập mã bệnh nhân: ")

temperature_str = input("Nhập nhiệt độ cơ thể: ")
heart_rate_str = input("Nhập nhịp tim: ")

# Chuẩn hóa dữ liệu
temperature = float(temperature_str)
heart_rate = int(heart_rate_str)

# Hiển thị kết quả
print("\n===== KẾT QUẢ CHUẨN HÓA DỮ LIỆU =====")

print("Mã bệnh nhân:", patient_code)

print("Nhiệt độ cơ thể:", temperature, "độ C")
print("Kiểu dữ liệu hệ thống ghi nhận:", type(temperature))

print("Nhịp tim:", heart_rate, "nhịp/phút")
print("Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate))

print("\nThông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")