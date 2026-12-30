import os
from datetime import datetime
import cv2
import numpy as np
import face_recognition

SAMPLE_DIR = "anh_mau"
FRAUD_DIR = "gian_lan"

os.makedirs(SAMPLE_DIR, exist_ok=True)
os.makedirs(FRAUD_DIR, exist_ok=True)

def verify_face(mssv, image_bytes, tolerance=0.5):
    """
    Trả về tuple: (is_match: bool, message: str)
    """
    sample_path = os.path.join(SAMPLE_DIR, f"{mssv}.jpg")
    if not os.path.exists(sample_path):
        return False, "CHUA CO ANH MAU"

    np_arr = np.frombuffer(image_bytes, np.uint8)
    frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
    if frame is None:
        return False, "ANH BI LOI"

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    sample_img = face_recognition.load_image_file(sample_path)

    sample_encs = face_recognition.face_encodings(sample_img)
    frame_encs = face_recognition.face_encodings(rgb_frame)

    if len(sample_encs) == 0:
        return False, "ANH MAU LOI MAT"

    if len(frame_encs) == 0:
        return False, "KHONG THAY MAT!"

    matches = face_recognition.compare_faces([sample_encs[0]], frame_encs[0], tolerance=tolerance)
    distance = face_recognition.face_distance([sample_encs[0]], frame_encs[0])[0]
    print(f"[{mssv}] Do sai lech khuon mat: {distance:.3f} | Khop: {matches[0]}")

    if matches[0]:
        return True, f"{mssv} - OK"
    else:
        # Lưu ảnh cảnh báo gian lận
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        cv2.imwrite(os.path.join(FRAUD_DIR, f"FAIL_{mssv}_{ts}.jpg"), frame)
        return False, "SAI KHUON MAT!"