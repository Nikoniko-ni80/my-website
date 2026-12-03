# 项目背景（新会话先读这份）

> 这份文件是给"新开的 Claude Code 窗口"看的交接文档。
> 读到它说明你在同一个项目里工作，请先了解现状再动手。

---

## 一、我是谁 / 在做什么

李可，电子科技大学软件工程（互联网+）大三，2028 年 6 月毕业。
正在找后端 / AI 应用方向的实习，同时在学 AI Agent 开发。

**当前目标（按优先级）：**

1. 找实习：华为 AI 应用工程师（云计算）、绿盟科技 Python 开发实习
2. 继续把站内 AI 助手做深：RAG、工具调用、上下文工程
3. 学习：Hello-Agents 相关章节 + 面试八股

---

## 二、项目是什么

一个**前后端分离的博客社区**，已上线。

- 线上：https://like6657.cn （备用 IP：http://106.52.72.108）
- 源码：https://github.com/Nikoniko-ni80/my-website
- 功能：注册登录、Markdown 写作、评论（两级楼中楼）、点赞、收藏、关注 Feed、私信（WebSocket）、通知（SSE）、付费文章、站内余额、**AI 助手**

技术栈：

```
后端  FastAPI + SQLAlchemy + MySQL 8.0 + Redis + RabbitMQ
前端  Vue 3 + Vite
部署  Docker Compose（mysql / redis / rabbitmq / backend / frontend）+ Nginx + HTTPS
```

---

## 三、目录结构

```
我的项目/
├── myapp/                  后端
│   ├── main.py             入口，挂载所有 router
│   ├── models.py           ORM 模型（一张表一个类）
│   ├── schemas.py          Pydantic 请求/响应格式
│   ├── database.py         engine / SessionLocal / get_db
│   ├── dependencies.py     get_current_user（JWT 鉴权）
│   ├── cache.py            Redis：热榜 ZSET、计数、缓存
│   ├── mq.py               RabbitMQ：延迟队列、死信、消费者
│   ├── ws.py               WebSocket 私信推送（内存连接表）
│   ├── sse.py              SSE 通知
│   ├── routers/            各业务路由（articles/messages/ai/...）
│   └── ai/                 AI 模块
│       ├── client.py       调 DeepSeek 流式接口
│       ├── tools.py        工具层：search_articles / search_knowledge
│       ├── agent.py        ReAct 循环（解析 Action → 执行 → 回填 Observation）
│       └── rag.py          切块 + 检索（jieba 分词 + IDF 加权）
├── myapp-frontend/         前端
│   └── src/components/     各页面（AiPage.vue / MessagesPage.vue / ...）
├── deploy/                 MySQL 初始化、证书
├── docker-compose.yml
├── AI冲刺14天计划.md        学习计划
├── 面试要点/                面试材料（见下）
└── CLAUDE.md               本文件
```

---

## 四、怎么跑起来（本地）

```bash
# 1. 启动本地 MySQL（Windows 服务已停用时）
#    双击 myapp/start_mysql.bat，或：
"C:/Users/qi/mysql/bin/mysqld.exe" --basedir="C:/Users/qi/mysql" --datadir="C:/Users/qi/mysql/data"

# 2. 后端（端口 8000）
cd myapp && python -m uvicorn main:app --port 8000

# 3. 前端（端口 5173，被占会自动 +1）
cd myapp-frontend && npm run dev
```

**环境变量**：`myapp/.env` 里有 `AI_API_KEY` / `AI_MODEL` / `AI_BASE_URL`，不进 git。

**数据库连接**：`mysql+pymysql://root:123456@localhost/myapp_db`（本地）/ `mysql:3306`（容器内）。

---

## 五、线上部署方式

```bash
# 本地改完
git add -A && git commit -m "..." && git push origin main

# 服务器（ubuntu@106.52.72.108，密钥 ~/.ssh/myblog_ed25519）
cd /opt/myblog
git fetch origin main && git reset --hard origin/main
sudo docker compose up -d --build backend frontend
```

