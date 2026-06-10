"""
Câu 1:
String là Immutable nên strip() và title() tạo chuỗi mới, không sửa chuỗi gốc.

Câu 2:
Cần gán lại:

raw_diagnosis = raw_diagnosis.strip().title()

Câu 3:
extend() duyệt từng ký tự của String và thêm từng ký tự vào List,
nên các chữ cái bị tách rời.

Câu 4:
Dùng append() để thêm nguyên chuỗi vào List.
"""



patient_diagnoses = ["Sốt Xuất Huyết"]

# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    raw_diagnosis = raw_diagnosis.strip().title()
    current_list.append(raw_diagnosis)
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)

print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)