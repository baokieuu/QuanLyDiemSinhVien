import pandas as pd
import matplotlib.pyplot as plt
# Tạo dữ liệu 10 sinh viên
data = {
    "Ho_ten": [
        "Nguyễn Văn An",
        "Trần Thị Bich",
        "Lê Văn Cường",
        "Hoàng Văn Em",
        "Đỗ Thị Giang",
        "Bùi Văn Hùng",
        "Vũ Thị Lan",
        "Đặng Văn Minh",
        "Ngô Thị Nga",
        "Phạm Thị Dung",
    ],
    "Chuyen_can": [9, 8, 7, 10, 6, 8, 9, 7, 8, 9],
    "Giua_ky": [8, 9, 7, 6, 5, 8, 7, 6, 9, 8],
    "Cuoi_ky": [9, 8, 9, 7, 6, 7, 8, 7, 8, 9],
}
#1 Tạo DataFrame
df = pd.DataFrame(data)
# Hiển thị bảng dữ liệu
print(df)
#2 Tinhs điểm tổng kêt 
df["Tong_ket"] = (
    0.2* df["Chuyen_can"]
    +0.3*df["Giua_ky"]
    +0.5*df["Cuoi_ky"]
)
# Hiển thị kết quả
print(df)
#3 Xêp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >=5.0:
        return "Trung bình"
    else:
        return "Yếu"
# Tạo cột xêp loại
df["xep_loai"] = df["Tong_ket"].apply(xep_loai)
# Hiển thị bảng kết quả
print(df)
#4 Thống kê
# Điểm tổng kết trung bình
diem_trung_binh = df ["Tong_ket"].mean()
# sinh viên co điểm cao nhât
sinh_vien_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
#sinh viên có điểm thấp nhât
sinh_vien_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
# sô sinh viên đạt từ 5 điểm trở lên
so_sinh_vien_dat = (df["Tong_ket"] >=5).sum()
# Hiển thị kêt quả thống kê
print("Điểm trung bình của lơp:", round(diem_trung_binh, 2))
print(" Sinh viên co điểm cao nhât")
print(sinh_vien_cao_nhat)
print("sinh viên co điểm thấp nhât:")
print(sinh_vien_thap_nhat)
print("sô sinh viên đạt:",so_sinh_vien_dat)
#5 Trực quan hoa dữ liệu 
# Vẽ biểu đồ cột 
plt.figure(figsize=(12,6))
plt.bar(df["Ho_ten"], df["Tong_ket"])
# Tiêu đề biểu đồ
plt.title(" DIEM TONG KET CUA 10 SINH VIEN")
# Tên trục
plt.xlabel(" Hp ten sinh vien")
plt.ylabel("Diem tong ket")
# Xoay tên sinh viên
plt.xticks(rotation=45)
# Giơi hạn trục điểm
plt.ylim(0, 10)
# Hiển thị biểu đồ 
plt.tight_layout()
plt.show()
