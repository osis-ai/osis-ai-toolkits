---
name: osis-screenshot
description: 截图查看 OSIS 模型：切视角、只显示某几根钢束、放大到某个位置。建模或修改几何、钢束后想看看实际效果，用户说"截个图""看看模型""图上不对"，或要核对线形、截面、边界位置时使用。
---

# OSIS 截图

只改画面，不改模型。先看 OSIS 界面开没开：

- **开着**：用 OSIS 自带截图，看到的和用户屏幕上一样。
- **没开（求解器模式）**：求解器没有画面，自带截图不报错，但不会生成图片。用下面的"模型预览"。

## OSIS 自带截图

用 `execute_python` 截图（要传 `instance_id` 的，传界面实例的 ID），再用读文件的工具打开图片看：

```python
import os
from PIL import Image
from pyosis import OSISEngine
e = OSISEngine(); d = e.display

def shot(name):
    p = os.path.join(e.project.get_directory(), "image", name + ".jpg")
    if os.path.exists(p): os.remove(p)      # 免得截图没成功却看到旧图
    d.capture(p)
    if not os.path.exists(p): raise RuntimeError("没有生成图片")
    print(p); return Image.open(p).size     # 宽, 高(像素)

shot("ai_0")            # 先截当前画面，记住原来显示了什么，用完照着恢复
d.set_plsm(1)           # 显示截面实体；0 = 只显示轴线
d.set_view("front")     # front 立面 / top 平面 / right 侧面 / standard 轴测；每次都回到全桥
shot("ai_front")
```

### 放大到某个位置

全桥图上看不出钢束和局部的问题，要放大看。先看全桥图，估计目标在图上的位置：`u` 从左到右 0–1，`v` 从上到下 0–1，按整张图算，包括右侧信息栏。再执行一次，`shot` 照抄上面的：

```python
u, v, k = 0.41, 0.35, 25    # 看钢束细部一般要 20 倍以上
d.set_view("front")
W, H = shot("ai_front")
d.set_view("move", (0.5 - u) * W, (v - 0.5) * H)   # 把目标移到图片中心
d.set_view("zoom", k)                              # 以图片中心放大 k 倍
shot("ai_zoom")
```

- `move` 的单位是像素，x 正向右，y 正向上。先移动再放大，顺序不能反。
- `move` 和 `zoom` 会在上一次的基础上累加，重新 `set_view("front")` 才归零。每次都从切视角开始。
- 立面图上从左到右就是 X 坐标：已知两个节点的 X 和它们在图上的位置，就能按比例算出目标的 `u`。

### 只看某几根钢束

钢束名称标签会叠在一起，先全部隐藏，再显示要看的几根：

```python
d.disp_ctrl("td", "all", "all", 0)
d.disp_ctrl("td", "all", ["Z6L", "Z8L"], 1)
```

边界用 `"bc"`，荷载用 `"lg"`，写法相同。

### 用完恢复

照 `ai_0` 恢复钢束、边界、荷载和截面实体的显示，再 `d.set_view("standard")`。原来放大的视角恢复不了，告诉用户一声。

## 模型预览

需要 `show_model` 和浏览器工具，缺一个就用不了，请用户打开 OSIS 界面。

1. 取网址：求解器执行 `<项目目录>/py/` 下的文件后，结果里的 `model_view.url`；或 `show_model(project="<项目目录>")` 返回的 `url`。
2. 网址后面加参数定画面，用浏览器工具打开，等模型出来再截图：
   - `&view=front`：视角，可选 `iso` `front` `top` `right`
   - `&box=152,166,159.2,161.8`：放大到 X 152–166、Z 159.2–161.8（m）；只写前两个数就只限 X
   - `&tendons=Z6L,Z8L`：只画这几根钢束
3. 模型改过就重新取一次网址，旧页面可能还是改之前的。

## 看图

- 自带截图里可能叠着内力、应力等结果图，那些彩色折线不是模型。没有关闭或切换结果图的接口，挡住时请用户在 OSIS 里切回模型。
- 看到可疑的地方，不管是节点、截面、边界、荷载还是钢束，先读回模型里的实际数据核对，不要只凭图下结论。钢束的实际线形点用 `e.tendon.shape.get("Z6L").glb_points` 读。
- 核对后确实有问题，就直接告诉用户，写清是哪个对象、在什么位置、应该是多少、实际是多少，以及原因：
  - 建模数据错了：说明错在哪，改脚本后写回，再截图确认。
  - 建模数据没错，但 OSIS 生成或显示得不对：说明这是 OSIS 的问题，请用户反馈给开发。不要为了让图好看去改设计参数。
  - 判断不了原因：也如实说，不要略过。
