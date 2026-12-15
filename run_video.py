from ultralytics import YOLO

#model = YOLO ('yolov8n.pt')     #nano
model = YOLO ('yolov8m.pt')         #medium

#cau hinh chay video

#1. source
#2. conf = 0.4: chỉ lấy những xe nào AI chắc chắn >40% 
#save = True: save video

result = model.predict(
    source='traffic.mp4',
    imgsz = 640,
    conf = 0.4,
    save = True,
    classes = [1,2,3,5,7,9,11],
    device = 0, #RTX 3050
    stream=False,
    #tracking
    #persist= True,
)

print("✅ ĐÃ XONG! Mời bạn vào thư mục 'runs/detect' để xem video kết quả.")