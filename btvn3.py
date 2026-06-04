def validate_gender(gender_input: str) -> bool:
    clean_gender = gender_input.strip().lower()
    return clean_gender in ["nam", "nu"]

def find_patient_index(patient_list: list, patient_id: str) -> int:
    clean_id = patient_id.strip().upper()
    for index, patient in enumerate(patient_list):
        if patient[0] == clean_id:
            return index
    return -1

def display_patients(patient_list: list) -> None:
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
        
    for index, patient in enumerate(patient_list, start=1):
        print(f"{index}. Mã: {patient[0]} | Tên: {patient[1]:<15} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")

def add_patient(patient_list: list) -> None:
    patient_id_raw = input("Nhập mã bệnh nhân: ")
    patient_id = patient_id_raw.strip().upper()
    if not patient_id:
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    name_raw = input("Nhập tên bệnh nhân: ")
    name = name_raw.strip().title()
    if not name:
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        gender_raw = input("Nhập giới tính Nam/Nu: ")
        if validate_gender(gender_raw):
            gender = gender_raw.strip().title()
            break
        print("Giới tính không hợp lệ, vui lòng nhập lại!")

    diagnosis_raw = input("Nhập chẩn đoán bệnh: ")
    diagnosis = diagnosis_raw.strip().capitalize()
    if not diagnosis:
        print("Chẩn đoán bệnh không được để trống!")
        return

    new_patient = [patient_id, name, gender, diagnosis]
    patient_list.append(new_patient)
    print("Tiếp nhận bệnh nhân thành công!")
def update_diagnosis(patient_list: list) -> None:
    target_id = input("Nhập mã bệnh nhân cần cập nhật: ")
    if not target_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, target_id)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {target_id.strip().upper()}!")
        return

    patient = patient_list[index]
    print(f"Tìm thấy bệnh nhân: {patient[1]}")
    print(f"Chẩn đoán hiện tại: {patient[3]}")
    
    new_diagnosis_raw = input("Nhập chẩn đoán mới: ")
    new_diagnosis = new_diagnosis_raw.strip().capitalize()
    if not new_diagnosis:
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient[3] = new_diagnosis
    print("Cập nhật chẩn đoán bệnh thành công!")
def search_by_disease(patient_list: list) -> None:
    keyword_raw = input("Nhập từ khóa tên bệnh: ")
    keyword = keyword_raw.strip().lower()
    if not keyword:
        print("Từ khóa tìm kiếm không được để trống!")
        return

    count = 0
    print("Kết quả tìm kiếm:")
    for patient in patient_list:
        if keyword in patient[3].lower():
            count += 1
            print(f"{count}. Mã: {patient[0]} | Tên: {patient[1]:<15} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")
            
    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
        
    print(f"Có tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword_raw.strip()}'.")

patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
    print("1. Hiển thị danh sách bệnh nhân")
    print("2. Tiếp nhận bệnh nhân mới")
    print("3. Cập nhật chẩn đoán bệnh theo mã BN")
    print("4. Tìm kiếm và thống kê theo tên bệnh")
    print("5. Thoát chương trình")
    print("=============================================")
    
    choice = input("Nhập lựa chọn của bạn: ").strip()
    
    match choice:
        case "1":
            display_patients(patients)
        case "2":
            add_patient(patients)
        case "3":
            update_diagnosis(patients)
        case "4":
            search_by_disease(patients)
        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")