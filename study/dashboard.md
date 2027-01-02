# 学习台账

记录每一次「今天学了什么、过了几题、踩了什么坑」。数据来自 `docs/process/` 的每日开发记录和 `docs/process/logs/` 的测试日志。

## 五章通关表

| 日期 | 关卡 | 主要改动 | 基础测试 | 练习测试 | 最大的坑 | 过程记录 |
|---|---|---|---|---|---|---|
| 2026-12-26 | ch3 | `sys_trace` 读写；`syscall_counts` 计数 | 4/4 | 7/7 | TCB 变大要扩内核栈 | `docs/process/2026-12-26.md` |
| 2026-12-27 上午 | ch4 | trace 重写、mmap/munmap | 6/6 | 16/16 | 计数数组撑爆启动栈、调度栈 | `docs/process/2026-12-27.md` |
| 2026-12-27 下午 | ch5 | spawn、stride、set_priority、mmap 迁移 | 14/14 | 17/17 | 48M 内存不够 → 96M | 同上 |
| 2027-01-02 晚 | ch6 | 硬链接、unlink、fstat、前向兼容 | 15/15 | 33/33 | build.rs 也要用本地 easy-fs | `docs/process/2027-01-02.md` |
| 2027-01-02 晚 | ch8 | mutex/semaphore 死锁检测 | 22/22 | 25/25 | -0xDEAD 不能写成 -1 | 同上 |

## 合计

- 连续时间跨度：2026-12-26 → 2027-01-02（**3 个活跃学习日**：12-26、12-27、01-02）
- 五个基础实验：**5/5**，`./test.sh base` **61/61**、`./test.sh exercise` **98/98**（共 159/159）
- 自己的提交：**18 次**（含日志、截图）
- 改过的源码：`ch3/main.rs`、`ch4/{main,process}.rs`、`ch5/{main,process,processor}.rs`、`ch6/{main,fs,process,processor}.rs` + 本地化的 `easy-fs`、`ch8/{main,process}.rs`

> 备注：学习时长没有单独计时；上表用「活跃学习日 + 测例 + 提交」作为可复核的量化口径。

## 素材索引

- 每日记录：`docs/process/2026-12-26.md`、`docs/process/2026-12-27.md`、`docs/process/2027-01-02.md`
- 测试日志：`docs/process/logs/`（10 份：五章 × base/exercise）
- 截图：`docs/process/assets/`（ch3 3 张、ch4 1 张、ch5 2 张、ch6 1 张、ch8 1 张，共 8 张）
- 提交记录：`git log --oneline`
