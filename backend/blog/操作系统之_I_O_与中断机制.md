     操作系统之 I/O 与中断机制 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

操作系统之 I/O 与中断机制
===============

原创 李歘歘 编程Cookbook 2025-06-16 10:10 山西

> 原文地址: [https://mp.weixin.qq.com/s/rwyOLuIN2qwz7eSXnsX4sw](https://mp.weixin.qq.com/s/rwyOLuIN2qwz7eSXnsX4sw)

> 大家好，这里是**编程Cookbook**。本文详细介绍操作系统中与 I/O 模型、CPU 与中断机制、用户态/内核态切换等相关的知识点。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkEeea9s4ztSvjxjfib7BaapX4VVEEN44QClyPpMFXjylyicG9wCMaicRsNccrWLc7VuiatjFJmkx9iauA/640?wx_fmt=png&from=appmsg)

* * *

**目录**

*   基础概念
    

*   I/O 定义
    
*   网络 I/O 阻塞
    

*   同步/异步 和 阻塞/非阻塞
    

*   同步 vs 异步
    
*   阻塞 vs 非阻塞
    
*   同步/异步 + 阻塞/非阻塞组合对比
    

*   I/O 模型
    

*   五种常见的 I/O 模型
    
*   I/O 模型特性对比
    
*   模型发展趋势
    
*   当前主流 I/O 模型
    
*   Select、Poll 和 Epoll
    
*   Reactor 模式
    

*   CPU
    

*   CPU 使用率 和 CPU 负载
    

*   中断机制
    

*   中断
    
*   硬中断和软中断
    
*   中断处理过程
    
*   中断 vs 异常
    

*   用户态和内核态
    

*   用户态（User Mode）
    
*   内核态（Kernel Mode）
    

*   区分用户态和内核态的原因
    
*   用户态切换到内核态的典型时机
    
*   操作系统该要介绍
    
*   并发和并行
    
*   程序的完整执行过程
    

* * *

I/O 模型与机制
=========

基础概念
----

### I/O 定义

**I/O（Input/Output）** 是指计算机系统中 **输入和输出设备与CPU/内存之间的数据交换操作**，包括：

*   **磁盘I/O**（读写文件）
    
*   **网络I/O**（数据包的发送和接收）
    
*   **终端I/O**（用户输入输出）
    

在操作系统中，I/O 通常是**慢速操作**，CPU需等待设备完成，因此I/O效率直接影响系统性能。

* * *

### 网络 I/O 阻塞

网络 I/O 本质上涉及“等待数据准备好”的过程，比如：

*   等待对方发送的数据到达（recv）
    
*   等待系统内核准备好发送缓冲区（send）
    

**阻塞的原因**主要是：

*   **调用系统调用时数据还没准备好**（如 `read()` 没有可读数据，或 `write()` 缓冲区满）
    
*   内核出于安全性和资源管理考虑，不让进程忙等，而是**挂起等待I/O事件**
    

在默认情况下，网络套接字是**阻塞模式**，系统调用会挂起进程直到数据就绪。

同步/异步 和 阻塞/非阻塞
--------------

### 同步 vs 异步

同步和异步关注的是**消息通信机制**关键在于：**调用者是否等待结果返回**。

模型

定义

同步（Synchronous）

调用者 **必须等待** 被调用者处理完，并**返回结果后**，调用才算完成。

异步（Asynchronous）

调用者 **不等待** 被调用者处理完，而是立刻返回，**结果稍后再通过回调、事件或消息通知**。

**举例：**

*   **同步**：你去餐厅点餐，等菜做好端上来你才开动。
    
*   **异步**：你点了餐就回去干活了，菜做好了服务员会通知你来吃。
    

* * *

### 阻塞 vs 非阻塞

阻塞和非阻塞关注的是**程序在等待调用结果（消息，返回值）时的状态**， 关注的是：**当前线程在等待时是否会被挂起**。

模型

定义

阻塞（Blocking）

当前线程调用某个操作时，**会挂起（休眠）等待结果返回**，这段时间不能干别的。

非阻塞（Non-blocking）

当前线程调用时，**不会等待结果**，立即返回，并可以继续做其他事，**需要轮询或回调拿结果**。

**举例：**

