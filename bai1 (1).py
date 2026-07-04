from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field

app = FastAPI()

# Dữ liệu nội bộ trong bộ nhớ tạm - Chứa các trường nhạy cảm
orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,      # Nhạy cảm - Cấm lộ!
        "supplier_id": "SUP_DELL_01" # Nhạy cảm - Cấm lộ!
    },
# Test Case 1:
# Input: GET /orders/999
# Kết quả hiện tại: HTTP 200 OK, {"message": "Order not found"}
# Kết quả mong muốn: HTTP 404 Not Found
# Phân tích: API không tìm thấy đơn hàng nhưng vẫn trả về HTTP 200 OK.
# Điều này không tuân thủ chuẩn RESTful vì 200 chỉ dùng khi yêu cầu thành công.
# Khi tài nguyên không tồn tại, API phải trả về HTTP 404 Not Found.
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,       # Nhạy cảm - Cấm lộ!
        "supplier_id": "SUP_LOGI_02"  # Nhạy cảm - Cấm lộ!
    }
]
# Test Case 2:
# Input: GET /orders/1
# Kết quả hiện tại: HTTP 200 OK, trả về toàn bộ thông tin đơn hàng gồm
# id, customer_name, total_amount, profit_margin và supplier_id.
# Kết quả mong muốn: HTTP 200 OK, chỉ trả về id, customer_name và total_amount.
# Phân tích: API làm lộ hai trường nhạy cảm là profit_margin và supplier_id.
# Đây là dữ liệu nội bộ, không được phép trả về cho người dùng công khai,
# gây ra lỗi bảo mật và vi phạm yêu cầu của hệ thống.
class OrderResponse(BaseModel):
    id: int
    customer_name: str
    total_amount: float


@app.get("/orders/{order_id}", response_model=OrderResponse)
def get_order_detail(order_id: int):
    order = next((order for order in orders_db if order["id"] == order_id), None)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")

    return OrderResponse.model_validate(order)
