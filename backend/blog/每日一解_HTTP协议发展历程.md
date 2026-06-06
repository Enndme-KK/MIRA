     每日一解｜HTTP协议发展历程 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

每日一解｜HTTP协议发展历程
===============

原创 李歘歘 编程Cookbook 2025-07-28 14:30 安徽

> 原文地址: [https://mp.weixin.qq.com/s/axfzQ3eGW\_6udK29A1anSA](https://mp.weixin.qq.com/s/axfzQ3eGW_6udK29A1anSA)

> 大家好，这里是编程Cookbook。今天的每日一解是计算机网络知识：HTTP协议发展历程。  

> **目录**
> 
> *   HTTP/1.1
>     
> 
> *   管道化（Pipelining）是什么？
>     
> 
> *   HTTP 2.0
>     
> 
> *   1\. 二进制分帧（Binary Framing）
>     
> *   2\. 多路复用（Multiplexing）
>     
> *   3\. 头部压缩（Header Compression）
>     
> *   4\. 服务器推送（Server Push）
>     
> *   5\. 优先级和流控制
>     
> 
> *   HTTP 3.0
>     
> 
> *   1\. 基于 UDP 的 QUIC 协议
>     
> *   2\. 内置 TLS 1.3
>     
> *   3\. 0-RTT 握手
>     
> *   4\. 改进的流控制
>     
> *   5\. 连接迁移
>     
> 
>   

HTTP（HyperText Transfer Protocol）协议历经多个版本的演进，旨在提升性能、安全性和可靠性。以下是HTTP 1.1、2.0和3.0的演变和优化：
--------------------------------------------------------------------------------------

HTTP/1.1
--------

### 管道化（Pipelining）是什么？

**HTTP/1.1的管道化（Pipelining）** 是一种优化技术，允许**在同一个TCP连接上并行发送多个HTTP请求**，而无需等待每个请求的响应。

**作用：**

*   在传统的HTTP/1.0中，每个请求/响应必须按顺序进行：发送一个请求，等待响应，然后才能发送下一个请求。
    
*   HTTP/1.1的**管道化**通过允许**多个请求同时发送，从而减少了等待时间和TCP连接的开销**，理论上提高了请求的吞吐量。
    

**工作原理：**

*   在一个TCP连接上，客户端可以连续发送多个HTTP请求，而不需要等待每个请求的响应。也就是说，多个请求可以"排队"（pipelining），而服务端则会按顺序返回响应。
    
*   管道化请求和响应都是基于同一个TCP连接完成的，客户端发送请求后，不需要等待每个响应返回就可以继续发送下一个请求。
    

**限制：**

*   **响应顺序问题**：HTTP/1.1中的管道化**请求必须`按顺序`返回响应**。即使某些请求的处理完成得较快，后面的请求也必须等到前面的请求响应后才能发送，造成**头部阻塞**（Head-of-Line Blocking）问题。
    
*   **服务端支持**：并非所有的服务器和中间代理都支持管道化。
    
*   **浏览器支持**：很多现代浏览器已经不再完全支持HTTP/1.1的管道化，因为它容易导致性能瓶颈。
    

**总结：** HTTP/1.1的管道化尝试通过在**同一连接上并行发送多个请求**来提高效率，但由于**顺序和阻塞问题**，它并**没有广泛解决**性能瓶颈。

* * *

HTTP 2.0
--------

HTTP/2 通过二进制分帧、多路复用、头部压缩、服务器推送和优先级与流控制等特性，显著提升了 Web 性能。这些改进使得 HTTP/2 成为现代 Web 应用的重要基础，特别是在高并发和高延迟的场景下。然而，HTTP/2 仍然依赖 TCP，因此在某些情况下（如网络丢包）性能可能受限，这也是 HTTP/3 进一步改进的方向。

* * *

### 1\. 二进制分帧（Binary Framing）

**核心概念**：

*   HTTP/2 将通信数据分解为更小的**二进制帧**（Frame），每个帧属于一个特定的流（Stream）。
    
*   帧是 HTTP/2 的最小通信单位，所有**请求和响应都被拆分为`多个帧`进行传输**。
    

**帧的结构**：

*   每个帧包含以下字段：
    

*   **长度（Length）**：帧的长度。
    
*   **类型（Type）**：帧的类型【如 HEADERS （传输 HTTP 头部信息）、DATA（ 传输 HTTP 请求或响应的主体数据）、PRIORITY （设置流的优先级）等】。
    
*   **标志（Flags）**：用于控制帧的行为（如是否结束流）。
    
*   **流标识符（Stream ID）**：标识帧所属的流。
    
*   **帧负载（Payload）**：帧的实际数据。
    

**优势**：

*   **高效解析**：二进制格式比 HTTP/1.x 的文本格式**更紧凑，解析速度更快**。
    
*   **灵活性**：帧可以**乱序传输**，接收方**根据流 ID 重新组装**。
    
*   **扩展性**：新的帧类型可以通过扩展协议支持更多功能。
    

* * *

**示例**：

HTTP/1.x（如 HTTP/1.1）使用 纯文本（明文）格式 传输请求和响应，所有内容以人类可读的字符形式表示。

**示例（HTTP/1.1 请求）**：

    GET /index.html HTTP/1.1Host: www.example.comUser-Agent: Mozilla/5.0Accept: text/html

* * *

HTTP/2 将报文转换为 **二进制编码帧（Binary Frames）**，所有数据以紧凑的二进制字节流传输。

*   一个 HTTP 请求可能被拆分为：
    

*   一个 `HEADERS` 帧（包含请求头）。
    
*   多个 `DATA` 帧（包含请求体）。
    

*   这些帧可以在同一个连接上并行传输。
    

**示例（HTTP/2 帧结构）**：

    +-----------------------------------------------+| Length (24 bits)                              |  # 帧长度+---------------+---------------+---------------+| Type (8 bits) | Flags (8 bits)                |  # 帧类型和标志+-+-------------+---------------+---------------+|R| Stream Identifier (31 bits)                |  # 流标识符+=+=============================================+| Frame Payload (0 or more bytes)               |  # 帧数据+-----------------------------------------------+

* * *

### 2\. 多路复用（Multiplexing）

**核心概念**：

*   HTTP/2 允许在 **`同一个 TCP 连接`上`同时`传输`多个`请求和响应**。
    
*   每个请求和响应都被分配一个**唯一的流 ID**，用于标识和区分。
    

**工作原理**：

*   客户端和服务器可以**在一个连接上同时发送多个流的帧**。
    
*   帧根据**流 ID** 进行区分，接收方**将帧重新组装**为完整的请求或响应。
    
*   详细介绍如下：
    

1.  **分帧（Frame）**：HTTP/2将数据分为多个小的“帧”（frame）。每个**帧都有一个标识符，可以属于不同的请求和响应**。请求和响应的数据分解成多个小帧，然后通过单一的连接进行传输。
    
2.  **流（Stream）**：每个**请求/响应都有一个唯一的流标识符**。HTTP/2允许同时在多个流中发送数据，因此可以在一个连接上处理多个请求/响应。
    
3.  **无顺序依赖**：不同于HTTP/1.1的管道化，HTTP/2的多路复用允许请求和响应完全独立地并行处理，避免了头部阻塞问题。响应的顺序不再受到请求发送顺序的限制。
    
4.  **优先级和流控制**：HTTP/2支持请求和响应的优先级控制，客户端可以向服务器声明某些请求的优先级，以便优化资源的调度。
    

**优势**：

*   **解决队头阻塞**：HTTP/1.1 中，一个慢请求会阻塞后续请求。HTTP/2 中，多个请求可以并行处理。
    
*   **减少连接数**：HTTP/1.1 需要多个 TCP 连接来并行处理请求，而 HTTP/2 只需一个连接。
    
*   **降低延迟**：在高延迟网络中，多路复用显著减少了请求的等待时间。
    

**缺点**：

*   **TCP层面仍然存在队头阻塞**：
    

*   HTTP 2.0本身解决了应用层的队头阻塞，但由于**所有请求仍共用一个TCP连接**，**如果`TCP丢包`，整个连接上的所有请求都会受到`影响`**。
    

**示例**：

*   客户端同时请求 HTML、CSS 和 JavaScript 文件。
    
*   服务器在一个连接上并行发送这些文件的帧，客户端根据流 ID 重新组装。
    

* * *

### 3\. 头部压缩（Header Compression）

**核心概念**：

*   HTTP/2 使用 **HPACK** 算法对 HTTP 头部进行压缩。
    
*   **头部字段**被编码为**索引**值，减少了重复传输。
    

**HPACK 的工作原理**：

*   **静态表**：包含 61 个常见的 HTTP 头部字段（如 `:method`、`:path` 等）。
    
*   **动态表**：在连接过程中动态更新的表，用于**存储重复出现的头部字段**。
    
*   **哈夫曼编码**：对头部值进行压缩。
    

**优势**：

*   **减少冗余**：例如，`Cookie` 和 `User-Agent` 等头部字段只需发送一次，后续请求可以复用。
    
*   **节省带宽**：头部压缩显著减少了数据传输量，特别是在高并发场景下。
    

**示例**：

*   第一次请求：
    

*   头部：`:method: GET, :path: /index.html, user-agent: Chrome`
    
*   动态表更新为：`[:method: GET, :path: /index.html, user-agent: Chrome]`
    

*   第二次请求：
    

*   头部：`:method: GET, :path: /style.css, user-agent: Chrome`
    
*   只需发送 `:path: /style.css`，其他字段从动态表中引用。
    

* * *

### 4\. 服务器推送（Server Push）

**核心概念**：

*   服务器可以在客户端请求之前**主动推送资源**。
    
*   推送的资源与原始请求共享同一个连接。
    

**工作原理**：

*   当服务器收到一个请求时，可以预测客户端可能需要其他资源。
    
*   **服务器**发送一个 `PUSH_PROMISE` 帧，**告知客户端即将推送的资源**。
    
*   **客户端**可以选择**接受或拒绝**推送的资源。
    

**优势**：

*   **减少延迟**：客户端无需额外请求资源，服务器可以提前推送。
    
*   **优化加载**：例如，推送 CSS 和 JavaScript 文件，减少页面渲染时间。
    

**示例**：

*   客户端请求 `index.html`。
    
*   服务器推送 `style.css` 和 `script.js`，因为这些资源通常与 HTML 文件一起使用。
    

* * *

### 5\. 优先级和流控制

**优先级（Prioritization）**：

*   **核心概念**：客户端可以为每个流设置优先级，服务器根据优先级处理请求。
    
*   **优先级字段**：
    

*   **流依赖（Stream Dependency）**：指定流的依赖关系。
    
*   **权重（Weight）**：指定流的相对优先级。
    

*   **优势**：
    

*   确保关键资源（如 CSS 和 JavaScript）优先加载。
    
*   优化页面渲染性能。
    

**流控制（Flow Control）**：

*   **核心概念**：HTTP/2 提供了基于流的流量控制机制。
    
*   **工作原理**：
    

*   每个流都有一个流量控制窗口，用于限制发送方可以发送的数据量。
    
*   接收方可以动态调整窗口大小。
    

*   **优势**：
    

*   防止一端发送过多数据导致另一端过载。
    
*   确保每个流都能公平使用带宽。
    

**示例**：

*   客户端请求 HTML、CSS 和 JavaScript 文件，并为 CSS 文件设置更高的优先级。
    
*   服务器优先发送 CSS 文件，确保页面尽快渲染。
    

* * *

HTTP 3.0
--------

HTTP 3.0 基于 QUIC 协议，通过以下改进显著提升了传输性能：

1.  **基于 UDP**：解决了 TCP 的队头阻塞问题，提供了更低的延迟和更高的并发性能。
    
2.  **内置 TLS 1.3**：强制加密通信，提升了安全性。
    
3.  **0-RTT 握手**：减少了首次请求的延迟，提升了用户体验。
    
4.  **改进的流控制**：独立的流控制机制，确保某个流的丢包不会影响其他流。
    
5.  **连接迁移**：支持无缝切换网络，提升了移动端体验。
    

HTTP 3.0 是未来 Web 通信的重要方向，特别是在高延迟和高丢包率的网络环境中，它能够提供更快、更稳定的传输性能。

* * *

### 1\. 基于 UDP 的 QUIC 协议

**核心概念**：

*   HTTP/3 不再依赖 TCP，而是基于 **QUIC（Quick UDP Internet Connections）** 协议。
    
*   QUIC 运行在 **UDP** 之上，结合了 **TCP 的可靠性** 和 **UDP 的灵活性**。
    

**工作原理**：

1.  **UDP 作为传输层**：
    

*   QUIC 使用 UDP 作为底层协议，避免了 TCP 的连接建立和维护开销。
    
*   UDP 是无连接的，QUIC **在应用层实现了可靠性、拥塞控制和流量控制**。
    

3.  **多路复用和独立流**：
    

*   QUIC 将**数据分为多个独立的流**（Stream），每个流都有自己的**序列号和流量控制**。
    
*   即使某个流发生丢包，其他流的数据传输不会受到影响。
    

5.  **快速重传和恢复**：
    

*   QUIC 使用**更高效的重传机制**，通过**数据包编号（Packet Number）和确认机制（ACK）快速检测和恢复丢包**。
    

**优势**：

*   **解决 TCP 队头阻塞问题**：独立的流控制确保某个**流的丢包不会影响其他流**。
    
*   **更低的延迟**：UDP 的**无连接特性**减少了协议开销。
    
*   **更好的拥塞控制**：QUIC 实现了更灵活的拥塞控制算法。
    

**示例**：

*   在 HTTP/2 中，TCP 层的丢包会导致整个连接阻塞。
    
*   在 HTTP/3 中，只有发生丢包的流会受到影响，其他流不受影响。
    

* * *

### 2\. 内置 TLS 1.3

**核心概念**：

*   QUIC 集成了 **TLS 1.3**，**强制使用`加密通信`**。
    
*   TLS 1.3 是**当前`最安全`的加密协议**，提供了**更强的安全性**和**更快的握手**速度。
    

**工作原理**：

1.  **TLS 1.3 握手**：
    

*   QUIC 将 TLS 1.3 握手与连接建立合并，减少了额外的握手延迟。
    
*   TLS 1.3 支持 1-RTT 和 0-RTT 握手。
    

3.  **加密与解密**：
    

*   QUIC 使用 TLS 1.3 **加密所有通信数据**，防止中间人攻击和数据篡改。
    
*   加密密钥在握手过程中动态生成。
    

5.  **会话恢复**：
    

*   通过**会话票据**（Session Ticket）实现**快速会话恢复**，支持 0-RTT 数据传输。
    

**优势**：

*   **安全性提升**：强制加密防止了中间人攻击和数据篡改。
    
*   **减少延迟**：TLS 1.3 的握手过程更高效。
    

**示例**：

*   在 HTTP/2 中，TLS 握手和 TCP 握手是分开的，增加了延迟。
    
*   在 HTTP/3 中，TLS 1.3 直接集成到 QUIC 协议中，握手更快。
    

* * *

### 3\. 0-RTT 握手

**核心概念**：

*   QUIC 支持 **0-RTT（零往返时间）** 连接建立。
    
*   **客户端可以在首次请求时直接发送数据**，无需等待握手完成。
    

**工作原理**：

1.  **首次连接（1-RTT）**：
    

*   客户端和服务器需要完成一次完整的 TLS 1.3 握手。
    
*   服务器会生成一个会话票据（Session Ticket），客户端可以缓存该票据。
    

3.  **后续连接（0-RTT）**：
    

*   客户端使用缓存的会话票据，直接发送数据。
    
*   服务器验证票据后，立即开始处理请求。
    

5.  **安全性**：
    

*   0-RTT 数据可能会受到重放攻击，因此 QUIC 限制了 0-RTT 数据的使用范围（如仅用于幂等请求）。
    

**优势**：

*   **减少延迟**：0-RTT 显著减少了首次请求的延迟。
    
*   **提升用户体验**：页面加载速度更快。
    

**示例**：

*   用户首次访问网站时，需要 1-RTT 完成握手。
    
*   用户再次访问时，可以直接发送数据，无需等待握手。
    

* * *

### 4\. 改进的流控制

**核心概念**：

*   QUIC 中的**流是独立的**，**每个流都有自己的流量控制窗口**。
    
*   某个流的丢包**不会影响其他流**的数据传输。
    

**工作原理**：

1.  **独立的流控制**：
    

*   **每个流都有自己的流量控制窗口**，客户端和服务器可以动态调整窗口大小。
    
*   即使某个流发生丢包，其他流仍可以继续传输。
    

3.  **多路复用**：
    

*   QUIC 支持在同一个连接上并行传输多个流。
    
*   每个流的数据包可以乱序到达，接收方根据流 ID 重新组装。
    

5.  **快速重传**：
    

*   QUIC 使用数据包编号（Packet Number）和确认机制（ACK）快速检测和恢复丢包。
    

**优势**：

*   **更高的并发性能**：多个流可以并行传输，互不干扰。
    
*   **更灵活的流量控制**：动态调整窗口大小，适应不同的网络环境。
    

**示例**：

*   在 HTTP/2 中，TCP 层的丢包会导致整个连接阻塞。
    
*   在 HTTP/3 中，只有发生丢包的流会受到影响，其他流不受影响。
    

* * *

### 5\. 连接迁移

**核心概念**：

*   QUIC 支持 **连接迁移**，即使设备的 IP 地址发生变化，连接仍可以保持不中断。
    
*   这是通过**使用连接 ID（Connection ID）** 而不是 IP 地址**来标识连接**实现的。
    

**工作原理**：

1.  **连接 ID**：
    

*   QUIC 使用连接 ID 来标识连接，而不是依赖 IP 地址和端口。
    
*   即使设备的 **IP 地址发生变化，连接 ID 保持不变**。
    

3.  **无缝迁移**：
    

*   当**设备切换网络**（如从 WiFi 切换到 4G）时，QUIC 可以**无缝迁移连接**。
    
*   客户端和服务器通过连接 ID 重新建立通信。
    

5.  **安全性**：
    

*   连接**迁移过程中，TLS 1.3 加密密钥保持不变**，确保通信安全。
    

**优势**：

*   **无缝切换网络**：提升移动端用户体验。
    
*   **提升可靠性**：在网络不稳定的环境中，连接不会中断。
    

**示例**：

*   用户正在观看视频，从 WiFi 切换到移动数据网络。
    
*   在 TCP 中，连接会中断，视频需要重新加载。
    
*   在 QUIC 中，连接可以无缝迁移，视频继续播放。
    

  

  

  

完整版HTTP知识

目前《**计算机网络Cookbook**》已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZ0qadWkMmy4ZfZDkQF1TtVmLqnaJ261iblulm1urVt4qGFC8HQ9USxLQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&randomid=fypcxciy&tp=webp)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3972105647054798849&subscene=0&scenenote=https%3A%2F%2Fmp.weixin.qq.com%2Fs%3F__biz%3DMzA4Mzc2ODc2Ng%3D%3D%26mid%3D2247485421%26idx%3D1%26sn%3D267c15faff0411888333239cd291bdf7%26chksm%3D9ee0f862243f8e9eedbacfc5eb579c2a6e395ba5d12718333edfcd6d715274662f43964a2511%26scene%3D0%26xtrack%3D1%26key%3Ddaf9bdc5abc4e8d031669e4b31ad03bd0a7f85f6d20be04bf15348ab596d84fbdbb706c98a946ad38ff311172496c5ae0d0531a127036b1a8f512e4810b3098bc64e63dda6dd815bc64b90ee3a0833576126ce9daed7338358e30de14e7969144807abc03f0e99d6ee0954e2c3ad502bab1c97d39fcdbd1ad1df7980f44bd44c%26ascene%3D15%26uin%3DMTI3Nzg3ODg3MQ%253D%253D%26devicetype%3DiMac%2BMac14%252C9%2BOSX%2BOSX%2B13.2.1%2Bbuild\(22D68\)%26version%3D13080215%26nettype%3DWIFI%26lang%3Dzh_CN%26session_us%3Dgh_c0ff303a35ed%26countrycode%3DBS%26fontScale%3D100%26exportkey%3Dn_ChQIAhIQt1dM2ihFkEuCCMQ%252FjktHxhKQAgIE97dBBAEAAAAAAHIWMWwxOt8AAAAOpnltbLcz9gKNyK89dVj0dRkMjH9qU6WPPx%252Bb4DJK5it%252FUJHUyCfrLVw%252Bns6nxwkXSMrAK%252FhSRI5sePAkn%252FGPf%252Bf9KQvdqCH3tdI2jEGojvCG9M02%252Bk2XkA8DQAYI%252B2aXTBegDXEU1SBJSZohAQ4JZUjGhV3bv2harb09%252BUc4RRvgmX4agT7VU76p2UExOgzE2ffbxrnZX9wzzypczcgt48sGlXt83jwbP8SXkR3nGzU3rZwDIVxmYs1M9FUD7Un8Ivb898JEEuxvqClmwGpjLFjmy4s3Dt22wVY8r2MTDXCiWwc80oOmQuSsABMIAEN%252BXVu8UiC6XW6s%26acctmode%3D0%26pass_ticket%3DSMWcH0UcP3qj3%252BPtVz3tmk4JrwibxgZW6QJtllCatjtgDzt2erRTWK1vVRlY1Q2F%26wx_header%3D0%26fasttmpl_type%3D0%26fasttmpl_fullversion%3D7724756-zh_CN-zip%26fasttmpl_flag%3D1&nolastread=1&scene=21#wechat_redirect)

  

交流群

![图片](https://mmbiz.qpic.cn/mmbiz_jpg/BcFGiaibWRapmIk66ZibJ183Tp919Q46R8oTTz5Eticibs8nDAlH76tWFCmpibPmYUL0pG4ibpAw3Ea0nicS04hY7K5iciag/640?wx_fmt=other&from=appmsg&watermark=1&wxfrom=5&wx_lazy=1&randomid=yi9sdxnv&tp=webp)

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言