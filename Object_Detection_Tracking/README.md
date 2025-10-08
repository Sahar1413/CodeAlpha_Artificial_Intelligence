# 🎯 Object Detection & Tracking

## 🎯 Objective
A **real-time object detection system** using **YOLOv8** and a webcam feed.

---

## ⚙️ Tools and Libraries
- Python  
- `ultralytics` (YOLOv8)  
- `opencv-python`  
- `torch`  
- `numpy`

---

## 🧠 How It Works
1. The YOLOv8 model (`yolov8n.pt`) detects objects in each video frame.  
2. OpenCV displays the bounding boxes and labels in real time.  
3. Press **q** to exit.

---

## ▶️ Run the App
```bash
pip install -r requirements.txt
python3 object_detection.py
