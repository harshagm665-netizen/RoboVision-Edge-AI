# Model Strategy for Edge AI

## 🧠 Selected Model: YOLOv8-Nano (Quantized)
For this service robot, we utilize the **Nano** variant of YOLOv8 to ensure high FPS on CPU-only edge devices (Raspberry Pi 4 / Laptop).

### Optimization Techniques:
1. **Quantization:** The model is converted from FP32 to **INT8** or **FP16** using the ONNX Runtime. This reduces model size by ~70% with minimal accuracy loss.
2. **Export Format:** We use **.onnx** format for cross-platform compatibility between Python and C++ environments.

> **Note:** Due to GitHub file size limits, the actual `.onnx` weight file is ignored via `.gitignore`. 
> To download the weights: `pip install ultralytics; yolo export model=yolov8n.pt format=onnx`