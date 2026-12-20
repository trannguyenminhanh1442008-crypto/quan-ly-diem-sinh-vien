
# 1. KHAI BAO THU VIEN
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 2. CAU HINH TRANG WEB
st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="📚",
    layout="wide"
)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý kết quả học tập của sinh viên")
st.divider()

# 3. TAO DU LIEU 10 SINH VIEN
data = {
    "Ho_ten": [
        "An", "Bình", "Chi", "Dũng", "Hà",
        "Lan", "Minh", "Nam", "Phúc", "Trang"
    ],
    "Chuyen_can": [8, 9, 7, 10, 8, 6, 9, 8, 9, 10],
    "Giua_ky": [7, 8, 9, 8, 7, 6, 9, 7, 8, 9],
    "Cuoi_ky": [8, 9, 8, 9, 8, 7, 9, 8, 8, 9]
}

df = pd.DataFrame(data)

# 4. TINH DIEM TONG KET
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# 5. XEP LOAI SINH VIEN
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 6. HIEN THI BANG DIEM
st.header("1. BẢNG ĐIỂM SINH VIÊN")

# Chon sinh vien de tra cuu
ten_sv = st.selectbox(
    "Chọn sinh viên muốn xem:",
    df["Ho_ten"]
)
sv = df[df["Ho_ten"] == ten_sv].iloc[0]
bang_diem = pd.DataFrame([sv]).rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
# 7. THONG KE KET QUA HOC TAP
st.header("2. THỐNG KÊ KẾT QUẢ HỌC TẬP")

diem_tb = df["Tong_ket"].mean()
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", f"{diem_tb:.2f}")
col2.metric("Điểm cao nhất", f"{sv_max['Tong_ket']:.2f}")
col3.metric("Điểm thấp nhất", f"{sv_min['Tong_ket']:.2f}")
col4.metric("Số sinh viên đạt", f"{so_sv_dat}/10")

st.write(f"Sinh viên có điểm cao nhất: **{sv_max['Ho_ten']}**")
st.write(f"Sinh viên có điểm thấp nhất: **{sv_min['Ho_ten']}**")

# 8. CHON VA TRA CUU SINH VIEN
st.header("3. TRA CỨU ĐIỂM SINH VIÊN")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"]
)

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.subheader(f"Kết quả học tập: {ten_sv}")

col1, col2, col3 = st.columns(3)

col1.metric("Chuyên cần", sv["Chuyen_can"])
col2.metric("Giữa kỳ", sv["Giua_ky"])
col3.metric("Cuối kỳ", sv["Cuoi_ky"])

col4, col5 = st.columns(2)

col4.metric("Điểm tổng kết", f"{sv['Tong_ket']:.2f}")
col5.metric("Xếp loại", sv["Xep_loai"])

# 9. BIEU DO DIEM CUA SINH VIEN DUOC CHON
st.header(f"4. BIỂU ĐỒ KẾT QUẢ HỌC TẬP - {ten_sv}")

ten_cot = ["Chuyên cần", "Giữa kỳ", "Cuối kỳ", "Tổng kết"]

diem = [
    sv["Chuyen_can"],
    sv["Giua_ky"],
    sv["Cuoi_ky"],
    sv["Tong_ket"]
]

fig, ax = plt.subplots(figsize=(9, 5))

bars = ax.bar(
    ten_cot,
    diem,
    color="cornflowerblue",
    width=0.5
)

ax.set_title(f"ĐIỂM CỦA SINH VIÊN {ten_sv.upper()}")
ax.set_ylabel("Điểm số")
ax.set_ylim(0, 10)
ax.set_xlabel("Các thành phần điểm")
ax.grid(axis="y", linestyle="--", alpha=0.5)

for bar, value in zip(bars, diem):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        value + 0.15,
        f"{value:.2f}",
        ha="center"
    )

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# 10. THONG TIN NGUOI THUC HIEN
st.divider()
st.caption("Người thực hiện: [TRẦN NGUYỄN MINH ANH]")
st.caption("MSSV: [051308011193]")
