# ch5 任务卡：spawn、stride 调度与 mmap 迁移

- 主题：进程管理、进程创建、带优先级的调度
- 要改：`tg-rcore-tutorial-ch5/src/main.rs`、`src/process.rs`、`src/processor.rs`
- 验收：`./test.sh exercise` → `Test PASSED: 17/17`
- 当天记录：`docs/process/2026-12-27.md`

## 本关要带走的三件事

1. `spawn` 不复制父进程地址空间，直接用 ELF 造一个新进程。
2. stride 调度的三个数：`stride`、`priority`、`pass`，以及「选最小 stride」。
3. 改了 `Process` 的字段，fork 要继承、exec 要保留，新进程要初始化。

## 先想三分钟

1. `fork + exec` 和 `spawn`，区别在哪？
2. `pass = BIG_STRIDE / priority`，优先级越高，pass 越大还是越小？为什么？

## 闯关步骤

- [ ] `mmap` / `munmap`：按 ch5 的新结构重新接上（ch4 的实现搬过来）。
- [ ] `Process` 加 `stride`、`priority`、`pass` 三个字段：初始 `stride = 0`、`priority = 16`、`pass = BIG_STRIDE / 16`（`BIG_STRIDE = 1 << 32`）。
- [ ] `fork` 时继承这三个字段；`exec` 保持原进程的字段不动。
- [ ] `ProcManager::fetch`：扫就绪队列选 `stride` 最小的进程，取出后 `stride = stride.wrapping_add(pass)`。
- [ ] `set_priority`：`prio < 2` 返回 -1；否则更新 `priority` 并重算 `pass`，返回 `prio`。
- [ ] `spawn`：用 `translate` 读出 `path` 处的 `count` 字节名字 → 在 `APPS` 里找 ELF → `Process::from_elf` → `PROCESSOR.add(pid, proc, parent_pid)` → 返回子 pid；无效返回 -1。
- [ ] 跑 base（14/14）和 exercise（17/17），存日志。

## 提示阶梯

- **H1**：`spawn` 入口已有骨架，看它怎么拿当前进程、怎么调用 `PROCESSOR.add`。
- **H2**：`impls` 里 `use tg_syscall::*` 会把 `Process` trait 引进作用域；要写 `ProcStruct::from_elf`（import 时起个别名 `use crate::process::Process as ProcStruct`）。
- **H3**：`MEMORY` 常量从 48M 改成 96M。31 个用户程序全被塞进内核镜像，48M 时内核堆只剩 2.3MB，spawn 到第 5 个孩子就分配失败；128M 又超过 QEMU 默认内存开不了机。

## 常见坑

- `stride` 加法可能溢出：用 `wrapping_add`。
- 忘记 `set_priority` 的返回值约定（返回 prio 而不是 0）。
- 内存常量太小：表现为 `memory allocation of 4096 bytes failed`。

## 通关标准

- [ ] `./test.sh base` 通过（14/14）
- [ ] `./test.sh exercise` 通过（17/17）
- [ ] 能解释 pass 和 priority 的反比关系

## 复盘三问

1. 今天改了什么？
2. 卡在哪，怎么出来的？
3. 重做一次，哪里能更快？
