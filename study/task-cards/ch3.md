# ch3 任务卡：sys_trace 与系统调用计数

- 主题：多道程序、分时多任务、系统调用
- 要改：`tg-rcore-tutorial-ch3/src/main.rs`、`src/task.rs`
- 验收：`./test.sh exercise` → `Test PASSED: 7/7`
- 当天记录：`docs/process/2026-12-26.md`

## 本关要带走的三件事

1. 一次系统调用从 `ecall` 到返回，内核里走了哪几步。
2. 系统调用号从哪里来，返回值写回哪里。
3. 任务控制块（TaskControlBlock）是什么，为什么它变大以后栈会出问题。

## 先想三分钟

1. 如果想把每个系统调用被调用的次数记下来，这个计数器应该挂在哪个结构上，为什么？
2. 查 `trace_request = 2`（查次数）的时候，这次 `trace` 调用本身要不要计入？题目怎么写？

## 闯关步骤

- [ ] 在 `src/` 里搜 `trace`，找到 `Trace` 的默认实现和 syscall 分发表。
- [ ] 给 `TaskControlBlock` 加一个计数数组（比如 `[usize; 512]`），初值全 0。
- [ ] 在 `TaskControlBlock::handle_syscall` 里，读出系统调用号之后先给对应计数 +1。
- [ ] 实现 `trace_request = 0`：把 `id` 当 `*const u8` 读一个字节返回。
- [ ] 实现 `trace_request = 1`：把 `data` 的低 8 位写到 `id` 指向的字节，返回 0。
- [ ] 实现 `trace_request = 2`：查当前任务的计数数组，返回调用次数。
- [ ] 其他 `trace_request` 返回 -1。
- [ ] 跑 `./test.sh base` 和 `./test.sh exercise`，把日志存进 `docs/process/logs/`。

## 提示阶梯

- **H1（帮你定位）**：题目提示了 `TaskControlBlock::handle_syscall()`，先去那里看系统调用号是在哪读出来的。
- **H2（帮你理解）**：本章还没有地址空间，用户指针可以直接当内存地址用（`unsafe`）。计数要在分发之前加，这样查询 `trace` 自己也会被计到。
- **H3（帮你收尾）**：给 TCB 加字段后别忘了它的体积涨了。我们当时的做法是把内核栈按 `(APP_CAPACITY + 18) * 8192` 算大，避免栈溢出。

## 常见坑

- 计数放在分发之后：查 `trace` 的次数会少 1。
- 忘了处理 `trace_request` 的非法值：要返回 -1。
- 结构体变大后栈溢出，表现为开机卡死或莫名其妙的 StorePageFault。

## 通关标准

- [ ] `./test.sh base` 通过（4/4）
- [ ] `./test.sh exercise` 通过（7/7）
- [ ] 能脱稿回答「先想三分钟」的两个问题

## 复盘三问

1. 今天改了哪些函数？
2. 卡在哪，是怎么走出来的？
3. 重做一次，哪一步可以更快？