服务器上的 `.env` 和证书不在 git 里，`reset --hard` 不会覆盖它们。

---

## 六、AI 部分现在做到哪了（重要）

```
✅ 流式对话（SSE）
✅ 多轮会话持久化：ai_conversations + ai_messages 两张表
✅ ReAct 工具调用：模型输出 Thought/Action → 后端解析 → 执行 → Observation 回填，最多 5 轮
✅ 两个工具：search_articles（标题+摘要）、search_knowledge（正文片段+出处）
✅ RAG 检索：38 篇文章 → 2909 块，jieba 分词 + IDF 加权，取 Top-4
✅ 出处展示：回答里带《标题》(id=x)，前端渲染成可点链接
✅ 评测：25 条问题，Top-1 命中 92%，Top-4 100%
⬜ 上下文压缩：现在只有"最近 10 条"滑动窗口，没有摘要
⬜ 向量检索：用的是关键词，没有 embedding
⬜ 可观测性：没有请求日志/耗时统计
⬜ CI/CD：还是手动 pull + rebuild
```

**关键设计取舍（面试要讲）**：

- 不用向量检索：DeepSeek 无 embedding 接口，2909 块全扫 0.3 秒，瓶颈不在这
- 检索工具化：模型自己决定查不查（工具式 RAG），不是每次请求都强制检索
- 手写 ReAct 而不用 LangChain：单 agent + 少量工具，框架抽象反而增加调试成本

---

## 七、文档索引（需要背景时读这些）

| 文件 | 内容 |
|---|---|
| `面试要点/AI面试.md` | AI/Agent/RAG 面试要点、数字、追问答案 |
| `面试要点/简历追问清单.md` | 47 个简历追问，按简历逐条对应 |
| `面试要点/SAP面试准备.md` | SAP STAR 群面、英文自我介绍、常见问题 |
| `面试要点/SAP自我展示-10分钟.md` | 10 分钟自我展示讲稿 |
| `面试要点/我的简历-面试准备.md` | 60 秒自述、风险点、三个坑 |
| `AI学习/AI 术语全解（最终稿）.md` | 术语表：LLM/Transformer/token/RAG/训练全流程 |
| `AI学习/AI 基础速览（8·9·11章）.md` | RAG、上下文工程、模型训练的原理版 |
| `AI学习/第一篇~第四章 *.md` | 精读笔记（第一章、第三章、第四章） |
| `AI冲刺14天计划.md` | 学习计划与阅读路径 |

**桌面 `面试/` 目录**：华为、绿盟、SAP 三个子文件夹，各有对应版本简历。

---

## 八、和我（李可）的工作约定 ⚠️

**这些是硬要求，别违反：**

1. **一次只讲一小段**，讲完停下等确认。不要一口气倒完。
2. **用大白话讲**，别堆术语。他说"听不懂"就换说法，别重复原话。
3. **每个文件讲完，让他关掉代码自己重写一遍**，我只审阅。
4. **不要替他安排时间**、不要催他休息、不要建议"今天到这儿"。
5. **不要留一次性脚本**在项目里，跑完立刻删。
6. **只聊天时不要翻他项目文件**；要改代码时才读。
7. **代码标识符和标点用英文**，中文只出现在注释和聊天里。
8. 改动前如果文件被 Word/编辑器占用，先让他关掉再存。

---

## 九、已知的坑

- **本地 MySQL 常被关掉**：连不上就先启动 `C:/Users/qi/mysql/bin/mysqld.exe`
- **Word 会锁 .docx**：改简历前让他关闭文件，否则 PermissionError
- **VSCode 有旧缓冲**：我改完文件他看不到，让他 Revert File，别按保存覆盖
- **前端端口**：5173 被占会自动换 5174，看日志确认
- **热榜空**：Redis 里存的是文章 id，删文章后要重建 `hot:raw`
