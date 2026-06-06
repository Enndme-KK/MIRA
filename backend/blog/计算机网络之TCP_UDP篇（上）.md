     计算机网络之TCP/UDP篇（上） \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

计算机网络之TCP/UDP篇（上）
=================

原创 李歘歘 编程Cookbook 2025-05-07 10:02 山西

> 原文地址: [https://mp.weixin.qq.com/s/2K7jtQqOmOSy6x3RkEHYiw](https://mp.weixin.qq.com/s/2K7jtQqOmOSy6x3RkEHYiw)

> 大家好，这里是编程Cookbook。本文详细介绍计算机网络中的TCP/UDP协议相关的内容，包括单不限于基础概念、连接的建立与断开、TCP可靠传输的实现等。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapnS3Khk6yBECt672dnYzejBaRXia86IUAy0XkDtacIQMZXTgTSPR1ILl2UykAcdlmlzV3nBCEdS4JQ/640?wx_fmt=png&from=appmsg)

* * *

**目录**

*   什么是 TCP 连接？
    
*   什么是 UDP 连接？
    
*   TCP 和 UDP 对比
    
*   TCP 是用来解决什么问题的？
    
*   UDP 是用来解决什么问题的？
    
*   TCP 和 UDP 分别对应的常见应用层协议有哪些？
    
*   为什么要 TCP，IP 层实现控制不行吗？
    
*   TCP 三次握手（Three-Way Handshake）
    
*   TCP 四次挥手（Four-Way Handshake）
    
*   TCP 初始序列号 ISN
    
*   TCP 三次握手时，发送 SYN 之后就宕机了会怎么样？
    
*   SYN Flood 攻击
    
*   三次握手过程中可以携带数据吗？
    
*   除了四次挥手，还有什么方法断开连接？
    
*   TCP 挥手的 TIME\_WAIT 状态
    

* * *

TCP/UDP 基础概念
============

### 什么是 TCP 连接？

TCP（Transmission Control Protocol，传输控制协议）是**面向连接的、可靠的、基于流的传输层协议**。TCP 报文段如下所示：

![TCP 报文段](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapnS3Khk6yBECt672dnYzejBIoz1Ln7lWvr3CDnX13BGzgTNicvPGnmCn2viaQj5fDS4bwnKY0oQQDWQ/640?wx_fmt=png&from=appmsg)TCP 报文段的首部通常为 **20 字节（无选项时）**，最大可扩展至 **60 字节**。具体结构如下：

**字段**

**长度（字节）**

**说明**

**源端口（Source Port）**

2

发送方的端口号（如 `54321`）

**目的端口（Destination Port）**

2

接收方的端口号（如 `80` 表示 HTTP）

**序列号（Sequence Number）**

4

本报文段数据的第一个字节的编号（用于数据排序）

**确认号（Acknowledgment Number）**

4

期望收到的下一个字节的序号（用于确认接收）

**数据偏移（Data Offset）**

4 bits

TCP 首部长度（以 4 字节为单位，最小 `5`→ 20 字节）

**保留（Reserved）**

6 bits

未使用，必须置 `0`

**控制标志（Flags）**

6 bits

用于连接控制（如 `SYN`, `ACK`, `FIN`）

**窗口大小（Window Size）**

2

接收方的可用缓冲区大小（流量控制）

**校验和（Checksum）**

2

校验首部 + 数据的完整性（含伪首部，类似 UDP）

**紧急指针（Urgent Pointer）**

2

仅当 `URG=1` 时有效，指向紧急数据的末尾

**选项（Options）**

可变（0-40字节）

可选字段（如 MSS、窗口缩放因子、时间戳等）

**填充（Padding）**

可变

确保选项字段对齐 4 字节边界

**数据（Data）**

可变

上层应用数据（如 HTTP 请求、文件内容等）

**TCP 连接的特点：**

*   **`面向连接`**：通信前，必须通过“三次握手”建立连接，确保双方准备好数据传输。
    
*   **`可靠传输`**：TCP 采用 **确认机制（ACK）、超时重传、流量控制、拥塞控制**，确保数据不丢失、不重复、按序到达。
    
*   **`基于流`**：TCP 以字节流（Byte Stream）形式传输数据，没有明确的消息边界，需要应用层自行处理分包和粘包。
    
*   **全双工**：双方可以同时发送和接收数据。
    
*   **有序传输**：TCP 通过 **序列号（Sequence Number）** 确保数据按正确顺序到达。
    

