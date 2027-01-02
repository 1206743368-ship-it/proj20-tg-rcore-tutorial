# ch4 任务卡：页表、trace 重写与 mmap/munmap

- 主题：地址空间、Sv39 页表、按页映射
- 要改：`tg-rcore-tutorial-ch4/src/main.rs`、`src/process.rs`
- 验收：`./test.sh exercise` → `Test PASSED: 16/16`
- 当天记录：`docs/process/2026-12-27.md`

## 本关要带走的三件事

1. 有了页表以后，用户给的地址不能直接解引用了，要先 `translate`。
2. `prot`（r/w/x）和 RISC-V 的页表权限位不是一回事，U 和 V 要自己补。
3. 映射和取消映射都是「按页」的单位；检查区间是否合法要用已有的映射区域。

## 先想三分钟

1. 为什么 ch3 的 `trace` 到了 ch4 就不能用了？
2. `mmap` 的 prot = 3 时，页表项上应该有哪些位？

## 闯关步骤

- [ ] 搜到 ch4 的 `Trace for SyscallContext`，对照 `clock_gettime` 看 `translate` 怎么用。
- [ ] `trace_request = 0`：用 `translate::<u8>(VAddr::new(id), 读权限)`，拿不到就返回 -1。
- [ ] `trace_request = 1`：用写权限翻译，写 `data as u8`，拿不到返回 -1。
- [ ] `trace_request = 2`：把上一章的计数数组搬到新的 `Process` 结构里；同样「本次调用也计入」。
- [ ] `mmap`：检查
  - addr 页对齐
  - prot 低 3 位非零，高位全为 0
  - 区间不与已有映射（`address_space.areas`）重叠
  - 按 prot 拼出 `U_RV` / `U_WV` / `U_WRV` / `U_XV` / … 等权限串，调用 `address_space.map` 完成映射
- [ ] `munmap`：addr 页对齐；逐页确认区间里每一页都已映射，再 `unmap`。
- [ ] 跑 base 和 exercise，存日志。

## 提示阶梯

- **H1**：从 `src/main.rs` 的 `clock_gettime` 照抄 `translate` 的写法。
- **H2**：prot 的第 0/1/2 位分别对应 R/W/X，还要自己补上 `U`（用户态可访问）和 `V`（有效）。
- **H3**：`address_space.map(start_vpn..end_vpn, &[], 0, flags)` 用来匿名映射；`areas` 里能查到每个已映射区间。

## 常见坑

- 把 prot 直接当页权限用：会漏掉 U/V。
- 忘记检查重叠，或 munmap 不检查「是否都映射了」。
- **我们踩过的坑**：加了 4KB 的计数数组以后栈不够用了 —— 启动时卡在加载 app，之后调度时报 StorePageFault。把启动栈从 6 页扩到 16 页、调度栈从 2 页扩到 16 页才好。

## 通关标准

- [ ] `./test.sh base` 通过（6/6）
- [ ] `./test.sh exercise` 通过（16/16）
- [ ] 能说出 `translate` 返回 None 的两种情况

## 复盘三问

1. 今天改了什么？
2. 卡在哪，怎么出来的？
3. 重做一次，哪里能更快？
