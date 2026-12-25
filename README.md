# 基于 YOLOv8 的公共场所吸烟检测系统

毕业设计项目：**基于 YOLOv8 的公共场所吸烟检测系统设计与实现**。

当前进度：**D1 最小闭环** —— 环境搭建、官方示例、Flask 上传检测原型。

## 环境

- Windows 11
- Python 3.10.22：`D:\Anaconda3\envs\smoke-yolo\python.exe`
- GPU：NVIDIA GeForce RTX 4060 Laptop GPU（8 GB）
- PyTorch 2.14.1+cu126 / torchvision 0.29.1+cu126，`torch.cuda.is_available() == True`
- ultralytics 8.4.254、Flask 3.1.3、OpenCV 5.1.0

## 目录

```text
smoking-detector/
├── app.py            # D1 最小 Flask 原型：上传 -> 检测 -> 显示
├── bus.jpg           # Ultralytics 官方示例图
├── requirements.txt  # 依赖版本
├── runs/             # YOLO 运行结果（不入库）
├── uploads/          # Flask 上传和带框图（不入库，运行后生成）
└── yolov8n.pt        # 模型权重（不入库）
```

## 启动最小原型

在 Anaconda Prompt（或 PyCharm 的 Terminal）里：

```bat
conda activate smoke-yolo
cd /d D:\project\smoking-detector
python app.py
```

浏览器打开 http://127.0.0.1:5000 ，选择 `bus.jpg`，点“检测”。页面显示带检测框的图片即成功。终端按 `Ctrl+C` 停止。

也可以在 PyCharm 里打开项目，右键 `app.py` → Run 'app'。

## 命令行官方示例

```bat
yolo predict model=yolov8n.pt source=https://ultralytics.com/images/bus.jpg
```

结果图保存在 `runs\detect\predict\bus.jpg`。

## 备注

- `.gitignore` 已忽略 `runs/`、`uploads/`、`datasets/`、`*.pt`、`*.onnx`、`__pycache__/`、`.venv/`、`.idea/`。
- 这是 D1 的最小原型，只验证“上传 → 推理 → 显示”链路；D10 再拆目录和加校验，D11–D14 加视频告警、记录、看板和导出。
