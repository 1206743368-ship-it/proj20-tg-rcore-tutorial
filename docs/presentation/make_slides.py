#!/usr/bin/env python3
"""Generate the proj20 presentation (slides.pptx) with python-pptx.

Usage: python make_slides.py
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

NAVY = RGBColor(0x14, 0x2A, 0x4C)
BLUE = RGBColor(0x2E, 0x6D, 0xB4)
LIGHT = RGBColor(0xF4, 0xF8, 0xFC)
GREY = RGBColor(0x55, 0x64, 0x74)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
ACCENT = RGBColor(0x3A, 0x9D, 0xD8)

SW, SH = Inches(13.333), Inches(7.5)
FONT = "Microsoft YaHei"


def txbox(slide, x, y, w, h, text="", size=18, color=NAVY, bold=False,
          align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    r.font.name = FONT
    return tb


def rect(slide, x, y, w, h, fill, line=None):
    from pptx.enum.shapes import MSO_SHAPE
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
    sh.shadow.inherit = False
    return sh


def new_slide(prs, page_no, title=None):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    # background
    bg = s.background.fill
    bg.solid()
    bg.fore_color.rgb = LIGHT
    rect(s, 0, 0, SW, Inches(0.14), NAVY)
    if title is not None:
        txbox(s, Inches(0.7), Inches(0.45), Inches(12), Inches(0.7), title,
              size=32, color=NAVY, bold=True)
        rect(s, Inches(0.7), Inches(1.2), Inches(1.2), Inches(0.05), ACCENT)
    # footer
    txbox(s, Inches(0.7), Inches(7.05), Inches(8), Inches(0.3),
          "鲸小韵 OS 闯关环境 · proj20 · 2027-01-02", size=10, color=GREY)
    txbox(s, Inches(12.1), Inches(7.05), Inches(0.6), Inches(0.3), str(page_no),
          size=10, color=GREY, align=PP_ALIGN.RIGHT)
    return s


def bullets(slide, items, x=Inches(0.85), y=Inches(1.55), w=Inches(11.6), h=Inches(5.2),
            size=20, color=NAVY, space=10):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    first = True
    for item in items:
        if isinstance(item, tuple):
            text, level = item
        else:
            text, level = item, 0
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.level = 0
        p.space_after = Pt(space)
        r = p.add_run()
        r.text = ("• " if level == 0 else "– ") + text
        r.font.size = Pt(size if level == 0 else size - 3)
        r.font.color.rgb = color if level == 0 else GREY
        r.font.name = FONT
        r.font.bold = (level == 0)
    return tb


def add_table(slide, rows, x, y, w, h, col_widths=None, size=15, header=True):
    shape = slide.shapes.add_table(len(rows), len(rows[0]), x, y, w, h)
    table = shape.table
    if col_widths:
        total = sum(col_widths)
        for i, cw in enumerate(col_widths):
            table.columns[i].width = Emu(int(w * cw / total))
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = table.cell(ri, ci)
            cell.text = ""
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            r = p.add_run()
            r.text = str(val)
            r.font.size = Pt(size)
            r.font.name = FONT
            r.font.color.rgb = WHITE if (header and ri == 0) else NAVY
            r.font.bold = header and ri == 0
            if header and ri == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = NAVY
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = WHITE
    return table


def chevron(slide, x, y, w, h, text, fill):
    from pptx.enum.shapes import MSO_SHAPE
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    sh.line.fill.background()
    tf = sh.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.08)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.size = Pt(14)
    r.font.color.rgb = WHITE
    r.font.name = FONT
    r.font.bold = True
    return sh


def main():
    prs = Presentation()
    prs.slide_width = SW
    prs.slide_height = SH

    # 1 cover
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg = s.background.fill
    bg.solid()
    bg.fore_color.rgb = NAVY
    rect(s, 0, 0, SW, Inches(0.2), ACCENT)
    txbox(s, Inches(0.9), Inches(1.5), Inches(11.5), Inches(1.2),
          "鲸小韵 OS 闯关环境", size=54, color=WHITE, bold=True)
    txbox(s, Inches(0.95), Inches(2.9), Inches(11.5), Inches(0.6),
          "2026 操作系统设计赛 · 东北区域赛 · 功能挑战赛道", size=22, color=RGBColor(0xBF, 0xD8, 0xF0))
    txbox(s, Inches(0.95), Inches(3.5), Inches(11.5), Inches(0.6),
          "proj20 · AI 合作的操作系统课教学实验环境", size=22, color=ACCENT, bold=True)
    txbox(s, Inches(0.95), Inches(5.0), Inches(11.5), Inches(0.5),
          "陈明学 · 长春电子科技学院 · 计算机科学与技术", size=20, color=WHITE)
    txbox(s, Inches(0.95), Inches(5.55), Inches(11.5), Inches(0.5),
          "指导教师：郭昕桐、池金阳　｜　2027-01-02", size=18, color=RGBColor(0xBF, 0xD8, 0xF0))

    # 2 one-page
    s = new_slide(prs, 2, "一页看完")
    stats = [("3", "个活跃学习日"), ("5", "个基础实验"), ("159", "测例通过 159/159"),
             ("18", "次 git 提交"), ("50", "道文字题")]
    for i, (num, label) in enumerate(stats):
        x = Inches(0.75 + i * 2.45)
        rect(s, x, Inches(1.7), Inches(2.25), Inches(2.1), WHITE)
        txbox(s, x, Inches(1.95), Inches(2.25), Inches(0.9), num, size=40, color=BLUE,
              bold=True, align=PP_ALIGN.CENTER)
        txbox(s, x, Inches(2.9), Inches(2.25), Inches(0.6), label, size=15, color=GREY,
              align=PP_ALIGN.CENTER)
    bullets(s, ["基础测试 61/61，练习测试 98/98；五章各有一份 base 和 exercise 日志",
                "10 份测试日志 · 8 张通过截图 · 三份每日开发记录 · 两份总结报告",
                "新增：5 张任务卡 · 50 道文字题 · AI 协作协议 · 学习台账 · 自查表"],
            y=Inches(4.3), size=20, space=14)

    # 3 why
    s = new_slide(prs, 3, "为什么是这个环境")
    bullets(s, ["我是谁：大一，OS 零基础，每天约 2 小时",
                "痛点：八章看不过来 · 卡住容易放弃 · 学完不知道自己会不会",
                "三个问题：看什么 → 怎么学 → 怎么知道学会了",
                "四条原则：少即是多 · 小步快跑 · 先想再给 · 证据可查"],
            y=Inches(1.7), size=24, space=22)

    # 4 loop
    s = new_slide(prs, 4, "每天两小时的闭环")
    steps = ["读任务卡\n10 分钟", "自己动手改\n50 分钟", "test.sh\n验收", "提示阶梯\nH1→H3", "写日志\n文字题", "复盘 + git\n提交"]
    for i, t in enumerate(steps):
        chevron(s, Inches(0.55 + i * 2.08), Inches(2.15), Inches(2.0), Inches(1.7), t,
                NAVY if i % 2 == 0 else BLUE)
    bullets(s, ["没过：看提示阶梯 → 回到「自己动手改」",
                "过了：写每日开发日志 → 做文字题 → 复盘三问 → commit & push",
                "证据：docs/process/ 里的日志、截图、git 提交与学习台账"],
            y=Inches(4.3), size=20, space=12)

    # 5 scores
    s = new_slide(prs, 5, "五关与成绩")
    rows = [["章节", "主题", "base", "exercise"],
            ["ch3", "sys_trace · 系统调用计数", "4/4", "7/7"],
            ["ch4", "页表 · trace 重写 · mmap/munmap", "6/6", "16/16"],
            ["ch5", "spawn · stride 调度 · set_priority", "14/14", "17/17"],
            ["ch6", "硬链接 · unlink · fstat", "15/15", "33/33"],
            ["ch8", "线程 · 互斥锁 · 信号量 · 死锁检测", "22/22", "25/25"],
            ["合计", "", "61/61", "98/98"]]
    add_table(s, rows, Inches(0.7), Inches(1.6), Inches(11.9), Inches(4.8),
              col_widths=[1.2, 5.5, 1.5, 1.5], size=16)

    # 6 changes
    s = new_slide(prs, 6, "我把参考教程改成了什么样")
    bullets(s, ["裁：8 章 → 5 章（ch3/4/5/6/8），只做基础实验",
                "重：每章 20–40KB 的 README → 一页纸任务卡",
                "扩：50 道文字题 + 三档提示阶梯 + AI 协作协议 + 台账 + 自查表",
                "改：以「Test PASSED + 自己能讲清」为目标"],
            y=Inches(1.7), size=24, space=22)

    # 7 task card
    s = new_slide(prs, 7, "任务卡：先想，再给提示（ch4 例）")
    bullets(s, ["要带走的三件事 → 先想三分钟 → 闯关步骤 → 提示阶梯 → 常见坑 → 通关标准 → 复盘三问",
                "Q：为什么 ch3 的 trace 到 ch4 就不能用了？",
                "H1 定位：看 clock_gettime 的 translate 怎么写",
                "H2 理解：prot 不是页权限，要补 U、V",
                "H3 收尾：address_space.map(start_vpn..end_vpn, …, flags)",
                "复盘三问：今天改了啥 / 卡在哪 / 重做哪步能更快"],
            y=Inches(1.55), size=18, space=12)

    # 8 hardcore
    s = new_slide(prs, 8, "两个硬核实现")
    rect(s, Inches(0.7), Inches(1.6), Inches(5.85), Inches(4.9), WHITE)
    rect(s, Inches(0.7), Inches(1.6), Inches(0.12), Inches(4.9), BLUE)
    txbox(s, Inches(0.95), Inches(1.75), Inches(5.5), Inches(0.5), "ch6 · 硬链接", size=24,
          color=BLUE, bold=True)
    bullets(s, ["DiskInode 加 nlink；initialize 置 1",
                "目录项 → 同一个 inode；inode 编号反推：\n(block−inode_start)×每块数 + off/size",
                "nlink 归零：clear_size → dealloc_data → dealloc_inode → 目录项左移",
                "build.rs 与内核必须共用本地 easy-fs（128→132 字节）"],
            x=Inches(0.95), y=Inches(2.35), w=Inches(5.4), h=Inches(4), size=15, space=10)
    rect(s, Inches(6.8), Inches(1.6), Inches(5.85), Inches(4.9), WHITE)
    rect(s, Inches(6.8), Inches(1.6), Inches(0.12), Inches(4.9), ACCENT)
    txbox(s, Inches(7.05), Inches(1.75), Inches(5.5), Inches(0.5), "ch8 · 死锁检测", size=24,
          color=BLUE, bold=True)
    bullets(s, ["互斥锁：mutex_owner + mutex_wait，沿持有者链找环",
                "信号量：简化银行家算法（Available / Allocation / Need）",
                "Available = count>0 的部分；Need = wait_queue + 本次请求",
                "Need ≤ Work → Finish → 归还 Allocation；全 Finish 才放行",
                "拒绝时返回 -0xDEAD，不能是 -1"],
            x=Inches(7.05), y=Inches(2.35), w=Inches(5.4), h=Inches(4), size=15, space=10)

    # 9 pitfalls
    s = new_slide(prs, 9, "踩过的坑")
    rows = [["现象", "原因", "解决"],
            ["开机卡住 / StorePageFault", "4KB 计数数组撑爆栈", "启动栈 6→16，调度栈 2→16 页"],
            ["spawn 第 5 个孩子失败", "48M 堆不够", "MEMORY 改成 96M"],
            ["ch6 镜像与内核对不上", "build-dependencies 没改", "两处都指向本地 easy-fs"],
            ["死锁检测把线程挂住", "-0xDEAD 写成了 -1", "按主循环约定返回 -0xDEAD"]]
    add_table(s, rows, Inches(0.7), Inches(1.6), Inches(11.9), Inches(4.4),
              col_widths=[3.4, 3.4, 4.0], size=16)

    # 10 AI
    s = new_slide(prs, 10, "AI 怎么协作")
    bullets(s, ["工具：DeepSeek Harness / DeepSeek 模型（「鲸小韵」）",
                "四条约定：先给现状 → 先看提示 → 一次一步 → 改了必测",
                "我：定路线、终端复跑验收、截图、确认理解、提交",
                "AI：讲解、改代码草稿、跑测试、写记录草稿",
                "AI 也会错：栈溢出、48M、build.rs、返回码 —— 都被测试逮住并写进日志"],
            y=Inches(1.7), size=22, space=18)

    # 11 results + compare
    s = new_slide(prs, 11, "学习效果与三方对比")
    rect(s, Inches(0.7), Inches(1.6), Inches(5.85), Inches(4.9), WHITE)
    txbox(s, Inches(0.95), Inches(1.75), Inches(5.4), Inches(0.5), "学习效果", size=22,
          color=BLUE, bold=True)
    bullets(s, ["0 → 5 章；0 → 159/159 测例；0 → 18 次提交",
                "自评（1–5）：系统调用 1→4，页表 1→4，调度 1→4，文件系统 1→4，并发 1→3，调试 1→4",
                "有用：每天知道做什么；提示迫我先想；日志看得见进度",
                "不够：样本只有我；没有闭卷前测后测"],
            x=Inches(0.95), y=Inches(2.35), w=Inches(5.4), h=Inches(4), size=15, space=10)
    rect(s, Inches(6.8), Inches(1.6), Inches(5.85), Inches(4.9), WHITE)
    txbox(s, Inches(7.05), Inches(1.75), Inches(5.4), Inches(0.5), "三方对比", size=22,
          color=BLUE, bold=True)
    bullets(s, ["本校现有：课堂讲授为主（无书面数据，只做定性）",
                "参考环境：8 章 + 扩展 + 挑战；完整但很长",
                "本环境：5 章 + 任务卡 + 提示 + 文字题 + 证据链",
                "时间：3 个学习日走完 5 章"],
            x=Inches(7.05), y=Inches(2.35), w=Inches(5.4), h=Inches(4), size=15, space=10)

    # 12 end
    s = new_slide(prs, 12, "不足与下一步")
    bullets(s, ["ch1 / ch2 / ch7、挑战任务还没做",
                "本校现有教学的量化数据待补",
                "文字题未做闭卷测验",
                "下一步：任务卡进度自动化；ch8 银行家算法扩展到最大需求"],
            y=Inches(1.7), size=22, space=18)
    txbox(s, Inches(0.85), Inches(5.1), Inches(11.5), Inches(0.6), "谢谢！", size=34,
          color=BLUE, bold=True)
    txbox(s, Inches(0.85), Inches(5.8), Inches(11.5), Inches(0.5),
          "github.com/1206743368-ship-it/proj20-tg-rcore-tutorial", size=16, color=NAVY)
    txbox(s, Inches(0.85), Inches(6.25), Inches(11.5), Inches(0.5),
          "study/README.md · docs/reports/ · docs/process/", size=14, color=GREY)

    # 13 appendix: division of work and schedule
    s = new_slide(prs, 13, "附录：分工与进度")
    bullets(s, ["个人参赛：陈明学 —— 选题、自学、终端验收、提交",
                "AI 协作：DeepSeek Harness / DeepSeek 模型 —— 讲解、改代码、跑测试、写记录草稿",
                "指导教师：郭昕桐、池金阳",
                "12-26：环境 → ch3（7/7）；12-27：ch4（16/16）→ ch5（17/17）",
                "01-02：ch6（33/33）→ ch8（25/25）→ 文档 · 报告 · 幻灯片 · 视频",
                "18 次 git 提交（含日志、截图、文档）"],
            y=Inches(1.65), size=20, space=16)

    out = "slides.pptx"
    prs.save(out)
    print("saved", out, "slides:", len(prs.slides))


if __name__ == "__main__":
    main()