*   **阻塞**：你给别人打电话，如果对方没接，你就一直等着，不能干别的。
    
*   **非阻塞**：你发了个语音消息，对方没听你也不管，你继续工作，等通知你再处理。
    

* * *

### 同步/异步 + 阻塞/非阻塞组合对比

*   **同步 vs 异步**：看调用者是否**等待结果**
    
*   **阻塞 vs 非阻塞**：看线程是否**挂起休眠**
    

> 有人把“同步=阻塞”，“异步=非阻塞”直接画等号 —— 这是**错误的简化**。

实际组合

是否存在

举例说明

同步 + 阻塞

最常见

普通的函数调用、网络 `recv()`

同步 + 非阻塞

存在

`select()`

、`poll()` 等等返回立即值，但你还是要自己同步去取

异步 + 阻塞

特殊场景

异步调用后手动等待回调完成

异步 + 非阻塞

经典模型

回调、事件驱动模型，如 Node.js 网络编程

**举个通俗例子理解，用去银行办理业务的类比：**

I/O 模型

类比场景

**阻塞 I/O**

去排队窗口，站着等办好业务才能离开

**非阻塞 I/O**

去窗口问是否轮到你，没轮到就先走开，过会再来问一次（轮询）

**同步 I/O**

无论站着等还是来回跑，你自己总得等待结果（轮询/挂起）

**异步 I/O**

办理业务交给柜员，你先去喝咖啡，业务好了他们通知你

* * *

I/O 模型
------

### 五种常见的 I/O 模型

常见的五种 I/O 模型分别是：阻塞 I/O、非阻塞 I/O、I/O 复用（select、poll、epoll）、信号驱动 I/O 和异步 I/O。它们的核心区别在于应用程序等待数据准备与数据拷贝的方式不同。其中最常用于高并发场景的是 I/O 复用（特别是 epoll），而真正意义上的异步 I/O 则效率最高，但实现与支持较复杂。

I/O 模型

特点说明

常见应用场景

**阻塞 I/O（Blocking I/O）**

默认方式，`read()` 等系统调用会阻塞直到数据准备好并复制完成。

最简单，效率最低（传统 socket）

**非阻塞 I/O（Non-blocking I/O）**

`read()`

 

不会阻塞，数据没准备好会立刻返回错误（如 `EAGAIN`），需反复轮询。

一般用于轮询式多路通信

**I/O 复用（Select/Poll/Epoll）**

通过 `select/poll/epoll` 等统一等待多个 fd 的 I/O 事件，避免阻塞在某一个上。

高并发服务端（如 Nginx）

**信号驱动 I/O（Signal-driven I/O）**

注册信号处理函数（如 `SIGIO`），内核 I/O 就绪后发信号通知用户程序。

较少使用，复杂性高

**异步 I/O（Asynchronous I/O, AIO）**

提交 I/O 请求后立即返回，操作系统完成后通知应用程序（回调、事件）。

高性能场景，RT 系统、Windows、io\_uring

> **说明：**
> 
> *   **阻塞/非阻塞/复用/信号驱动**：I/O 是“自己动手等”；
>     
> *   **异步 I/O**：I/O 是“交给系统办，办完告诉我”。
>     

### I/O 模型特性对比

模型

阻塞 I/O

非阻塞 I/O

I/O 复用

信号驱动 I/O

异步 I/O

等待阶段是否阻塞

是

否

是（统一等待）

否（信号通知）

否（交由系统完成）

是否需轮询

否

是

部分是（select/poll）

否

否

系统开销

高（多线程）

高（频繁系统调用）

中（epoll 最好）

中（复杂）

低（高效，需支持）

编程复杂度

低

中

中（epoll 高效）

高

高

常见场景

教学、早期模型

多路复用底层

Web服务器、高并发

极少见

高性能系统，如数据库

### 模型发展趋势

    阻塞 I/O    ↓非阻塞 I/O    ↓I/O 复用（select → poll → epoll）   ↓信号驱动 I/O（支线分支，使用较少）   ↓异步 I/O（AIO、io_uring、IOCP 等）

阶段

问题 / 局限性

目标改进方向

阻塞 I/O

每个请求一个线程，线程被长时间挂起

