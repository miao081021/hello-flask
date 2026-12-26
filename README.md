# hello-flask 留言板

我的第一个 Flask Web 后端项目。解决两个问题：多人发表留言，以及**只有管理员能删除留言**。

## 功能

- 发表留言：昵称 + 内容，时间自动记录，SQLite 持久化
- 权限删除：删除请求必须 POST，且携带正确口令（通过环境变量 `ADMIN_KEY` 注入），否则返回 403；直接 GET 访问删除地址返回 405

## 技术点

- Flask + Flask-SQLAlchemy + SQLite
- Jinja2 模板渲染（`{% for %}` 循环渲染留言列表）
- waitress 作为生产 WSGI 服务器（替代开发用的 `app.run()`）
- 敏感信息（口令）不写死在代码里，用 `os.environ.get("ADMIN_KEY", ...)` 从环境变量读取——代码在公开仓库，密码不能跟着泄露

## 本地运行

```
pip install -r requirements.txt
python board.py        # 开发模式，http://127.0.0.1:5002
```

## 上线地址

https://hello-flask-board.app.workbuddy.host/?sharecode=KOB4T35MWG

## 开发日志

见 [devlog.md](devlog.md)，记录了部署三课（debug 漏洞 / waitress / 0.0.0.0+PORT）、create_all 不改旧表的坑、权限校验的设计取舍等。
