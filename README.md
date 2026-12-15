# Introduction to YOLO

Project cơ bản làm quen với YOLOv8 (Ultralytics): nhận diện vật thể (object detection) trên ảnh và video.

## Cài đặt
pip install -r requirement.txt

## Cách chạy
- Kiểm tra GPU: `python test_gpu.py`
- Nhận diện trên video: `python run_video.py`

## Lưu ý
- File video (`traffic.mp4`) và thư mục kết quả `runs/` không được đưa lên GitHub vì quá nặng.
  Hãy tự thêm video của bạn vào thư mục project và sửa đường dẫn trong `run_video.py`.
- Model: `yolov8n.pt` (nhẹ, nhanh), `yolov8m.pt` (chính xác hơn, nặng hơn).
- Danh sách 80 lớp vật thể: xem `COCO dataset.txt`.