**TCP 连接建立过程（简要）**：

1.  **三次握手**：保证双方通信能力，并初始化必要的参数（如序列号）。
    
2.  **数据传输**：通过滑动窗口、超时重传、ACK 确保可靠传输。
    
3.  **四次挥手**：确保数据完整性后关闭连接。
    

* * *

### 什么是 UDP 连接？

UDP（User Datagram Protocol，用户数据报协议）是**无连接的、不可靠的、基于报文的传输层协议**。 其数据报格式包含 **首部（Header）** 和 **数据部分（Data）**。此外，在计算校验和时还会用到 **伪首部（Pseudo Header）**。UDP 数据报如下所示：

UDP 数据报由 **8字节首部 + 数据部分** 组成，具体结构如下：![UDP数据报格式](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapnS3Khk6yBECt672dnYzejBW2V3HjZ8aiathwMfPcotRDxjoEBfS3R9ibBMmu6LI50icLBsRUBPSl9tA/640?wx_fmt=png&from=appmsg)**伪首部** 仅用于 **校验和计算**，**不会真正传输**。它的作用是确保数据报被正确路由到目标 IP 和端口，防止 IP 欺骗或错误转发：

![UDP 数据报的首部和伪首部](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapnS3Khk6yBECt672dnYzejBDpcmf8jAe1BIxzFRE7SPdiaibAiaqIn3V7dHsPERbRumfnXBsbTKm4u8A/640?wx_fmt=png&from=appmsg)

UDP 数据报的首部和伪首部

**UDP 的特点：**

*   **无连接**：发送数据前不建立连接，接收方随时可以处理数据。
    
*   **不可靠**：不保证数据到达，不保证数据顺序，也不提供重传机制。
    
*   **基于报文**：数据以独立的 **UDP 报文（Datagram）** 发送，每个报文是完整的，没有流的概念。
    
*   **低开销**：UDP **头部仅 8 字节**，较 TCP（20 字节）开销小，适用于低延迟场景。
    
*   **适合实时传输**：UDP 适用于 **音视频、在线游戏、DNS 查询** 等场景，即使部分数据丢失，也不会影响整体体验。
    

**UDP 传输过程：**

1.  发送端直接将数据封装成 **UDP 数据报**，通过 IP 层发送给目标主机。
    
2.  接收端从 UDP 缓冲区获取数据报，并交给应用层处理（但可能丢包、乱序）。
    

* * *

### TCP 和 UDP 对比

**对比项**

**TCP（传输控制协议）**

**UDP（用户数据报协议）**

**是否连接**

`面向连接`

，需建立连接（3 次握手）

`无连接`

，直接发送数据

**可靠性**

`可靠传输`

，保证数据不丢失、不重复、按序到达

`不可靠传输`

，可能丢包、乱序、重复

**数据边界**

`面向字节流`

，无明确的消息边界，可能粘包

`面向数据报`

，有独立的数据包边界

**传输效率**

开销较大，需要维护连接和状态

轻量级，无需连接管理，低延迟

**流量控制**

通过滑动窗口调整传输速率

无流量控制，可能导致接收方过载

**拥塞控制**

通过 AIMD 算法防止网络拥塞

无拥塞控制，可能造成网络拥塞

**应用场景**

需要高可靠性，如 HTTP、FTP、数据库

需要低延迟，如视频流、DNS、VoIP

* * *

### TCP 是用来解决什么问题的？

TCP 主要用于解决以下问题：

1.  **可靠传输**：确保数据能够按序、完整地传输，避免数据丢失、重复或乱序。
    
2.  **流量控制**：通过滑动窗口机制，控制发送方的发送速率，避免接收方缓冲区溢出。
    
3.  **拥塞控制**：通过拥塞窗口和算法（如慢启动、拥塞避免），避免网络拥塞。
    
4.  **连接管理**：通过三次握手和四次挥手，确保连接的建立和释放是可靠的。
    

**典型应用场景**：

*   文件传输（如 FTP）
    
*   网页浏览（如 HTTP/HTTPS）
    
*   电子邮件（如 SMTP）
    
*   数据库访问
    

* * *

### UDP 是用来解决什么问题的？

UDP 主要用于解决以下问题：

1.  **低延迟传输**：无需建立连接，直接发送数据，适合对实时性要求高的场景。
    
2.  **简单高效**：头部开销小，传输效率高，适合轻量级通信。
    
