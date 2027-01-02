# ch8 任务卡：并发与死锁检测

- 主题：线程、互斥锁、信号量、死锁
- 要改：`tg-rcore-tutorial-ch8/src/main.rs`、`src/process.rs`
- 验收：`./test.sh exercise` → `Test PASSED: 25/25`
- 当天记录：`docs/process/2027-01-02.md`

## 本关要带走的三件事

1. 线程是执行单元，进程是资源容器；同一进程的线程共享信号量/互斥锁列表。
2. 死锁检测就是回答：把资源先借给等待者，系统还**安全**吗？
3. 返回值的约定：`-1` 表示「阻塞」、其他值表示「正常返回」；拒绝请求要返回 `-0xDEAD`。

## 先想三分钟

1. 同一个线程对同一把阻塞互斥锁再 `mutex_lock` 一次，会发生什么？
2. `semaphore_down` 什么时候是「现在就拿得到」，什么时候「只能等」？

## 闯关步骤

- [ ] 先给 `Process` 加：`deadlock_detect: bool`、`mutex_owner: Vec<Option<ThreadId>>`（下标对齐 mutex_list）、`mutex_wait: BTreeMap<ThreadId, usize>`、`sem_alloc: BTreeMap<(ThreadId, usize), usize>`，并在 `fork`、`from_elf` 里初始化。
- [ ] `enable_deadlock_detect`：`is_enable == 1` 打开并清空旧记录，`== 0` 关闭，其他值返回 -1；成功返回 0。
- [ ] 互斥锁环检测：从要拿的锁出发，沿着「持有人 → 持有人正在等的那把锁」往下走；走回自己（或成环）就返回 `-0xDEAD`，**不要调用 mutex.lock**。
- [ ] 锁的持有者：`mutex.lock(tid)` 返回 true 时记 owner = tid；返回 false 时记 `mutex_wait[tid] = mutex_id`；`mutex_unlock` 唤醒谁就把 owner 改成谁，没人等就清空。
- [ ] 信号量：`semaphore_down` 时，如果该信号量 count>0 直接放行；否则跑一遍简化的银行家算法：
  - Available = 每个信号量 count 里大于 0 的部分
  - Allocation = `sem_alloc`
  - Need = 各信号量 wait_queue 里的等待者（每人 1 个）+ 本次请求
  - 反复找 `Need ≤ Work` 的线程 Finish，并把它的 Allocation 还回 Work；全部 Finish 才放行，否则返回 `-0xDEAD`
- [ ] 记账：down 成功 → `sem_alloc[(tid, sem)] += 1`；up → 调用者 -1，被唤醒的线程 +1。
- [ ] 跑 base（22/22）和 exercise（25/25），存日志。

## 提示阶梯

- **H1**：题目说 mutex 和 semaphore 可以分别检测，不用混起来算，先只做互斥锁的自锁场景就能过第一个测例。
- **H2**：`Semaphore` 的 `inner` 里有 `count` 和公开的 `wait_queue`，可以直接读；互斥锁那边没有公开字段，所以要自己在 `Process` 里记 owner。
- **H3**：主循环里 `if ret == -1` 才会把线程阻塞。检测失败要返回 `-0xDEAD` 而不是 -1，否则会被当成阻塞；而且拒绝时绝对不能改信号量计数、队列或锁状态。

## 常见坑

- 把 -0xDEAD 写成 -1：线程会被挂起，测试直接卡死。
- 先调 `lock` 再做检测：等待队列已经被污染。
- 拒绝后又要回滚计数、wait_queue：容易出错，**先检测再动手**最省事。
- 第 2 个信号量测例是「安全场景」，误报也会挂：Available 只看 count>0 的部分，Need 只算真正在 wait_queue 里的等待者。

## 通关标准

- [ ] `./test.sh base` 通过（22/22）
- [ ] `./test.sh exercise` 通过（25/25）
- [ ] 能用自己的话讲一遍「为什么 Need ≤ Work 全 Finish 就是安全」

## 复盘三问

1. 今天改了什么？
2. 卡在哪，怎么出来的？
3. 重做一次，哪里能更快？
