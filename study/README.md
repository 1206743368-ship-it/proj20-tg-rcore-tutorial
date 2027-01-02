# 鲸小韵 OS 闯关环境

> 给「每天只有两小时」的 OS 初学者用的自学环境：只留 5 个关卡，一关一卡，有提示、有验收、有复盘。

## 这是什么

本环境在参考教程 [`tg-rcore-tutorial`](https://github.com/rcore-os/rCore-Tutorial-in-single-workspace/tree/test) 的基础上**裁剪、重组、增添**而来。它不是另写一个内核，而是把「学什么、按什么顺序学、卡住了怎么办、怎么知道真的学会了」四件事整理成一套可以直接照着走的流程。

- 适合：操作系统零基础起步、每天只有 1–2 小时、想靠动手建立直觉的计算机专业本科生。
- 主线：`ch3 → ch4 → ch5 → ch6 → ch8` 五个基础实验。
- 验收：五章练习测例全部通过 —— 7/7、16/16、17/17、33/33、25/25。

## 把参考教程改成了什么样

| 动作 | 参考教程 | 本环境 |
|---|---|---|
| 裁剪 | ch1–ch8 + 扩展实验 + 挑战任务 | 只留 ch3、ch4、ch5、ch6、ch8 五个基础实验 |
| 重构 | 每章 README 几万字，从原理讲到实现 | 每关一张一页纸的**任务卡**（`task-cards/`）：目标、步骤、提示、验收 |
| 扩展 | 没有文字题，没有复盘模板 | **三档提示阶梯**、**文字题库**、**每日复盘模板**、**AI 协作协议**、**自查表** |
| 改进 | 以「读完这一章」为目标 | 以「跑出 Test PASSED + 自己能讲清」为目标 |

## 一张图看怎么用

```mermaid
flowchart LR
    A["读任务卡<br/>5 分钟"] --> B["自己动手改<br/>40 分钟"]
    B --> C{"test.sh 过了吗"}
    C -- "没过" --> D["看提示阶梯<br/>再问 AI"]
    D --> B
    C -- "过了" --> E["补开发日志<br/>10 分钟"]
    E --> F["文字题 + 复盘三问"]
    F --> G["git commit & push"]
    G --> A
```

## 每天两小时怎么切

| 时间 | 干什么 | 产出 |
|---|---|---|
| 0–10 分 | 读今天的任务卡，先回答「先想三分钟」 | 知道今天要动哪个文件 |
| 10–60 分 | 按闯关步骤改代码 | 一处能编译的修改 |
| 60–90 分 | 跑 `./test.sh exercise`，错了看提示阶梯 | 一条通过/报错日志 |
| 90–110 分 | 写开发日志、做文字题 | `docs/process/YYYY-MM-DD.md` |
| 110–120 分 | 复盘三问，commit & push | 一条 git 提交 |

## 目录

| 路径 | 内容 |
|---|---|
| [`task-cards/`](task-cards/) | 五张一页纸任务卡：读题 → 动手 → 提示 → 验收 → 复盘 |
| [`quiz.md`](quiz.md) | 文字题 50 道（选择 + 简答）与答案 |
| [`ai-protocol.md`](ai-protocol.md) | 和 AI 协作的四条约定与提问模板 |
| [`self-check.md`](self-check.md) | 提交前的自查表 |
| [`dashboard.md`](dashboard.md) | 学习台账：日期、进度、测例、踩坑 |
| [`comparison.md`](comparison.md) | 与参考环境、本校现有实验的对比 |
| [`../docs/reports/01-基础实验练习总结报告.md`](../docs/reports/01-基础实验练习总结报告.md) | 基础实验练习总结报告（30%） |
| [`../docs/reports/02-个性化教学实验环境设计总结报告.md`](../docs/reports/02-个性化教学实验环境设计总结报告.md) | 个性化教学实验环境设计总结报告（70%） |

## 开始之前

环境：Ubuntu 虚拟机（本项目在 VMware 的 Ubuntu 26.04 LTS 里完成）+ Rust 工具链 + `riscv64gc-unknown-none-elf` 目标 + QEMU。

```bash
export PATH="$HOME/.cargo/bin:$PATH"
cd ~/tg-rcore-tutorial/tg-rcore-tutorial-ch3
./test.sh exercise      # 目标：Test PASSED: 7/7
```

五章依次是 `tg-rcore-tutorial-ch3 / ch4 / ch5 / ch6 / ch8`。每章都先读 `task-cards/` 里对应的卡，再去改这一章 `src/` 下的代码。

## 约定

- 参考教程和上游代码：`tg-rcore-tutorial` 系列，GPL-3.0。本环境对它的改动与新增见任务卡和两份报告。
- 五个章节的参考答案就是本仓库里这五章的代码实现。
- 本环境由 AI 协助编写，AI 的使用情况与验证记录见 `docs/process/` 与两份总结报告。