3.  **广播和多播**：支持一对多通信，适合广播和多播场景。
    

**典型应用场景**：

*   实时音视频传输（如 VoIP、视频会议）
    
*   在线游戏
    
*   DNS 查询
    
*   广播和多播应用
    

* * *

### TCP 和 UDP 分别对应的常见应用层协议有哪些？

**协议类型**

**常见应用层协议**

**TCP**

HTTP/HTTPS（网页浏览）、FTP（文件传输）、SMTP（电子邮件）、SSH（远程登录）、Telnet

**UDP**

DNS（域名解析）、DHCP（动态主机配置）、SNMP（网络管理）、TFTP（简单文件传输）

* * *

### 为什么要 TCP，IP 层实现控制不行吗？

首先需要明白TCP，UDP 和 IP 协议之前的区别：

*   **TCP** 适合**可靠传输**，提供流量控制、拥塞控制，保证数据有序。
    
*   **UDP** 适合**实时传输**，低延迟、高吞吐，但可能丢包、乱序。
    
*   **IP 层**只是**尽力传输**，TCP 是在其基础上提供可靠性。
    

IP 层（互联网协议）只负责**无连接、尽力而为（Best-effort）的数据传输**，但它本身存在以下问题：

1.  **不可靠**：IP 数据报可能丢失、乱序、重复，应用层需要额外处理。
    
2.  **无流量控制**：IP 层不会限制发送速率，可能导致接收方过载。
    
3.  **无拥塞控制**：IP 层不会检测网络拥塞，可能导致全网性能下降。
    

**TCP 之所以存在，是为了弥补 IP 层的不足，提供可靠、稳定的传输。**  
如果没有 TCP，应用层需要自己处理丢包、重传、乱序等复杂问题，大大增加了开发难度。

* * *

TCP 连接建立与断开
===========

### TCP 三次握手（Three-Way Handshake）

TCP 是**面向连接**的协议，在数据传输前，通信双方需要通过 **三次握手（Three-Way Handshake）** 建立连接，确保双方都具备发送和接收数据的能力。

![用“三次握手”建立 TCP 连接](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapnS3Khk6yBECt672dnYzejBc3qSueOUB0ZqabWzAoYDXcaFud04pfkibOKmP1CCdfq7OLJXEdiakZtQ/640?wx_fmt=png&from=appmsg)

用“三次握手”建立 TCP 连接

#### 三次握手的过程

假设 **客户端（Client）** 要与 **服务器（Server）** 建立 TCP 连接，三次握手的步骤如下：

> 1.  SYN = 1，seq = x。
>     
> 2.  SYN = 1，ACK = 1，seq = y，ack = x + 1。
>     
> 3.  ACK = 1，seq = x + 1，ack = y + 1。
>     

1️⃣ **第一次握手（Client → Server，发送 SYN）**

*   客户端发送一个 **SYN（同步）** 报文，请求建立连接，并携带一个 **初始序列号 ISN（Initial Sequence Number）**。
    
*   `SYN=1, seq=x`
    
*   此时，客户端进入 **SYN-SENT** 状态。
    

2️⃣ **第二次握手（Server → Client，发送 SYN-ACK）**

*   服务器收到 **SYN** 请求后，回应一个 **SYN-ACK** 报文，表示同意连接，并指定自己的初始序列号 ISN（y）。
    
*   `SYN=1, ACK=1, seq=y, ack=x+1`
    
*   此时，服务器进入 **SYN-RECEIVED** 状态。
    

3️⃣ **第三次握手（Client → Server，发送 ACK）**

*   客户端收到 **SYN-ACK** 后，回复一个 **ACK** 报文，确认连接建立，并表明自己可以发送数据了。
    
*   `ACK=1, seq=x+1, ack=y+1`
    
*   客户端进入 **ESTABLISHED（已建立连接）** 状态。
    
*   服务器收到 ACK 后，也进入 **ESTABLISHED** 状态，连接正式建立。
    

📌 **完成三次握手后，双方可以正式开始数据传输。**

* * *

### TCP 四次挥手（Four-Way Handshake）

TCP 连接关闭时，需要**四次挥手（Four-Way Handshake）** 来保证数据完全传输，并确保双方都同意断开连接。![用“四次挥手”释放 TCP 连接](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapnS3Khk6yBECt672dnYzejBoCqa8oBPLsjoP9QRGS9guUWOSClK9kAFn8cc6xjZQVtfZT2qicibia6ow/640?wx_fmt=png&from=appmsg)

