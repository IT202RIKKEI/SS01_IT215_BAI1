from fastapi import FastAPI

app = FastAPI()


students = ["An", "Bình", "Cường"]


@app.get("/students", tags=["Quản lí sinh viên"])
def get_students():
    return students

# FastApi khi đưa dữ liệu lên sẽ được tự động chuyển về dạng JSON, nếu trả về dạng dữ liệu khác, sẽ mất đi các tính năng tự động xác thực dữ liệu mạnh mẽ của FASTAPI, và chuyển đổi dữ liệu của framework này
# Không nên sử dụng động từ trong đường dẫn path, chỉ nên sử dụng danh từ + s
