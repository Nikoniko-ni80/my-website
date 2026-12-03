# SAP STAR 2026 面试准备

> 依据：SAP 宣讲会 PPT（STAR China Skills-led Recruitment）
> 岗位：Application Engineer Intern（成都）

---

## 一、SAP 到底在考什么

宣讲会那页写得很清楚，四轮考察点：

| 环节 | 时长 | 考察点 |
|---|---|---|
| Resume Screening | — | 毕业年份、学校、专业 |
| Tele-Interview / Online Assessment | 电话 | 沟通、协作、**学习敏捷度**、动机、承诺、**语言** |
| **Group Interview** | **90~120 分钟** | **客户导向、技术、沟通、协作、解决问题、创造性思维、AI Literacy** |
| Pre-offer Communication | — | — |

**跟国内大厂最大的区别：**

1. **不考算法题**（至少不是重点）
2. **群面占大头**，90~120 分钟，是小组讨论 + 业务面试
3. **AI Literacy 被单独圈出来了**（PPT 上手动标记的）——这是你的主场
4. **语言**是明确考察项，可能突然切英文

---

## 二、群面怎么打（最关键的一环）

### SAP 群面的典型形态

给一个**业务场景**（通常是企业软件相关，比如"客户要上线一套系统，遇到 XX 问题"），小组讨论出方案，然后汇报。

**它不看谁说得最多，看：**

- 有没有把**客户的需求**放在前面（Customer Orientation）
- 有没有**拉着别人一起说**（Collaboration）
- 有没有提出**别人没想到的角度**（Creative Thinking）
- 有没有把讨论**收敛成结论**（Problem Solving）

### 三个能直接用的动作

**① 开场抢"框架"，不抢观点**

```
"我建议我们先明确一下：客户的核心诉求是什么、有哪些约束条件、
 再分头想方案，最后收敛成一个可执行的建议。时间大概 XX 分钟，可以吗？"
```

这一段同时命中**结构、协作、时间管理**。

**② 中途做"串联者"，不做"演讲者"**

```
"刚才小李提到的成本问题，我觉得可以和张三说的上线周期放在一起看——
 因为如果周期紧，可能要先上核心模块。"
```

**这叫"把别人的点接起来"，是 SAP 最看重的 Collaboration。**

**③ 结尾做"收敛"，不做"补充"**

```
"我总结一下我们组的结论：核心目标是 A，方案分两步，第一步 B，第二步 C，
 风险是 D，建议先做一个小范围试点验证。有没有补充？"
```

### 不要做的事

- 抢话、打断别人
- 一个人讲 5 分钟
- 空谈"我觉得应该以客户为中心"，但说不出具体怎么做
- 全程不说话（会被直接淘汰）

---

## 三、AI Literacy 怎么体现（你的杀手锏）

SAP 宣讲会专门圈了 "AI Literacy"，而你有**真东西**：

### 一段能直接说的话

> 我自己搭了一个 AI 助手，接了 DeepSeek 的流式接口，做了多轮会话的存储，
> 最近在做一个 RAG 检索——把站内 38 篇文章切成 2900 多块，
> 用户提问时检索最相关的几段喂给模型，回答会带出处。
>
> 做的过程中最大的体会是：**大模型不是万能的，它会一本正经地编。**
> 所以真正落地的关键不是"能不能调通 API"，而是**怎么给它可靠的依据、
> 怎么控制成本、怎么衡量效果**——我为此写了一套 25 条问题的评测。

### 为什么这段话对 SAP 有效

- 它对应 **AI Literacy**：不只是会用，还知道边界
- 它对应 **Customer Orientation**：企业客户最怕 AI 胡说，你已经在解决这个
- 它对应 **Problem Solving**：有数字（92% 命中率）

### 如果被问"你觉得 AI 在企业软件里能干什么"

三句话：

