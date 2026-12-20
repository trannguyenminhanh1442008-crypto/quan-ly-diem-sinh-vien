#1. KHAI BÁO THƯ VIỆN
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
#2. TẠO DỮ LIỆU 10 SINH VIÊN
data = {
    "Ho_ten": [
        "An", "Bình", "Chi", "Dũng", "Hà",
        "Lan", "Minh", "Nam", "Phúc", "Trang"
    ],
    "Chuyen_can": [8, 9, 7, 10, 8, 6, 9, 8, 9, 10],
    "Giua_ky": [7, 8, 9, 8, 7, 6, 9, 7, 8, 9],
    "Cuoi_ky": [8, 9, 8, 9, 8, 7, 9, 8, 8, 9]
}

#3. TẠO DATAFRAME
df = pd.DataFrame(data)

#4. TÍNH ĐIỂM TỔNG KẾT
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

#5. XẾP LOẠI SINH VIÊN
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

#6. HIỂN THỊ BẢNG ĐIỂM
st.dataframe(df, use_container_width=True)