#### 四次挥手的过程

假设 **客户端（Client）** 先发起关闭连接的请求，四次挥手的步骤如下：

> 1.  FIN = 1，seq = u。
>     
> 2.  ACK = 1，seq = v，ack = u + 1。
>     
> 3.  FIN = 1，ACK = 1，seq = w，ack = u + 1。
>     
> 4.  ACK = 1，seq = u + 1，ack = w + 1。
>     

1️⃣ **第一次挥手（Client → Server，发送 FIN）**

*   客户端发送 **FIN（Finish）** 报文，表示**不再发送数据**，但仍可以接收数据。
    
*   `FIN=1, seq=u`
    
*   客户端进入 **FIN-WAIT-1** 状态。
    

2️⃣ **第二次挥手（Server → Client，发送 ACK）**

*   服务器收到 **FIN** 后，发送一个 **ACK** 确认。
    
*   `ACK=1, seq=v, ack=u+1`
    
*   服务器进入 **CLOSE-WAIT** 状态，客户端进入 **FIN-WAIT-2** 状态。
    
*   服务器仍然可能需要处理未完成的任务，因此连接**暂时不会关闭**。
    

3️⃣ **第三次挥手（Server → Client，发送 FIN）**

*   服务器处理完数据后，向客户端发送 **FIN** 报文，表示**自己也不再发送数据**。
    
*   `FIN=1, seq=w, ack=u+1`
    
*   服务器进入 **LAST-ACK** 状态。
    

4️⃣ **第四次挥手（Client → Server，发送 ACK）**

*   客户端收到 **FIN** 后，回复一个 **ACK** 报文，表示**确认断开**。
    
*   `ACK=1, seq=u+1, ack=w+1`
    
*   客户端进入 **TIME-WAIT** 状态，等待 **2MSL（最大报文生存时间）** 后，才真正关闭。
    
*   服务器收到 ACK 后，立即进入 **CLOSED（关闭）** 状态，连接完全关闭。
    

📌 **为什么服务器的 ACK 和 FIN 不能合并？**

*   服务器在接收到 **FIN** 后，可能仍然有未发送的数据，所以需要 **先发送 ACK，处理完数据后，再发送 FIN**。
    

* * *

### TCP 初始序列号 ISN

**ISN 的定义**

*   **ISN（Initial Sequence Number）** 是 TCP 连接建立时，每个**通信方**选定的**起始序列号**，用于数据传输中的**字节编号**。
    
    > 如在 **TCP 三次握手** 过程中：
    

*   **客户端** 发送 **SYN** 请求，并携带自己的 **ISN（x）**。
    
*   **服务器** 回复 **SYN-ACK**，并携带自己的 **ISN（y）**。
    

**ISN 的作用**

1.  解决 TCP 可靠传输中的**数据编号问题**：**TCP 以字节为单位** 进行数据传输，每个字节都需要一个序列号。ISN 作为**初始编号**，确保每个 TCP 段都有唯一的序列号，方便数据接收端**按序重组数据**。
    
2.  防止 TCP 连接中的数据包混淆：**TCP 连接断开后**，可能仍有旧的 TCP 报文在网络中**滞留**。TCP 采用**动态 ISN 生成**，让每次连接的 ISN **随机变化**，防止旧连接数据包干扰新连接。
    

* * *

**ISN 的取值**

*   TCP **初始序列号 ISN（Initial Sequence Number）** 并不是固定的，而是**动态生成**的。
    

**ISN 的生成方式**

*   **传统方法**：每次连接 ISN 可能固定为 0，但这样容易被攻击者预测，造成**数据包劫持**。
    
*   **现代方法**：ISN 通常使用**时间戳加随机数**，防止连接劫持：
    
        ISN = 当前时间戳 + 随机增量
    
*   现代操作系统（如 Linux、Windows）采用**基于时间的 ISN 生成算法**，让 ISN **随着时间增加，确保安全性**。
    

* * *

### TCP 三次握手时，发送 SYN 之后就宕机了会怎么样？

假设客户端发送 **SYN** 之后，宕机了：

*   服务器收到了 **SYN**，并回复 **SYN-ACK**，但客户端已经宕机，无法回复 **ACK**。
    
*   服务器会一直等待 **ACK**，但由于没有响应，会**重传 SYN-ACK** 若干次（通常是 3-6 次）。
    