减少线程数，提高资源利用率

非阻塞 I/O

频繁轮询系统调用，CPU 浪费

尝试集中管理多个 I/O 事件

I/O 复用

`select`

/`poll` 扫描性能差

引入 `epoll`，提升事件通知效率

信号驱动 I/O

逻辑复杂、可靠性差

被 I/O 复用与异步 I/O 替代

异步 I/O

完全交由内核处理，应用专注业务逻辑

真正的高并发、低延迟 I/O 处理

* * *

### 当前主流 I/O 模型

系统平台

推荐模型

技术

Linux

I/O 复用（epoll） → io\_uring

Nginx、MySQL、Redis

Windows

异步 I/O（IOCP）

.NET、SQL Server

高并发框架

统一采用事件驱动模型

Netty、libuv、Go runtime

> 说明：
> 
> *   Nginx、MySQL、Redis 这些主流应用或服务在 Linux 平台上采用了 I/O 复用模型（如 epoll）来实现高性能的并发处理。
>     
> *   虽然 Nginx、MySQL、Redis 都可以在 Windows 上运行（尤其是 MySQL），但它们的高性能 I/O 机制（如 epoll、io\_uring）主要针对 Linux 设计。在生产环境中，仍推荐在 Linux 上部署这些服务以获得最佳性能。
>     

* * *

### Select、Poll 和 Epoll

**select、poll、epoll 和 kqueue** 都是 **I/O 多路复用机制**，用于同时**监听多个文件描述符（FD）**，但在实现和性能上有所不同。 如下：

**机制**

**平台**

**FD 存储方式**

**是否有事件通知**

**查找复杂度**

**性能**

**适用场景**

select

早期 Unix、Linux、Windows

**位图（bitmap）**

❌ 需遍历所有 FD

O(n)

低，FD 多时性能差

适用于 **少量 FD**（<1024）

poll

Unix、Linux

**链表**

❌ 仍需遍历所有 FD

O(n)

低，FD 多时仍性能差

适用于 **中等数量 FD**

epoll

**Linux**

（2.6+）

**红黑树 + 事件驱动**

✅ 事件触发（回调机制）

O(1)

高，适合高并发

**大规模并发**

（如 Redis、Nginx）

* * *

### Reactor 模式

**Reactor 是一种事件驱动的 I/O 编程模型**，利用 `epoll` 实现高效的事件分发和业务处理，广泛用于高性能服务器开发中，如 Nginx、Redis、Netty、libevent，是现代高性能服务器（如 Nginx）的核心设计模式。

> “Reactor” 之所以叫这个名字，是因为它像一个‘反应堆’（Reactor）一样，不主动出击，而是在检测到外界‘输入’（事件）后，立刻‘反应’并交给对应处理器执行。

**定义：**

Reactor 模式通过一个**事件分发器**监听 I/O 事件（如连接到来、数据可读），当事件发生时，**通知并交由对应的 Handler 处理**，主线程不阻塞，提升并发性能。

**核心组成：**

*   **Reactor（反应器）**：负责事件监听和分发（通常基于 `epoll`、`kqueue` 等）所有的 I/O 事件，并将事件分发给对应的 Handler；
    
*   **Handler（事件处理器）**：处理实际业务逻辑（如读请求、写响应）；
    
*   **Demultiplexer（事件多路分离器）**：如 `epoll_wait()`，监听多个 I/O 事件，通常由 `select`、`epoll`、`kqueue` 等系统调用实现的事件检测器。
    

* * *

**工作流程：**

1.  主线程通过 `epoll` 等监听所有连接的事件（读、写等）
    
2.  一旦某个 fd 上的事件触发，Reactor 通知对应 Handler
    
3.  Handler 在工作线程中执行实际逻辑，如读取请求、写入响应
    
4.  主线程不会阻塞，能持续响应其他事件
    

* * *

CPU 与中断
=======

CPU
---

### CPU 使用率 和 CPU 负载

概念

定义说明

**CPU 使用率**

指某段时间内 CPU 被**占用**的比例，通常按百分比表示（如 85%），可以分为用户态、内核态、IO 等等

**CPU 负载**

指系统处于**可运行状态（runnable）+ 正在等待CPU调度**的进程数量，通常是一个数值，如 1.25、2.0

