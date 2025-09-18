import json

# Đọc dữ liệu từ file JSON
with open("employees.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# 1. Tổng lương của phòng ban "r&d"
dept_name = "r&d"
total_salary = sum(emp["salary"] for emp in data.values() if emp["dept"].lower() == dept_name)
print(f"Tổng lương phòng {dept_name}: {total_salary}")

# 2. Đếm số người họ Nguyễn
count_nguyen = sum(1 for emp in data.values() if emp["name"].lower().startswith("nguyen"))
print("Số người họ Nguyễn:", count_nguyen)

# 3. Đếm số người dùng Gmail
count_gmail = sum(1 for emp in data.values() if "gmail.com" in emp["email"].lower())
print("Số người dùng Gmail:", count_gmail)

# 4. Lương trung bình
avg_salary = sum(emp["salary"] for emp in data.values()) / len(data)
print("Lương trung bình:", avg_salary)

# 5. Người có lương cao nhất
max_emp = max(data.values(), key=lambda x: x["salary"])
print("Người có lương cao nhất:", max_emp["name"], "-", max_emp["salary"])












