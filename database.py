import os
import csv
from datetime import datetime

CSV_SINHVIEN = os.path.join("data", "sinhvien.csv")
CSV_DIEMDANH = os.path.join("data", "diemdanh.csv")

def load_students():
    students = {}
    if not os.path.exists(CSV_SINHVIEN):
        return students
    with open(CSV_SINHVIEN, mode="r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            uid = row["UID"].strip().upper()
            students[uid] = {
                "mssv": row["MSSV"].strip(),
                "hoten": row["HoTen"].strip()
            }
    return students

def log_attendance(uid, mssv, hoten, status):
    os.makedirs("data", exist_ok=True)
    file_exists = os.path.exists(CSV_DIEMDANH) and os.path.getsize(CSV_DIEMDANH) > 0
    with open(CSV_DIEMDANH, mode="a", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Ngay", "Gio", "UID", "MSSV", "HoTen", "TrangThai"])
        now = datetime.now()
        writer.writerow([
            now.strftime("%d/%m/%Y"),
            now.strftime("%H:%M:%S"),
            uid, mssv, hoten, status
        ])