**关系**

两者相关但**不同**：高使用率 ≠ 高负载。例如，CPU 使用率高，可能表示忙于工作；负载高但使用率低，可能表示线程大量等待 CPU（如 CPU 密集型线程太多）

**举例：**

*   **高使用率 + 低负载**：单进程在疯狂计算，占满 CPU。
    
*   **低使用率 + 高负载**：多个线程被阻塞（如 I/O）或抢不到 CPU。
    
*   **高使用率 + 高负载**：系统繁忙且竞争激烈，可能是过载状态。
    

**Linux 中查看命令：**

*   `top`、`htop`：实时 CPU 使用率。
    
*   `uptime`、`w`、`top` 第一行：显示 1/5/15 分钟平均负载。
    
*   `vmstat`：展示 runnable 进程数（r 字段）和 CPU 状态。
    

* * *

中断机制
----

### 中断

**中断（Interrupt）** 是指 CPU 在执行程序过程中，由于**内部或外部事件**发生，**暂停当前任务，转而去处理事件**，处理完成后再回到原任务继续执行的一种机制。

中断是**操作系统内核的关键机制**，用于响应外设、系统异常、调度等。

* * *

### 硬中断和软中断

类型

来源

举例

使用场景

**硬中断**

外部硬件事件触发

键盘输入、网络数据到达、定时器中断

响应外设、调度等系统硬件操作

**软中断**

软件指令触发

系统调用（`int 0x80`）、调度触发

进程主动触发或内核内部事件响应

### 中断处理过程

1.  当前指令执行完后，**中断控制器（PIC/APIC）** 通知 CPU。
    
2.  CPU 保存当前上下文，切换到内核态。
    
3.  根据中断号跳转到对应**中断处理程序（ISR）**。
    
4.  执行完 ISR 后，恢复现场，返回用户态继续运行。
    

* * *

### 中断 vs 异常

对比点

中断（Interrupt）

异常（Exception）

触发时机

**指令执行完成后**

**指令执行过程中**

来源

**外部或内部事件**

**程序本身错误或特殊行为**

（如除0、缺页）

处理对象

常用于**设备通知、调度切换、系统事件**

用于**错误处理、系统调用、调试陷阱**等

例子

键盘输入中断、定时器中断、网卡中断

除 0 错误、非法地址访问、段错误 SIGSEGV

> 异常是特殊的一种中断，但语义上主要用于“程序错误”处理。

* * *

用户态与内核态
=======

用户态和内核态
-------

### 用户态（User Mode）

*   指 **用户进程** 执行普通应用程序代码时所处的状态。
    
*   程序运行**权限受限**，不能直接操作硬件或访问内核空间。
    
*   一旦需要进行 I/O、文件操作、进程控制等**特权操作**，必须发起系统调用，切换到内核态。
    

### 内核态（Kernel Mode）

*   指 CPU 执行操作系统核心代码（kernel）时所处的状态。
    
*   拥有**最高权限**，可以直接操作硬件、管理内存、调度进程。
    
*   执行对象包括：系统调用处理、设备驱动、中断处理、进程调度等。
    

* * *

区分用户态和内核态的原因
------------

原因

说明

**系统安全性**

防止普通程序恶意或无意间直接访问硬件或修改内核数据，保障系统稳定。

**稳定性隔离**

应用程序出错（如野指针）只能影响自身，而不会导致整个操作系统崩溃。

**资源保护**

操作系统需要控制资源（CPU、内存、I/O），防止进程随意抢占或修改。

**特权操作管控**

某些操作如创建进程、写磁盘、网络收发，必须通过内核，统一调度和管理。

> 简单理解：**用户态 = 普通人；内核态 = 超级管理员。安全起见，不能让普通人拿管理员权限乱改系统。**

* * *

用户态切换到内核态的典型时机
--------------

场景

描述

**系统调用**

如 `read()`、`write()`、`fork()`，主动请求内核服务

**软中断**

比如进程调度、中断处理程序

**异常**

如非法内存访问、除零错误，触发 CPU 异常

**页错误（Page Fault）**

访问不存在的虚拟页，需要内核处理缺页

