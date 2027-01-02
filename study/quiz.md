# 文字题题库与答案（50 题）

每章 10 题：前 5 道是选择/填空，后 5 道是简答。答案就在题后。

---

## ch3 · 多道程序与系统调用

**Q1**（选择）用户程序陷入内核执行系统调用，用的是哪条指令？
A. `ret`　B. `ecall`　C. `ebreak`　D. `mret`
**答：B。** `ecall` 触发 UserEnvCall 异常，跳到内核的 trap 入口。

**Q2**（选择）发生系统调用时，系统调用号放在哪个寄存器里？
A. a0　B. a7　C. sp　D. ra
**答：B。** a7 放 syscall ID，a0–a5 放参数，返回值写回 a0。

**Q3**（填空）ch3 中给 `TaskControlBlock` 增加的字段，用来记录各个系统调用被调用的次数。
**答：`syscall_counts: [usize; 512]`。** 用系统调用号当下标。

**Q4**（选择）执行 `trace_request = 2` 查询某系统调用次数时，这次 `trace` 调用本身：
A. 计入　B. 不计入　C. 看题目心情　D. 只计一半
**答：A。** 计数要在分发之前做，所以查询自身也会被计到。

**Q5**（判断）ch3 还没有地址空间隔离，所以可以不检查直接读写用户传进来的地址。
**答：对。** 本章没有虚拟地址隔离，题目也不要求做安全检查。

**Q6**（简答）一个任务系统调用计数应该挂在哪个结构上？为什么？
**答：** 挂在 `TaskControlBlock` 上 —— 计数是「当前任务」自己的历史，任务切换后不能串。

**Q7**（简答）如果 `TaskControlBlock` 变大后忘了改内核栈，最可能发生什么？
**答：** 栈溢出。表现为开机加载 app 时卡住，或调度时 StorePageFault。

**Q8**（简答）ch3 多道程序里，什么时候会发生任务切换？
**答：** 时钟中断（时间片用完）以及主动 `sched_yield` 等让出 CPU 的时候。

**Q9**（简答）`trace_request` 不是 0/1/2 时应该返回什么？
**答：** -1。

**Q10**（简答）为什么题目建议把参数前面的下划线去掉？
**答：** 下划线是「不用这个参数」的约定（避免 unused 警告）；实现了功能就要真的用它，去掉下划线更清晰。

---

## ch4 · 地址空间与页表

**Q11**（选择）Sv39 的页表有几级？
A. 2　B. 3　C. 4　D. 5
**答：B。** 三级页表。

**Q12**（选择）`mmap` 的 prot = 3 表示什么？
A. 只读　B. 可读可写　C. 只写　D. 可执行
**答：B。** 第 0 位是 R、第 1 位是 W、第 2 位是 X。

**Q13**（选择）用 `translate(addr, flags)` 做地址翻译时，返回 None 表示：
A. 该地址没映射，或者权限不满足　B. 内存不足　C. 地址是 0　D. 内核崩了
**答：A。**

**Q14**（填空）prot = 3 时，我们在页表权限串里要补上 __ 和 __ 两位。
**答：`U`（用户态可访问）和 `V`（有效）。** 例如 `"U_WRV"`。

**Q15**（选择）`mmap` 的 addr 必须满足：
A. 4 字节对齐　B. 页对齐（4096）　C. 8 字节对齐　D. 不用对齐
**答：B。**

**Q16**（简答）为什么 ch3 的 `trace` 到了 ch4 就不能直接用了？
**答：** 开了页表以后，用户给的地址是虚拟地址，内核要先按当前地址空间 `translate` 才能访问，还得做权限检查。

**Q17**（简答）`trace_request = 0` 和 `1` 在权限检查上分别查什么？
**答：** 0 是读，要可读权限；1 是写，要可写权限。查不到都返回 -1。

**Q18**（简答）`mmap` 的合法条件至少说出四条。
**答：** addr 页对齐；prot 低 3 位非零且高位为 0；[addr, addr+len) 不与已有映射重叠；有足够物理内存。`len=0` 可直接成功。

**Q19**（简答）`munmap` 为什么要逐页检查「是否已映射」？
**答：** 题目规定区间里只要有未映射的页就返回 -1；先检查再 unmap，避免半路失败留下改了一半的状态。

**Q20**（简答）为什么 `mmap` 成功后返回 0，而不是返回映射的地址？
**答：** 本题约定映射到调用者给定的 addr，成功返回 0、失败返回 -1。

---

## ch5 · 进程管理与调度

**Q21**（填空）`spawn` 的 syscall ID 是 __，成功返回 __。
**答：400；子进程的 pid。** 失败返回 -1。

**Q22**（选择）stride 调度中，新进程的初始值是：
A. stride=0, priority=16　B. stride=16, priority=0　C. 都是 0　D. 都是 1
**答：A。** `pass = BIG_STRIDE / 16`。

**Q23**（选择）优先级越高（priority 越大），pass 越 __，被调度得越 __。
A. 大；少　B. 小；多　C. 大；多　D. 不变
**答：B。** `pass = BIG_STRIDE / priority`。

**Q24**（判断）fork 出来的子进程要继承父进程的 stride/priority/pass；exec 要保留这些字段。
**答：对。**

**Q25**（选择）`set_priority(prio)`：prio < 2 返回 __；合法时返回 __。
**答：-1；prio。**

**Q26**（简答）为什么 `spawn` 不需要像 fork 一样复制地址空间？
**答：** 它直接从 ELF 新建一个 `AddressSpace` 和上下文（`Process::from_elf`），本来就没有「父亲的内存」要复制。

**Q27**（简答）`spawn` 怎么拿到用户传进来的程序名？
**答：** 用 `translate::<u8>(VAddr::new(path), READABLE)` 拿起始指针，再按 `count` 长度取字符串。