*   最后，服务器会超时，进入 **CLOSED** 状态，释放资源。
    

**注意：**

*   每次 **SYN-ACK 重传的间隔不是固定的**，而是 **指数退避（Exponential Backoff）** 的策略（1s → 2s → 4s → 8s → 16s → 32s），每次重传的间隔会逐渐增加。
    

📌 **影响：**

*   服务器的资源（如连接队列）会被占用，可能导致 **SYN Flood** 攻击。
    

* * *

### SYN Flood 攻击

**SYN Flood（SYN 泛洪攻击）** 是一种 **DoS（拒绝服务攻击）**，利用 TCP 三次握手的机制，导致服务器资源耗尽。

#### 攻击原理

*   攻击者伪造大量 **SYN** 请求，但不发送 **ACK**，导致服务器一直等待（SYN-RECEIVED 状态），耗尽服务器的资源（如半连接队列），无法处理新的请求，造成拒绝服务（DoS）。
    

#### 防御措施

**1\. 增加半连接队列大小**

*   **原理**：通过增大服务器的半连接队列（SYN 队列）容量，可以暂时缓解大量 SYN 报文导致的队列溢出问题。
    
*   **实现**：
    

*   调整操作系统的 TCP 参数，例如 `net.ipv4.tcp_max_syn_backlog`（Linux 系统）。
    
*   增大服务器的内存资源，以支持更大的队列。
    

* * *

**2\. 减少 SYN+ACK 重试次数**

*   **原理**：当服务器发送 SYN+ACK 后未收到客户端的 ACK 时，会进行多次重试。减少重试次数可以更快地释放半连接资源。
    
*   **实现**：
    

*   调整操作系统的 TCP 参数，例如 `net.ipv4.tcp_synack_retries`（默认是5，Linux 系统）。
    

* * *

**3\. 启用 SYN Cookie 机制**

*   **原理**：SYN Cookie 是一种防御 SYN Flood 攻击的技术。服务器在**收到 SYN 报文后，不立即分配资源，而是通过加密算法生成一个 Cookie 值作为初始序列号**。只有**收到合法的 ACK 报文后，服务器才会分配资源**。
    
*   **实现**：
    

*   在 Linux 系统中，启用 SYN Cookie：`sysctl -w net.ipv4.tcp_syncookies=1`。
    
*   思想是：服务器**不再维护 SYN 半连接队列**，而是基于客户端的 SYN 报文计算出一个“Cookie”（即特定格式的 ISN，初始序列号），并在 SYN+ACK 报文中返回给客户端。客户端在第三次握手（ACK 报文）中返回这个 Cookie，服务器通过计算验证它的正确性，再正式建立连接。
    

*   **优点**：
    

*   无需维护半连接队列，节省资源。
    
*   有效抵御伪造源 IP 的 SYN Flood 攻击。
    

> **半连接状态分配的典型资源有哪些？**
> 
> *   内存资源：服务器需在内存中开辟空间记录半连接相关信息，如客户端 IP 地址、端口号、连接请求时间、序列号等。
>     
> *   连接队列资源：服务器设置了专门的半连接队列（SYN 队列）。
>     

### 三次握手过程中可以携带数据吗？

**简短回答**：**理论上可以，但通常不携带，实际应用中只有第三次握手可能携带数据。**

* * *

#### 三次握手过程分析

在 TCP 三次握手的过程中，只有第三次握手才能发送数据：

*   **普通 TCP**：
    
        客户端 -> 服务器: SYN服务器 -> 客户端: SYN+ACK客户端 -> 服务器: ACK客户端 -> 服务器: 数据包
    

*   需要 **额外一次 RTT** 之后才能发送数据。
    

*   **第三次握手携带数据**：
    
        客户端 -> 服务器: SYN服务器 -> 客户端: SYN+ACK客户端 -> 服务器: ACK + 数据包
    

*   直接在第三次握手的 `ACK` 报文中携带数据，**减少一次 RTT**。
    

* * *

**为什么第一次、第二次握手不能携带数据？**

*   TCP 规定 `SYN` 报文 **不能携带数据**，因为**此时连接还未建立，无法确认对方是否能正确接收数据**。
    
*   服务器收到 `SYN` 后，需要分配资源，并在 `SYN + ACK` 里回复自己的初始序列号，因此 **不能提前接收数据**。
    

* * *

**为什么第三次握手可以携带数据？**