> 用户态与内核态切换代价？
> 
> *   切换涉及：**模式切换 + 上下文保存/恢复 + TLB flush**
>     
> *   通常代价较大，频繁切换会降低性能（所以如系统调用要尽量精简）
>     

* * *

其他
==

操作系统该要介绍
--------

操作系统（Operating System，简称 OS）是管理计算机硬件与软件资源的系统软件，它是用户与硬件之间的桥梁。主要有以下几方面：

1.  **资源管理者**：OS 管理计算机的各类资源，如 CPU、内存、磁盘、I/O 设备。它负责资源的分配与回收，提高系统整体效率。
    
2.  **程序运行的支撑环境**：OS 为应用程序提供运行环境，包括进程调度、内存管理、文件系统、系统调用接口等。
    
3.  **抽象和封装**：OS 把复杂底层硬件进行抽象，比如将硬件资源抽象为文件、进程、虚拟地址空间，使编程更加简洁统一。
    
4.  **并发控制者**：操作系统支持多任务并发执行，通过进程与线程调度、同步与互斥机制，保证程序的正确性与效率。
    
5.  **系统安全与访问控制**：OS 提供权限控制、用户管理、防止进程越权访问，确保系统安全稳定运行。
    

常见的操作系统包括 Linux、Windows、macOS 等，Linux 在服务器、嵌入式和云计算中被广泛使用。

并发和并行
-----

并发（Concurrency）和并行（Parallelism）都涉及多个任务的执行，但关注点不同：

  

并发（Concurrency）

并行（Parallelism）

定义

**同一时间段**

内多个任务交替进行

**同一时刻**

，多个任务同时真正进行

本质

**逻辑上的同时**

**物理上的同时**

场景

单核 CPU 上多任务切换

多核 CPU 上任务同时运行

举例

多线程交替打印数字

多线程分别处理不同任务同时进行

**举个类比**：

*   并发像一个服务员同时接多个桌的订单，来回切换服务；
    
*   并行则像多个服务员分别服务各桌，真正同时进行。
    

在操作系统中：

*   并发依赖于进程/线程的切换机制；
    
*   并行依赖于多核 CPU 的硬件能力。
    

现代系统通常同时使用并发和并行来提高性能。

* * *

程序的完整执行过程
---------

一个程序从运行到结束，大致可以分为以下几个阶段：

1.  **加载（Loading）**：
    

*   用户通过命令或点击图标启动程序。
    
*   操作系统通过程序的可执行文件（如 ELF 或 PE）创建进程，并将其代码段、数据段加载到内存。
    

3.  **创建进程（Process Creation）**：
    

*   操作系统为其分配唯一的 PID。
    
*   初始化用户栈、堆、寄存器，建立虚拟地址空间，创建 PCB（进程控制块）。
    

5.  **调度执行（Scheduling & Execution）**：
    

*   进程被加入就绪队列，等待 CPU 调度。
    
*   CPU 调用调度器选择此进程后开始执行，其指令被逐条执行。
    
*   若有系统调用（如读取文件、网络通信），会陷入内核态执行对应功能。
    

7.  **状态切换（State Transition）**：
    

*   进程可能因 I/O 阻塞、时间片用完、主动让出 CPU 等进入等待或就绪状态。
    
*   操作系统维护调度队列，决定下次运行哪个进程。
    

9.  **终止（Termination）**：
    

*   程序执行完毕或被终止（exit/kill）。
    
*   操作系统回收资源（内存、文件句柄等），更新 PCB 状态为退出，最终清除该进程。
    

  

热门合集回顾

