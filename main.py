# Phần 1
# 1. Vì sao from math import * là Anti-pattern
# Gây ô nhiễm namespace
# Dễ trùng tên hàm, biến
# Khó bảo trì và đọc code
# Nên dùng:
# import math
# hoặc
# from math import sqrt
# 2. File biến thư mục thành Package
# __init__.py
# Vai trò:
# Đánh dấu thư mục là Package Python
# Cho phép import module từ thư mục đó
# 3. Cấu trúc thư mục
# project/
# ─ main.py
# ─ utils/
#    ─ __init__.py
#    ─ file_helper.py
# ─ core/
#    ─ __init__.py
#    ─ geo_calculator.py
#    ─ time_estimator.py
# ─ logs/

from datetime import datetime
from utils.file_helper import create_log_dir
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta

shipments = [
    {
        "id": "TRK-001",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 10.8231,
        "to_lon": 106.6297,
        "depart": "2026-06-10 08:00:00",
        "deadline": "2026-06-11 12:00:00"
    },
    {
        "id": "TRK-002",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 16.0544,
        "to_lon": 108.2022,
        "depart": "2026-06-10 09:30:00",
        "deadline": "2026-06-10 15:00:00"
    }
]

create_log_dir("logs")
for shipment in shipments:
    distance = calculate_distance(shipment["from_lat"],shipment["from_lon"],shipment["to_lat"],shipment["to_lon"])
    eta = predict_eta(shipment["depart"],distance)
    deadline = datetime.strptime(shipment["deadline"],"%Y-%m-%d %H:%M:%S")
    print(f"\n[CHUYẾN XE {shipment['id']}]")
    print(f"Khoảng cách: {distance:.2f} km")
    print(f"ETA: {eta}")
    if eta <= deadline:
        print("AN TOÀN")
    else:
        print("CẢNH BÁO TRỄ HẠN")