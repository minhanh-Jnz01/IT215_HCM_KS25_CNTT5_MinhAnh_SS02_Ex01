"""

1. Trace luồng xử lý /getStudents
-> Client gửi GET /getStudents → FastAPI match endpoint @app.get("/getStudents") → chạy hàm get_students() →
 trả về dữ liệu → FastAPI chuyển thành HTTP response → frontend nhận dữ liệu
2. Vì sao không nên trả về string trong API JSON
-> String không phải cấu trúc dữ liệu chuẩn để frontend xử lý (không map, không loop được) → nên dùng list hoặc object JSON
3. Lỗi thiết kế REST endpoint
-> Sai: /getStudents (dùng động từ) → Đúng REST: /students (dùng danh từ, HTTP method đã thể hiện hành động GET)

"""
from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]

@app.get("/students")
def get_students():
    return students