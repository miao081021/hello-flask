# 开发日志（devlog）

> 约定：纸质本记概念和图，这里记"解决过的关键问题 + 跑通的配置步骤 + 面试能讲的故事"。每周日搬运一次。

## 起点快照（2026-11-26）

**项目状态（hello-flask）：**
- 已完成路由：`/`、`/user/<name>`、`/about`、`/sum/<a>/<b>`、`/api/time`
- 已掌握：路由注册、动态路由参数、f-string、int() 类型转换、debug 模式区别、端口占用
- 进行中：第三关上半 —— `templates/user.html` + `render_template()`（已理解原理，待跑通）
- 待做：第三关下半（表单 /form + /greet）、第四关（SQLite 留言板）
- 还没搞懂的：装饰器 `@` 的完整原理（只会用）、`Flask(__name__)` 细节（记了结论）

**BOSS 直聘 HR 给的差距清单（2026-11-26，胡圪龙/南通龙记）：**
1. 数据库 ❌ —— 当前最大缺口 → 第四关就开始补
2. 消息队列 ❌ —— 大二再碰
3. Agent 技术栈（langchain 等）❌ —— 寒假 Agent 试水时补
4. 前端只会裸 HTML —— 知道现代前端是 Vue/React 即可，暂不深钻
5. 结论：不建议现在找实习，沉淀半年 —— 认同，按计划走

## 问题记录（格式：现象 → 原因 → 解法）

- 2026-11-23 运行 tiaozhan.py 显示的还是 app.py 的旧页面 → 5000 端口被旧服务器占用 → 停掉旧的，或新项目用 port=5001
- 2026-11-23 `/sum/12/34` 拼接成 "1234" → URL 参数永远是字符串 → `int()` 转换后再加
- （以后遇到报错，完整报错当场复制到这里，本子上只写一句话总结）

## 里程碑 / 迭代记录

- **2026-12-06 部署上线**（简历素材成立）：发布为在线应用 https://hello-flask-board.app.workbuddy.host/?sharecode=KOB4T35MWG
  - 生产三课：`debug=True` 自带网页调试器 = 任何人可执行代码的安全漏洞，上线必须关；`app.run()` 是开发玩具，生产换 **waitress**；监听 `0.0.0.0` + 读环境变量 `PORT`
  - 新增 `run_server.py`（生产入口）、`requirements.txt`（依赖清单）
  - 面试能讲：改代码 → 本地验收 → 部署 → 线上验证 的完整循环；重新发布链接不变、但**每次发布都是新数据库**
- **2026-12-06 昵称功能**：Message 加 `name` 列 → `/add` 收双字段 → 表单加输入框 → 显示改「昵称：内容（时间）」
  - 关键坑：`create_all()` **不改旧表** → 删 `instance/message.db` 重建。寒假学 MySQL 后用 ALTER / 迁移正规化
  - 拼错 `palceholder` 自己查出来了（拼写自查：逐个字母念）
- **2026-12-06 页面皮肤**：`<style>` 蓝色渐变 + 半透明白卡片 + `.msg` 留言条 + 按钮 `:hover`
  - 三对应：选择器 `{给谁穿 : 穿什么}`、`class` 是 HTML 与 CSS 的接头暗号、`:hover` 是状态
  - 遗留：缺 `<meta name="viewport">`，手机端会按 980px 缩放导致字小（待补）
- **2026-12-06 手机访问验证**：iPhone UA 实测首页 200 / 发留言 302 / 电脑端刷新可见 → 跨设备共用云端同一份 `message.db`
- **2026-12-07 删除权限口令版（练兵，28min）** ✅ 已验收：只有输对口令才能删留言
  - 三处改动：`import os` + `ADMIN_KEY = os.environ.get("ADMIN_KEY", "本地测试用")`；`/delete/<id>` 改 `methods=["POST"]` 并在**删除操作之前**校验 `request.form.get("key") != ADMIN_KEY` → `return "无权限", 403`；`board.html` 里 `<a>` 换成带 `<input type="password" name="key">` 的小表单
  - 三关实测：GET `/delete/1` → **405**；POST 错口令 → **403**；POST 对口令 → 302，数据库里 id=1 已消失
  - **核心认知**：权限校验必须在后端。藏按钮 = 假安全（别人直接敲 URL 照样删）；口令这种敏感数据不能走 GET（会留在浏览器历史和日志里）
  - **口令从哪来**：`os.environ.get(第二个参数)` 是默认值——没设环境变量时口令就是「本地测试用」。换自己的口令用 `export ADMIN_KEY="xxx"` 再启动，**不要改代码里的默认值**（公开 GitHub 仓库会泄露）
  - 排错两个：`if` 漏冒号（Java 写惯 `{}`，Python 用 `:`）；`import os` 忘了写且 `ADMIN_KEY` 放在 import 之前 → Python **自上而下边读边执行**，用之前必须先导入
  - 非阻塞瑕疵：`<form>` 套在 `<p>` 里不合规范；`.msg a` 那条 CSS 因 `<a>` 被删而失效，改成 `.msg form` 才恢复靠右
  - 真·「只有我」= 登录 + Session → 小京东登录注册模块，寒假/3 月做
- **2026-12-24 权限版正式上线** ✅
  - 修掉上面两条瑕疵：`<p class="msg">` 改成 `<div class="msg">`（`<form>` 不能嵌在 `<p>` 里，浏览器会自动提前闭合 `<p>` 导致布局错位）；`.msg a` 改 `.msg form` 让删除表单靠右；补 `<meta name="viewport">`；口令框加 `placeholder="管理口令"`
  - `board.py`：`/delete/<int:id>` 让 Flask 自己拦掉非数字 id；`Message.query.get(id)` 改 `db.session.get(Message, id)` 消除弃用警告，查不到返回 404
  - 本地四关实测全过：GET 405 / 错口令 403 且留言还在 / 对口令 302 且留言消失 / 首页显示 password 表单
  - GitHub 提交 + 更新线上分享链接（重新发布 = 新数据库，旧留言清空）
