import os
import sys
from pathlib import Path
import webview

if getattr(sys, "frozen", False):
    base_dir = sys._MEIPASS
else:
    base_dir = os.path.dirname(os.path.abspath(__file__))

html_path = os.path.join(base_dir, "gta6_hk_client.html")
html_url = Path(html_path).as_uri()

webview.create_window(
    "GTA VI - 香港區預載啟動器",
    url=html_url,
    width=1280,
    height=720,
    resizable=False,
)
webview.start()