欢迎订阅我们的Cookbook知识合集，目前《**MySQL数据库**》、《Redis**数据库**》和 《**Go语言**》等合集已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQl7ZWgibZwFCfq5LKkol8ld1XOU3jIiccf0u9aMI2xMLMTA1opQZgGxLDicbVZbtfsbDxEGcDN5npQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3863027493087100937&scene=173&sessionid=1740445291&enterid=1740445292&from_msgid=2247484754&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2bHib5IibxYuiaylKicCUqaicIgibvsrZzYyM4zfALY1DNDfx4wrHIEoGk6wA/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3872358459978956805&scene=173&sessionid=1740535581&enterid=1740535582&from_msgid=2247484881&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkwZaozibeePjvAFiaLhkXNPzRNcZGQAaoKeE0t2ay78nG7GTYOzYicdNwaTqrqbtVE87thE9z1armew/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3874583087514271749&scene=173&subscene=&sessionid=svr_f2d6b3390fc&enterid=1740710012&from_msgid=2247485127&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmJrNdnZf2icvLsDk3V223j9QCt0dY3FX1XEEdtZVyVq1hyBREAXF5XhOeXS1BbxV0yAVCfPKiaMYwA/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3878204015292858377&scene=126#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmJrNdnZf2icvLsDk3V223j9aVriboJlWGW8o32nBlHPRnLtf58ZoYRXD05G5I4TiclRrJLnxyJE9g0A/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3877512012947144711&scene=126#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZcjzIdDwqQNYnFw7cqW9ef5aMiav3BJgGG4uOCV08r0HGho8ib9TjiaiaibQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247485348&idx=1&sn=6f7de0df609ad0691e1ce455496d54da&scene=21#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZ0qadWkMmy4ZfZDkQF1TtVmLqnaJ261iblulm1urVt4qGFC8HQ9USxLQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3972105647054798849&subscene=0&scenenote=https%3A%2F%2Fmp.weixin.qq.com%2Fs%3F__biz%3DMzA4Mzc2ODc2Ng%3D%3D%26mid%3D2247485421%26idx%3D1%26sn%3D267c15faff0411888333239cd291bdf7%26chksm%3D9ee0f862243f8e9eedbacfc5eb579c2a6e395ba5d12718333edfcd6d715274662f43964a2511%26scene%3D0%26xtrack%3D1%26key%3Ddaf9bdc5abc4e8d031669e4b31ad03bd0a7f85f6d20be04bf15348ab596d84fbdbb706c98a946ad38ff311172496c5ae0d0531a127036b1a8f512e4810b3098bc64e63dda6dd815bc64b90ee3a0833576126ce9daed7338358e30de14e7969144807abc03f0e99d6ee0954e2c3ad502bab1c97d39fcdbd1ad1df7980f44bd44c%26ascene%3D15%26uin%3DMTI3Nzg3ODg3MQ%253D%253D%26devicetype%3DiMac%2BMac14%252C9%2BOSX%2BOSX%2B13.2.1%2Bbuild\(22D68\)%26version%3D13080215%26nettype%3DWIFI%26lang%3Dzh_CN%26session_us%3Dgh_c0ff303a35ed%26countrycode%3DBS%26fontScale%3D100%26exportkey%3Dn_ChQIAhIQt1dM2ihFkEuCCMQ%252FjktHxhKQAgIE97dBBAEAAAAAAHIWMWwxOt8AAAAOpnltbLcz9gKNyK89dVj0dRkMjH9qU6WPPx%252Bb4DJK5it%252FUJHUyCfrLVw%252Bns6nxwkXSMrAK%252FhSRI5sePAkn%252FGPf%252Bf9KQvdqCH3tdI2jEGojvCG9M02%252Bk2XkA8DQAYI%252B2aXTBegDXEU1SBJSZohAQ4JZUjGhV3bv2harb09%252BUc4RRvgmX4agT7VU76p2UExOgzE2ffbxrnZX9wzzypczcgt48sGlXt83jwbP8SXkR3nGzU3rZwDIVxmYs1M9FUD7Un8Ivb898JEEuxvqClmwGpjLFjmy4s3Dt22wVY8r2MTDXCiWwc80oOmQuSsABMIAEN%252BXVu8UiC6XW6s%26acctmode%3D0%26pass_ticket%3DSMWcH0UcP3qj3%252BPtVz3tmk4JrwibxgZW6QJtllCatjtgDzt2erRTWK1vVRlY1Q2F%26wx_header%3D0%26fasttmpl_type%3D0%26fasttmpl_fullversion%3D7724756-zh_CN-zip%26fasttmpl_flag%3D1&nolastread=1#wechat_redirect)

  

交流群

  

![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplyFHkECRJia53jeJzvw3iaI1PzYaf8I4x6PV6ekINKz1mjLqrZe4xw0GNVXcPyYxTQx1Uypbc4lQ3w/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)

  

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言