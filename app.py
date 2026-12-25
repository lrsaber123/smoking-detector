"""D1 最小闭环：上传图片 -> YOLOv8 推理 -> 网页显示带框图。

运行：python app.py   然后浏览器打开 http://127.0.0.1:5000
D10 会把它拆成 app.py / detector.py / templates 的正式结构。
"""
from pathlib import Path
import uuid

from flask import Flask, request, send_file, render_template_string
from ultralytics import YOLO

app = Flask(__name__)
BASE = Path(__file__).parent
UPLOAD = BASE / "uploads"
UPLOAD.mkdir(exist_ok=True)
model = YOLO(str(BASE / "yolov8n.pt"))      # 启动时只加载一次

PAGE = """
<form method=post enctype=multipart/form-data>
  <input type=file name=img accept="image/*">
  <button>检测</button>
</form>
{% if result %}<img src="/result/{{ result }}" width="640">{% endif %}
"""


@app.get("/")
def index():
    return render_template_string(PAGE)


@app.post("/")
def detect():
    f = request.files.get("img")
    if f is None or not f.filename:
        return "请选择图片", 400
    ext = Path(f.filename).suffix.lower()
    if ext not in (".jpg", ".jpeg", ".png", ".bmp"):
        return "请上传 jpg / png / bmp 图片", 400
    name = uuid.uuid4().hex + ext
    src = UPLOAD / name
    f.save(src)
    out = UPLOAD / ("out_" + name)
    model(str(src))[0].save(filename=str(out))
    return render_template_string(PAGE, result=out.name)


@app.get("/result/<name>")
def result(name):
    return send_file(UPLOAD / name)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
