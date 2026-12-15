import torch
from ultralytics import YOLO

print("-" * 30)

#1. Kiểm tra xem máy đã nhận GPU chưa

if torch.cuda.is_available():
    print(f"✅ CHÚC MỪNG! Đã nhận GPU: {torch.cuda.get_device_name(0)}")
    print("Máy bạn chạy AI sẽ rất nhanh!")
else:
    print("⚠️ Cảnh báo: GPU hiện rất chậm, cần xem lại cài đặt!")

print("-" * 30)

#2. Chạy thử mô hình nhận diện xe cộ (sẽ tự tải model về)
print("Đang tải model YOLOv8 nano và chạy thử...")
model = YOLO ('yolov8n.pt')

#BUS CASE
result= model.predict ('https://ultralytics.com/images/bus.jpg', save = True, device = 0)

print(f"✅ Đã xong! Ảnh kết quả được lưu tại thư mục: {result[0].save_dir}")
print("-" * 30)