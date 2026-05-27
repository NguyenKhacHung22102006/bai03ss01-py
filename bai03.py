user_name = input("Nhập tên của bạn: ")
DepartmentClinic_appointment=input("Nhập khoa khám bệnh của bạn: ")
import random
patient_id = "BN" + str(random.randint(10000, 99999))
print(patient_id)
imformation = f"mã bệnh nhân: {patient_id} - tên bệnh nhân: {user_name} - khoa khám bệnh: {DepartmentClinic_appointment}"
# Dữ liệu đầu vào (Input):

# Họ và tên bệnh nhân: Kiểu chuỗi (string / str).

# Mã bệnh án: Kiểu chuỗi (string / str). Cần hiển thị ở dạng in hoa để chuẩn hóa (ví dụ: BN1024).

# Khoa/Phòng khám: Kiểu chuỗi (string / str).

# Định dạng đầu ra (Output):

# Một khối văn bản (text block) được định dạng sẵn trên giao diện dòng lệnh (CLI), bao gồm các đường viền trang trí để tạo sự chuyên nghiệp.

# Chứa đầy đủ thông tin bệnh nhân đã nhập và câu thông báo xác nhận thành công.

#  Đề xuất giải pháp:

# Sử dụng hàm input() cơ bản của Python để thu thập 3 trường thông tin từ nhân viên Lễ tân.

# Sử dụng các phương thức xử lý chuỗi có sẵn như .title() (viết hoa chữ cái đầu) cho Tên/Phòng khám và .upper() (viết hoa toàn bộ) cho Mã bệnh án nhằm đảm bảo dữ liệu đầu ra luôn chuẩn form, dù nhân viên lễ tân có gõ phím bất cẩn (ví dụ: gõ "bn1024" tự động thành "BN1024").

# Sử dụng f-string (formatted string) kết hợp hàm print() để căn chỉnh và nội suy dữ liệu vào mẫu phiếu khám.