1. **重复性文档工作**：合同、报表、知识库问答
2. **辅助决策**：把散落的数据汇总成人能看懂的建议
3. **降低使用门槛**：让不会用系统的员工用自然语言操作

**但一定要补一句**：涉及钱和不可逆操作的，AI 只能给建议，最后一步要人确认。

---

## 四、英文自我介绍（背下来）

```
Good morning. My name is Ke Li. I'm a third-year Software Engineering
student at UESTC, graduating in 2028.

Over the past year I built and deployed a full-stack blog community
on my own — FastAPI on the backend, Vue 3 on the frontend, MySQL, Redis,
RabbitMQ, all running in Docker on a cloud server.

Recently I've been working on an AI assistant for the site: streaming
responses, multi-turn conversation storage, and a retrieval system that
lets the model answer questions based on my own articles, with citations.

I'm interested in SAP because I want to see how AI is applied to real
enterprise workflows — not demos, but systems that companies actually
depend on. I'm comfortable reading English documentation and I'd be glad
to work in an international team.

Thank you.
```

**注意**：把 "third-year" 换成你到时候的实际年级；其余不用改。

**练习方法**：念 10 遍，掐表控制在 60~75 秒。

---

## 五、常见问题 + 答题框架

### 「为什么选 SAP？」

```
三层：
① 企业级软件：我做的是面向个人用户的网站，想看看面向企业的系统怎么做
   ——稳定性、权限、审计这些要求高一个量级
② STAR 轮岗：能在不同角色间轮，对新人来说比固定岗位成长快
③ 成都是我的目标城市，团队在成都
```

**别只说"SAP 是 500 强"** ——人人都这么说。

### 「你最大的缺点是什么？」

**要选真实的、但不致命的，并且给改进动作：**

```
我一开始太依赖 AI 工具，看懂了就当会了。
后来发现面试手写代码会露馅，所以我给自己定了规矩：
每个核心函数讲完之后，关掉参考代码自己重写一遍。
```

**这个答案好在：诚实 + 有反思 + 有行动。**

### 「遇到和你意见不合的同事怎么办？」

```
先问清楚他为什么这么想——通常冲突是因为掌握的信息不一样。
如果还是不一致，看有没有办法用小的验证来定，
比如做一个原型、或者查一下线上数据。
```

### 「你能实习多久？」

**SAP 要求至少 12 个月、每周 4 天以上。** 你要给明确承诺：

```
我可以保证每周四天以上，持续 12 个月以上，学校和导师那边我能协调。
```

**含糊回答会被直接扣分。**

---

## 六、技术面会问什么

SAP 的 Application Engineer 偏**开发 + 客户实施**，不会深挖八股，但会问：

1. **介绍一下你的项目**（用 60 秒版）
2. **数据库怎么设计的**（表、索引、外键）
3. **遇到的最难的问题**（三个坑里挑一个）
4. **前后端怎么联调的**（接口定义、字段对齐）
5. 可能问一点 **SQL**（手写一个 join 或 group by）

**准备一个能画出来的东西**：比如评论表的 root 设计，纸上能画清楚。

---

## 七、反问环节

**问这三个：**

1. Application Engineer 在 SAP 的日常工作是什么样的？和纯后端开发有什么区别？
2. 团队现在有没有在用 AI 相关的工具或产品？
3. STAR 轮岗一般会轮几个岗位？

**不要问**：转正率、加班、薪资（第一轮）。

---

## 八、面试前检查清单

- [ ] 英文自我介绍能背，60~75 秒
- [ ] 60 秒中文项目自述能背
- [ ] AI Literacy 那段能讲（带数字）
- [ ] 群面三个动作心里有数：开场定框架 / 中途串联 / 结尾收敛
- [ ] 能答"为什么选 SAP"
- [ ] 能答"缺点"和"意见不合"
- [ ] 实习时间承诺明确
- [ ] 三个技术坑能讲
- [ ] 反问三个问题
- [ ] 网站能打开，AI 能演示
