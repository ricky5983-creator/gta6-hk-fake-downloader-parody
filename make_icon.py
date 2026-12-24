from collections import deque
import os
from PIL import Image

src = next((f for f in ("icon.png", "icon.jpg", "icon.jpeg", "icon.webp") if os.path.exists(f)), None)
if not src:
    raise FileNotFoundError("搵唔到 icon.png，請確認圖標已改名並擺喺同一個資料夾。")

img = Image.open(src).convert("RGBA")
w, h = img.size
px = img.load()

# 從四隻角開始移除外圍白底，令圓角圖標喺 Windows 桌面變透明邊
q = deque([(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)])
visited = set(q)
while q:
    x, y = q.popleft()
    r, g, b, _ = px[x, y]
    if r > 235 and g > 235 and b > 235:
        px[x, y] = (0, 0, 0, 0)
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in visited:
                visited.add((nx, ny))
                q.append((nx, ny))

# 裁走多餘透明邊界，保持正方形置中
bbox = img.getbbox()
if bbox:
    cropped = img.crop(bbox)
    side = max(cropped.size)
    square = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    square.paste(cropped, ((side - cropped.width) // 2, (side - cropped.height) // 2))
    img = square

img.save("icon.ico", format="ICO", sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])
print("成功建立 icon.ico！")