*   **连接已经建立**（服务器收到 `ACK` 之后，连接状态变为 `ESTABLISHED`）。
    
*   **服务器已经具备接收能力**，理论上可以直接处理数据。
    
*   **减少一次 RTT（往返时延）**，提高传输效率。
    

* * *

#### 特殊情况：TCP Fast Open（TFO）

**TCP Fast Open（TFO）** 是 TCP 的一个优化，它允许 **在第一步 SYN 报文中携带数据**，但前提是：

*   **客户端和服务器都支持 TFO**。
    
*   **客户端之前已经和服务器通信过，并缓存了 TFO Cookie**。
    
*   **服务器只有在确认 TFO Cookie 合法后，才会处理数据**。
    
*   **SYN 携带的数据在服务器接收到 SYN+ACK 之后才能被处理**。
    

**TFO 的工作流程**

1.  **第一次握手（SYN）**：
    

*   客户端发送 SYN 报文，并在报文中携带一个**特殊的 TFO Cookie**（由服务器在**之前的连接**中生成）。
    
*   客户端可以在 SYN 报文中携带数据（例如 HTTP 请求）。
    

3.  **第二次握手（SYN+ACK）**：
    

*   服务器验证 TFO Cookie 的合法性。
    
*   如果 Cookie 有效，服务器可以在 SYN+ACK 报文中携带响应数据。
    

5.  **第三次握手（ACK）**：
    

*   客户端发送 ACK 报文，确认服务器的响应。
    
*   连接正式建立。
    

* * *

### 除了四次挥手，还有什么方法断开连接？

1.  **RST（Reset）强制断开**
    

*   直接发送 **RST** 报文，立即终止连接，不等待对方确认。
    
*   适用于**异常情况下**的连接终止（如端口错误、程序崩溃）。
    

3.  **超时自动关闭**
    

*   如果**长时间没有数据传输**，连接可能被 **超时机制（Keep-Alive 机制）** 自动关闭。可以命令设置 TCP Keepalive 参数：
    
    > sysctl -w net.ipv4.tcp\_keepalive\_time=600 # 600 秒后开始检测 sysctl -w net.ipv4.tcp\_keepalive\_intvl=75 # 每次检测间隔 75 秒 sysctl -w net.ipv4.tcp\_keepalive\_probes=9 # 最多检测 9 次
    

* * *

### TCP 挥手的 TIME\_WAIT 状态

**简短回答：**  
`TIME_WAIT` 状态的存在是为了 **`确保对方正确关闭连接`** 和 **`避免旧连接影响新连接`**。TCP 在主动关闭连接的一方需要等待 **2MSL（最大报文生存时间的两倍）** 后才能彻底释放连接资源，防止未收到的 FIN 报文或延迟的旧数据干扰新连接。

#### 1\. 什么是 TIME\_WAIT 状态？

*   **TIME\_WAIT** 是 TCP 连接断开过程中的一个状态，出现在**主动关闭方**（即先发送 FIN 报文的一方）。
    
*   当主动关闭方发送 `FIN` 报文并接收到对方的 `FIN + ACK` 后，会进入 `TIME_WAIT` 状态。
    
*   `TIME_WAIT` 状态会持续 **2MSL（Maximum Segment Lifetime，最大报文生存时间的两倍）**，之后连接才会彻底关闭。
    

* * *

#### 2\. 为什么需要 TIME\_WAIT 状态？

##### 1\. 确保对方正确关闭连接（可靠性保证）

*   在四次挥手中，主动关闭方发送**最后**一个 `ACK` 报文后，需要等待一段时间，以确保对方能够收到这个 `ACK`。
    
*   如果 `ACK` 丢失，对方会重传 `FIN` 报文，主动关闭方可以重新发送 `ACK`。
    

📌 **示例：如果 TIME\_WAIT 过早释放**

    1.  客户端 -> 服务器: FIN2.  服务器 -> 客户端: ACK3.  服务器 -> 客户端: FIN （ACK 丢失）4.  客户端已关闭（但服务器仍在等待 ACK）5.  服务器重发 FIN，客户端已经不在，服务器永远等待超时

🔹 **`TIME_WAIT` 让客户端有机会重新发送 `ACK`，防止这种情况发生！**

* * *

##### 2\. 避免旧连接数据影响新连接（延迟数据问题）

*   在网络中，可能存在延迟的报文（即旧连接的报文）。
    
*   如果立即关闭连接，这些延迟报文可能会被误认为是新连接的报文，导致数据混乱。
    
