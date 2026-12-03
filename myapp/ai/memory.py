# ============================================================
# ai/memory.py —— 上下文压缩 (把老对话压成一段摘要)
# ============================================================
# 【解决什么问题】
#   以前只带"最近 10 条", 聊到第 12 句时, 第一句里说的"我在做博客站"
#   就永远丢了。用户再说"接着刚才那个", 模型一脸懵。
#
# 【做法】
#   消息够多时, 把"较早的那批"交给模型压成一段摘要, 存在会话表上。
#   拼 prompt 时: 系统提示词 + 【之前的对话摘要】 + 最近 N 条原文
#
# 【为什么不每次请求都压缩】
#   压缩要额外调一次模型(费钱费时), 所以攒够一批才做一次。
#   一次压缩 8 条左右, 开销摊薄到多轮对话里可以接受。
#
# 【每次压缩什么范围】
#   只压缩"上次压缩之后、且不在最近 N 条里"的消息。
#   已压缩过的用 summary_until_id 记住, 不会重复压。
# ============================================================
import logging

from ai.client import AIError, chat_stream
from models import AiMessage

logger = logging.getLogger("ai.memory")

KEEP_RECENT = 10        # 最近多少条保留原文 (跟原来拼 prompt 的条数一致)
SUMMARIZE_BATCH = 8     # 攒够多少条"未压缩的旧消息"就压一次
MAX_SUMMARY_CHARS = 400  # 摘要最多多长 (太长就失去压缩意义了)

SUMMARY_PROMPT = """你在压缩一段对话历史, 供后续继续对话使用。

请输出一段不超过 300 字的中文摘要, 只保留:
- 用户的身份和正在做的事 (项目、技术栈、目标)
- 已经确认的结论、决定、数字
- 尚未完成的待办

不要评价、不要寒暄、不要分点罗列过多细节。如果给了"已有摘要", 把它和新内容合并。"""


async def _summarize(old_summary: str, batch: list[AiMessage]) -> str:
    """调模型把一批旧消息压成摘要。失败就返回原文摘要(不阻断对话)。"""
    lines = []
    for m in batch:
        role = "用户" if m.role == "user" else "助手"
        text = " ".join((m.content or "").split())[:300]
        lines.append(f"{role}: {text}")

    user_content = ""
    if old_summary:
        user_content += f"【已有摘要】\n{old_summary}\n\n"
    user_content += "【新的对话内容】\n" + "\n".join(lines)

    messages = [
        {"role": "system", "content": SUMMARY_PROMPT},
        {"role": "user", "content": user_content},
    ]

    parts = []
    try:
        async for piece in chat_stream(messages, max_tokens=400, temperature=0):
            parts.append(piece)
    except AIError:
        logger.exception("压缩摘要失败, 保留旧摘要")
        return old_summary

    text = "".join(parts).strip()
    if not text:
        return old_summary
    return text[:MAX_SUMMARY_CHARS]


async def maybe_refresh_summary(conv, db) -> str:
    """需要的话更新会话摘要, 返回最新摘要(可能没变)。

    调用时机: 每轮对话开始、拼 prompt 之前。
    出错不抛异常 —— 摘要只是优化, 不能因为它挂了就让对话失败。
    """
    try:
        rows = (
            db.query(AiMessage)
            .filter(AiMessage.conversation_id == conv.id)
            .order_by(AiMessage.id.asc())
            .all()
        )
        # 上次压缩之后产生的消息
        fresh = [m for m in rows if m.id > (conv.summary_until_id or 0)]
        # 最近 KEEP_RECENT 条要保留原文, 只能压更早的
        older = fresh[:-KEEP_RECENT] if len(fresh) > KEEP_RECENT else []
        if len(older) < SUMMARIZE_BATCH:
            return conv.summary or ""

        new_summary = await _summarize(conv.summary or "", older)
        conv.summary = new_summary
        conv.summary_until_id = older[-1].id
        db.commit()
        logger.info("会话 %s 摘要更新到消息 %s", conv.id, conv.summary_until_id)
        return new_summary
    except Exception:
        logger.exception("更新会话摘要失败, 本次使用旧摘要")
        db.rollback()
        return getattr(conv, "summary", "") or ""
