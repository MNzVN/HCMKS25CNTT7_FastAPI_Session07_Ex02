from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"},
]


class StatusUpdate(BaseModel):
    status: str


class APIResponse(BaseModel):
    statusCode: int
    message: str
    data: dict | None = None


VALID_STATUS = {"PENDING", "SHIPPING", "DELIVERED"}


def find_order(order_id: int):
    return next((order for order in orders_db if order["id"] == order_id), None)


@app.get("/orders/{order_id}", response_model=APIResponse)
def get_order(order_id: int):
    order = find_order(order_id)

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Order not found"
        )

    return APIResponse(
        statusCode=status.HTTP_200_OK,
        message="Lấy thông tin đơn hàng thành công",
        data=order,
    )


@app.put("/orders/{order_id}/status", response_model=APIResponse)
def update_order_status(order_id: int, payload: StatusUpdate):
    order = find_order(order_id)

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Order not found"
        )

    if payload.status not in VALID_STATUS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Trạng thái không hợp lệ"
        )

    order["status"] = payload.status

    return APIResponse(
        statusCode=status.HTTP_200_OK, message="Cập nhật thành công", data=order
    )