*   `TIME_WAIT` 状态**确保旧连接的报文在网络中完全消失**，避免干扰新连接。
    

📌 **示例：如果 TIME\_WAIT 过早释放**

    1.  旧连接（A）正在传输数据，但关闭过早，没有进入 TIME_WAIT。2.  旧连接（A）上的某个数据包在网络中延迟到达。3.  服务器开启新连接（B），端口号与旧连接相同。4.  旧数据包误入新连接（B），导致数据混乱！

🔹 **`TIME_WAIT` 确保旧连接的残余数据在 2MSL 期间自然消亡，避免影响新连接！**

* * *

#### 3\. TIME\_WAIT 的持续时间—— 2MSL

*   **MSL（Maximum Segment Lifetime）**：报文在网络中的最大生存时间，通常为 30 秒到 2 分钟。
    
*   **2MSL**：确保报文在网络中完全消失的时间。
    

在 Linux 系统中，`TIME_WAIT` 的默认持续时间是 60 秒（即 2MSL=60 秒）。

* * *

#### 4\. TIME\_WAIT 导致的问题及其解决方案

在**高并发服务器**（如 Nginx 代理、大量短连接应用）中，`TIME_WAIT` 可能导致 **大量端口占用，系统资源耗尽**。

在高并发场景下，可以通过以下方式优化 `TIME_WAIT` 状态：

##### （1）启用 TCP 重用（SO\_REUSEADDR 和 SO\_REUSEPORT）

*   允许**重用处于 `TIME_WAIT` 状态的端口**。
    
*   在 Linux 系统中，可以通过以下代码启用：
    
        int opt = 1;setsockopt(sockfd, SOL_SOCKET, SO_REUSEADDR, &opt, sizeof(opt));setsockopt(sockfd, SOL_SOCKET, SO_REUSEPORT, &opt, sizeof(opt));
    

##### （2）调整 TCP 参数

*   减少 `TIME_WAIT` 状态的持续时间或者 `TIME_WAIT` 连接的最大数量，**超出后直接关闭最早的连接**。
    
        sysctl -w net.ipv4.tcp_tw_reuse=1      # 允许重用 TIME_WAIT 状态的连接sysctl -w net.ipv4.tcp_tw_recycle=1    # 快速回收 TIME_WAIT 状态的连接（不推荐）sysctl -w net.ipv4.tcp_fin_timeout=10  # 减少 FIN_WAIT_2 状态的超时时间
    

##### （3）使用长连接

*   减少短连接的频繁创建和关闭，从而减少 `TIME_WAIT` 状态的数量。
    

  

  

热门文章回顾

欢迎订阅我们的Cookbook知识合集，目前《**MySQL数据库**》、《Redis**数据库**》和 《**Go语言**》等已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQl7ZWgibZwFCfq5LKkol8ld1XOU3jIiccf0u9aMI2xMLMTA1opQZgGxLDicbVZbtfsbDxEGcDN5npQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3863027493087100937&scene=173&sessionid=1740445291&enterid=1740445292&from_msgid=2247484754&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2bHib5IibxYuiaylKicCUqaicIgibvsrZzYyM4zfALY1DNDfx4wrHIEoGk6wA/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3872358459978956805&scene=173&sessionid=1740535581&enterid=1740535582&from_msgid=2247484881&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkwZaozibeePjvAFiaLhkXNPzRNcZGQAaoKeE0t2ay78nG7GTYOzYicdNwaTqrqbtVE87thE9z1armew/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3874583087514271749&scene=173&subscene=&sessionid=svr_f2d6b3390fc&enterid=1740710012&from_msgid=2247485127&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmJrNdnZf2icvLsDk3V223j9QCt0dY3FX1XEEdtZVyVq1hyBREAXF5XhOeXS1BbxV0yAVCfPKiaMYwA/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3878204015292858377&scene=126#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmJrNdnZf2icvLsDk3V223j9aVriboJlWGW8o32nBlHPRnLtf58ZoYRXD05G5I4TiclRrJLnxyJE9g0A/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3877512012947144711&scene=126#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZcjzIdDwqQNYnFw7cqW9ef5aMiav3BJgGG4uOCV08r0HGho8ib9TjiaiaibQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247485348&idx=1&sn=6f7de0df609ad0691e1ce455496d54da&scene=21#wechat_redirect)

  

  

  

  

  

  

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言