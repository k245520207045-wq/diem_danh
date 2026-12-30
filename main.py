from flask import Flask, request, jsonify
from services.database import load_students, log_attendance
from services.face_ai import verify_face

app = Flask(__name__)

@app.route("/diemdanh", methods=["POST"])
def diemdanh():
    uid = request.form.get("uid", "TEST01").strip().upper()
    students = load_students()

    if uid not in students:
        return jsonify({"status": "FAIL", "msg": "THE CHUA DANG KY"}), 200

    if "image" not in request.files:
        return jsonify({"status": "FAIL", "msg": "KHONG CO ANH"}), 400

    sv = students[uid]
    mssv = sv["mssv"]
    hoten = sv["hoten"]

    image_bytes = request.files["image"].read()
    with open("debug_cam.jpg", "wb") as f:
        f.write(image_bytes)
    is_match, msg = verify_face(mssv, image_bytes)

    if is_match:
        log_attendance(uid, mssv, hoten, "THANH CONG")
        return jsonify({"status": "OK", "mssv": mssv, "name": hoten, "msg": msg}), 200
    else:
        log_attendance(uid, mssv, hoten, f"THAT BAI ({msg})")
        return jsonify({"status": "FAIL", "mssv": mssv, "name": hoten, "msg": msg}), 200

if __name__ == "__main__":
    print("Dang khoi dong Server Diem Danh AI...")
    app.run(host="0.0.0.0", port=5000, debug=False)