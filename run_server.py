# 生产入口:用 waitress 服务器跑留言板(开发时用 board.py,上线用这个)
import os
from board import app
from waitress import serve

# 云平台会通过环境变量 PORT 告诉我们该监听哪个端口,本地默认 8080
port = int(os.environ.get("PORT", 8080))

print(f"留言板生产服务器启动: http://0.0.0.0:{port}")
serve(app, host="0.0.0.0", port=port, threads=8)
