#!/usr/bin/env python3
"""从站内主稿裁出公众号版：重新编号角标、只留实际引用到的参考链接，再转成 gzh 稿件。

用法：python3 build-wechat.py [源文件] [--out <gzh 稿件路径>]
默认源文件：/root/code/project/huihao.github.io/drafts/cross-session-spec-handoff/wechat-source.md
"""
import re
import subprocess
import sys
from pathlib import Path

SRC = Path(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--")
           else "/root/code/project/huihao.github.io/drafts/cross-session-spec-handoff/wechat-source.md")
GZH = Path("/root/code/opc/gzh")
OUT = GZH / "content/2026-11/2026-11-29-深度-新开一个会话需求要写成什么样才接得上.md"
TMP = Path("/tmp/wechat-source-renumbered.md")

text = SRC.read_text(encoding="utf-8")
front, body = text.split("---", 2)[1], text.split("---", 2)[2]

main, refpart = body.split("## 参考链接", 1)
old2line = {}
for line in refpart.split("\n"):
    m = re.match(r"- \*\*\[(\d+)\]\*\* (.*)$", line.strip())
    if m:
        old2line[int(m.group(1))] = m.group(2)

order = []
for m in re.finditer(r"<sup>(\d+)</sup>", main):
    n = int(m.group(1))
    if n not in order:
        order.append(n)
missing = [n for n in order if n not in old2line]
if missing:
    raise SystemExit(f"参考链接缺少编号：{missing}")

newmap = {old: i + 1 for i, old in enumerate(order)}
main = re.sub(r"<sup>(\d+)</sup>", lambda m: "<sup>%d</sup>" % newmap[int(m.group(1))], main)
refs = ["## 参考链接", ""] + ["- **[%d]** %s" % (newmap[old], old2line[old]) for old in order]
TMP.write_text("---" + front + "---\n" + main + "\n".join(refs) + "\n", encoding="utf-8")

print(f"引用来源 {len(order)} 条，角标重排完成 -> {TMP}")

subprocess.run([sys.executable, "scripts/import-blog-post.py", str(TMP),
                "--out", str(OUT),
                "--cover", "assets/cover-cross-session-handoff.png",
                "--author", "Kimi",
                "--read-original", "https://bio.wuhh.cc/2026/11/29/cross-session-spec-handoff.html",
                "--digest", "换会话最容易丢的是状态、硬约束和证据。把交接物写进文件，每条结论标出处与有效期，新会话才接得住。",
                "--tags", "AI,AI Coding,大模型,开发流程,团队协作,上下文工程,跨会话交接",
                "--title", "新开一个会话，需求要写成什么样才接得上"], cwd=GZH, check=True)

converted = OUT.read_text(encoding="utf-8").split("---", 2)[2]
print("raw 字符 %d（微信上限 20000）" % len(converted))

# CTA 只能在转换之后追加，且放在末尾分隔线之前（AGENT.md 附录 B）
full = OUT.read_text(encoding="utf-8").rstrip("\n")
if "回复关键词" not in full:
    full += "\n\n**回复关键词「交接」领取这份交接物模板（Markdown 版）。**\n\n---\n"
    OUT.write_text(full, encoding="utf-8")
    print("已追加 CTA")
