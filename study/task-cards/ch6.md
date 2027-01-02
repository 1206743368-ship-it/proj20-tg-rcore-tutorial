# ch6 任务卡：硬链接、unlink 与 fstat

- 主题：文件系统、inode、目录项、硬链接计数
- 要改：`tg-rcore-tutorial-ch6/src/{main.rs,fs.rs,process.rs,processor.rs}`、`Cargo.toml`
- 还要拉：`tg-rcore-tutorial-ch6/tg-rcore-tutorial-easy-fs/`（本地修改）
- 验收：`./test.sh exercise` → `Test PASSED: 33/33`
- 当天记录：`docs/process/2027-01-02.md`

## 本关要带走的三件事

1. 「文件名」只存在目录项里；inode 才是文件本身。硬链接就是多个目录项指向同一个 inode。
2. 文件没人指向了（nlink 归零）要回收 inode 位图和它所有的数据块。
3. ch6 把前几章的练习清回 TODO 了 —— **前向兼容**要自己把 spawn、stride、mmap 搬回来。

## 先想三分钟

1. `link("a", "b")` 之后，`a` 和 `b` 是同一个文件吗？inode 号一样吗？nlink 是几？
2. 什么时候才能真正删掉一个 inode？

## 闯关步骤

- [ ] 把 `../tg-rcore-tutorial-easy-fs` 复制进 ch6 目录；把 `Cargo.toml` 里**依赖和 build-dependencies 两处**的 easy-fs 路径都改成 `./tg-rcore-tutorial-easy-fs`。
- [ ] `DiskInode` 加 `nlink: u32`，`initialize()` 里置 1（新文件/根目录都是 1）。
- [ ] `Inode` 加读计数/取编号的方法：`nlink()`、`inode_id()`、`is_dir()`。inode 编号可以从它在磁盘上的位置反推：`(block_id - inode_area_start_block) * 每块 inode 数 + block_offset / size_of::<DiskInode>()`。
- [ ] `Inode::link`：`src == dst` 或目标已存在返回 -1；否则目标 inode 的 `nlink += 1`，并在目录末尾追加一个指向**同一个 inode 编号**的目录项。
- [ ] `Inode::unlink`：`nlink -= 1`；如果变成 0，用 `clear_size` 取回它所有数据块（含间接索引块）逐个 `dealloc_data`，再 `dealloc_inode`（清 inode 位图）；目录项数组左移一格，`size -= 32`。
- [ ] `FileSystem::link/unlink` 调 `self.root.link/unlink`。
- [ ] `linkat`（37）/`unlinkat`（35）：从用户空间读出 NUL 结尾的路径（逐字节 `translate`），再调 FS。
- [ ] `fstat`（80）：从 `fd_table[fd]` 拿 `FileHandle` 的 inode，填 `Stat { dev: 0, ino, mode: FILE/DIR, nlink }`，用 `translate` 写回用户指针（用 `Stat::new()`，因为 `pad` 是私有字段）。
- [ ] **前向兼容**：把 ch5 的 `spawn`（改成 `FS.open` + `read_all` 读 ELF）、`set_priority`、`mmap`、`munmap`、stride 调度和 `MEMORY = 96 << 20` 搬回来。
- [ ] 跑 base（15/15）和 exercise（33/33），存日志。

## 提示阶梯

- **H1**：先看 `EasyFileSystem` 的 `get_disk_inode_pos` 和 `Bitmap::dealloc`，回收 inode 就是清掉它对应的 bit。
- **H2**：`DiskInode` 多了 4 字节变成 132 字节，但布局是用 `size_of::<DiskInode>()` 动态算的。**build.rs 和内核必须用同一份本地 easy-fs**，否则造出来的镜像和内核的 inode 布局对不上。
- **H3**：`FileHandle::clone` 会共享同一个 inode（Arc），所以 fork 后父子进程看到的是同一份文件；`fstat` 的 `ino` 和 `nlink` 从 inode 读。

## 常见坑

- 只改 `[dependencies]` 忘了改 `[build-dependencies]`：镜像里的 inode 还是按旧布局排的。
- `unlink` 只减计数不回收：反复创建/删除最后把资源耗光（ch6_file3 会测）。
- 忘记前向兼容：ch6 的 exercise 测例里包含 ch4/ch5 的测例。
- 从 Windows 打包传到 Linux 后 `test.sh` 丢了可执行位：`chmod +x test.sh`。

## 通关标准

- [ ] `./test.sh base` 通过（15/15）
- [ ] `./test.sh exercise` 通过（33/33）
- [ ] 能画出「目录项 → inode → 数据块」的对应关系

## 复盘三问

1. 今天改了什么？
2. 卡在哪，怎么出来的？
3. 重做一次，哪里能更快？
