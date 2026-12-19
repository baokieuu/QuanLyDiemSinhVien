import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Hiển thị tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu 10 sinh viên
data = {
    "Họ tên": [
        "Nguyễn Văn An", "Trần Thị Bích", "Lê Văn Cường", "Hoàng Văn Em",
        "Đỗ Thị Giang", "Bùi Văn Hùng", "Vũ Thị Lan", "Đặng Văn Minh",
        "Ngô Thị Nga", "Phạm Thị Dung"
    ],
    "Chuyên cần": list((9, 8, 7, 10, 6, 8, 9, 7, 8, 9)),
    "Giữa kỳ": list((8, 9, 7, 6, 5, 8, 7, 6, 9, 8)),
    "Cuối kỳ": list((9, 8, 9, 7, 6, 7, 8, 7, 8, 9))
}
df = pd.DataFrame(data)

# Tính điểm tổng kết và Xếp loại
df["Tổng kết"] = (0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 2. Hiển thị bảng điểm 10 sinh viên
st.subheader("1. Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True)

# 3. Thống kê lớp học
st.subheader("2. Thống kê kết quả")
diem_tb = df["Tổng kết"].mean().round(2)
sv_max = df.loc[df["Tổng kết"].idxmax()]
sv_min = df.loc[df["Tổng kết"].idxmin()]
so_sv_dat = len(df[df["Tổng kết"] >= 5.0])

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diem_tb}")
    st.write(f"🏆 **Cao nhất:** {sv_max['Họ tên']} ({sv_max['Tổng kết']})")
with col2:
    st.metric("Số sinh viên đạt (>= 5.0)", f"{so_sv_dat} sinh viên")
    st.write(f"⚠️ **Thấp nhất:** {sv_min['Họ tên']} ({sv_min['Tổng kết']})")

# 4. Danh sách xổ xuống (Selectbox) xem từng sinh viên
st.subheader("3. Tra cứu điểm từng sinh viên")
sv_chon = st.selectbox("Chọn một sinh viên:", df["Họ tên"])
thong_tin = df[df["Họ tên"] == sv_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", thong_tin["Chuyên cần"])
c2.metric("Giữa kỳ", thong_tin["Giữa kỳ"])
c3.metric("Cuối kỳ", thong_tin["Cuối kỳ"])
c4.metric("Tổng kết", thong_tin["Tổng kết"])
c5.metric("Xếp loại", thong_tin["Xếp loại"])

# 5. Biểu đồ cột điểm tổng kết
st.subheader("4. Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.barh(df["Họ tên"], df["Tổng kết"], color="cornflowerblue")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlim(0, 10)
ax.invert_yaxis()
st.pyplot(fig)

# 6. Họ tên và MSSV cỡ chữ nhỏ ở cuối trang
st.divider()
st.caption("Người tạo ứng dụng: Nguyễn Thị Bảo Kiều - MSSV: [Điền MSSV của bạn]")