**Q28**（简答）`impls` 里 `use tg_syscall::*` 以后，为什么写 `Process::from_elf` 会报「expected a type, found a trait」？
**答：** 那个 `Process` 是 syscall 的 trait，不是内核的进程结构。把内核的 `Process` 起个别名（`ProcStruct`）再调用。

**Q29**（简答）为什么要用 `wrapping_add` 来做 stride 累加？
**答：** stride 不断累加可能超过 usize 的范围，直接加在调试模式会溢出 panic；用 `wrapping_add` 让它环绕。

**Q30**（简答）ch5 为什么要把 MEMORY 从 48M 改到 96M？为什么不是 128M？
**答：** 31 个测例全嵌进内核，48M 时堆不够（spawn0 到第 5 个孩子就分配失败）；96M 刚好够。128M 超过 QEMU 默认内存，开不了机。

---

## ch6 · 文件系统与硬链接

**Q31**（选择）硬链接指的是：
A. 复制一份文件内容　B. 多个目录项指向同一个 inode　C. 建个快捷方式　D. 两个 inode 共享数据块
**答：B。**

**Q32**（填空）新创建一个文件的 nlink 初始值是 __；给同一文件加 3 个硬链接后是 __。
**答：1；4。**

**Q33**（判断）`link` 的两个名字相同时应返回 -1。
**答：对。**

**Q34**（选择）`unlink` 之后什么时候才回收 inode 和数据块？
A. 每次都回收　B. nlink 变成 0 时　C. close 时　D. 永不变
**答：B。**

**Q35**（填空）`fstat` 需要写回的字段：dev、__、mode、__。
**答：ino、nlink。** mode 用 `StatMode::FILE` 或 `StatMode::DIR`。

**Q36**（简答）怎么由 inode 的磁盘位置反推 inode 编号？
**答：** `(block_id - inode_area_start_block) * 每块 inode 数 + block_offset / size_of::<DiskInode>()`。

**Q37**（简答）为什么 `Cargo.toml` 里的 `[dependencies]` 和 `[build-dependencies]` 的 easy-fs 都要改成同一个本地路径？
**答：** build.rs 用 easy-fs 造 fs.img，内核用 easy-fs 读它。我们给 DiskInode 加了 4 字节的 nlink，两边必须用同一份布局，否则镜像对不上。

**Q38**（简答）`unlink` 把 nlink 减到 0 后，要按什么顺序回收资源？
**答：** 先用 `clear_size` 拿到所有数据块（含间接索引块），逐个 `dealloc_data`，再 `dealloc_inode` 清 inode 位图；目录项后面左移，size -= 32。

**Q39**（简答）ch6 的「前向兼容」是什么意思？我们补回了哪些东西？
**答：** ch6 的测例里还包含 ch4/ch5 的测例。把 spawn（改为从 FS 读 ELF）、set_priority、mmap/munmap、stride 调度和 96M 内存都搬回来。

**Q40**（简答）`fstat` 要从哪里拿 inode？怎么匹配 fn 的签名？
**答：** 从 `current.fd_table[fd]` 的 `FileHandle` 里拿 `Arc<Inode>`，再用 `translate::<Stat>` 把 `Stat` 写回用户指针。

---

## ch8 · 线程、同步与死锁检测

**Q41**（选择）在 ch8 的结构里，**线程**和**进程**的关系是：
A. 线程是资源容器　B. 进程管资源，线程是执行单元　C. 两者一样　D. 进程管执行，线程管内存
**答：B。** 同一进程的线程共享地址空间和同步原语列表。

**Q42**（选择）`mutex_lock` 返回 -1 表示什么？
A. 出错　B. 该线程被阻塞　C. 死锁　D. 已拿锁
**答：B。** 主循环把 ret == -1 的线程置为阻塞态。

**Q43**（填空）死锁检测发现请求会导致死锁时，`mutex_lock` / `semaphore_down` 要返回 __。
**答：`-0xDEAD`。**

**Q44**（判断）`enable_deadlock_detect` 的 is_enable 只接受 0 和 1，其他值返回 -1。
**答：对。**

**Q45**（选择）银行家算法里，某个线程满足 `Finish == false` 且 `Need[i] <= Work` 时，就：
A. 把它挂起　B. 假设它完成，把它的 Allocation 还给 Work　C. 返回 -0xDEAD　D. 清空 Availability
**答：B。**

**Q46**（简答）mutex 的循环等待怎么检测？需要记录什么？
**答：** 记录每把锁的持有人 `mutex_owner` 和每个线程正在等的锁 `mutex_wait`。从要拿的锁出发：持有人 → 它在等的锁 → 新持有人……回到自己就是成环，返回 -0xDEAD。

**Q47**（简答）信号量死锁检测中的 Available、Allocation、Need 分别是什么？
**答：** Available = 各信号量 count 大于 0 的部分；Allocation = 每个线程持有的各类信号量数（sem_alloc）；Need = wait_queue 里的等待者各要 1 个 + 本次请求。

**Q48**（简答）为什么一定要在改资源状态**之前**做检测？
**答：** 拒绝请求时不能留下被污染的 wait_queue 或已经被减掉的计数；检测通过再真正调用 down/lock 最干净。

**Q49**（简答）为什么不能把检测失败返回成 -1？
**答：** 主循环看到 -1 会把这个线程置为阻塞，用户永远醒不来。要返回 -0xDEAD 才会正常返回到用户态。

**Q50**（简答）死锁检测的第 2 个信号量测例（ch8_deadlock_sem2）考的是什么？
**答：** 防误报：一个「看起来资源很紧、但排一排大家都能做完」的安全场景，检测必须放行，所有子线程都要退出码 0。
