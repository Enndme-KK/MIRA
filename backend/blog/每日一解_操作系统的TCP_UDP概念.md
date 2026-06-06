     每日一解｜操作系统的TCP/UDP概念 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

每日一解｜操作系统的TCP/UDP概念
===================

原创 李歘歘 编程Cookbook 2025-08-04 10:00 安徽

> 原文地址: [https://mp.weixin.qq.com/s/2FYA4wEsb9MqP2WRy86qeA](https://mp.weixin.qq.com/s/2FYA4wEsb9MqP2WRy86qeA)

> 大家好，这里是编程Cookbook。本文详细介绍计算机网络中的TCP/UDP协议的基础概念。

* * *

> **目录**
> 
> *   什么是 TCP 连接？
>     
> *   什么是 UDP 连接？
>     
> *   TCP 和 UDP 对比
>     
> *   TCP 是用来解决什么问题的？
>     
> *   UDP 是用来解决什么问题的？
>     
> *   TCP 和 UDP 分别对应的常见应用层协议有哪些？
>     
> *   为什么要 TCP，IP 层实现控制不行吗？
>     
> 
>   

* * *

TCP/UDP 基础概念
============

### 什么是 TCP 连接？

TCP（Transmission Control Protocol，传输控制协议）是**面向连接的、可靠的、基于流的传输层协议**。TCP 报文段如下所示：

![TCP 报文段](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplW08Liatiaurqol6V19z64tydQbq0Mmnvt0nics91YicEjxc090nQ4jaicp8ZAHBORSTXib1pcNFe4hhpA/640?wx_fmt=png&from=appmsg)TCP 报文段的首部通常为 **20 字节（无选项时）**，最大可扩展至 **60 字节**。具体结构如下：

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

UDP 数据报由 **8字节首部 + 数据部分** 组成，具体结构如下：![UDP数据报格式](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplW08Liatiaurqol6V19z64tyS0iaesuPKqbf5IqVGQZtTtukKMfVFQZOqsEia3aZCxAcg9TnA7qD7SqQ/640?wx_fmt=png&from=appmsg)**伪首部** 仅用于 **校验和计算**，**不会真正传输**。它的作用是确保数据报被正确路由到目标 IP 和端口，防止 IP 欺骗或错误转发：

![UDP 数据报的首部和伪首部](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplW08Liatiaurqol6V19z64tyfrbyzgsBC8ia6jnCaNiawN3FsoVX0BeLlmA5tM5BdyQ0vCS3nHIvDHxA/640?wx_fmt=png&from=appmsg)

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

完整版Cookbook

目前《**计算机网络Cookbook**》已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZ0qadWkMmy4ZfZDkQF1TtVmLqnaJ261iblulm1urVt4qGFC8HQ9USxLQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&randomid=fypcxciy&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3972105647054798849&subscene=0&scenenote=https%3A%2F%2Fmp.weixin.qq.com%2Fs%3F__biz%3DMzA4Mzc2ODc2Ng%3D%3D%26mid%3D2247485421%26idx%3D1%26sn%3D267c15faff0411888333239cd291bdf7%26chksm%3D9ee0f862243f8e9eedbacfc5eb579c2a6e395ba5d12718333edfcd6d715274662f43964a2511%26scene%3D0%26xtrack%3D1%26key%3Ddaf9bdc5abc4e8d031669e4b31ad03bd0a7f85f6d20be04bf15348ab596d84fbdbb706c98a946ad38ff311172496c5ae0d0531a127036b1a8f512e4810b3098bc64e63dda6dd815bc64b90ee3a0833576126ce9daed7338358e30de14e7969144807abc03f0e99d6ee0954e2c3ad502bab1c97d39fcdbd1ad1df7980f44bd44c%26ascene%3D15%26uin%3DMTI3Nzg3ODg3MQ%253D%253D%26devicetype%3DiMac%2BMac14%252C9%2BOSX%2BOSX%2B13.2.1%2Bbuild\(22D68\)%26version%3D13080215%26nettype%3DWIFI%26lang%3Dzh_CN%26session_us%3Dgh_c0ff303a35ed%26countrycode%3DBS%26fontScale%3D100%26exportkey%3Dn_ChQIAhIQt1dM2ihFkEuCCMQ%252FjktHxhKQAgIE97dBBAEAAAAAAHIWMWwxOt8AAAAOpnltbLcz9gKNyK89dVj0dRkMjH9qU6WPPx%252Bb4DJK5it%252FUJHUyCfrLVw%252Bns6nxwkXSMrAK%252FhSRI5sePAkn%252FGPf%252Bf9KQvdqCH3tdI2jEGojvCG9M02%252Bk2XkA8DQAYI%252B2aXTBegDXEU1SBJSZohAQ4JZUjGhV3bv2harb09%252BUc4RRvgmX4agT7VU76p2UExOgzE2ffbxrnZX9wzzypczcgt48sGlXt83jwbP8SXkR3nGzU3rZwDIVxmYs1M9FUD7Un8Ivb898JEEuxvqClmwGpjLFjmy4s3Dt22wVY8r2MTDXCiWwc80oOmQuSsABMIAEN%252BXVu8UiC6XW6s%26acctmode%3D0%26pass_ticket%3DSMWcH0UcP3qj3%252BPtVz3tmk4JrwibxgZW6QJtllCatjtgDzt2erRTWK1vVRlY1Q2F%26wx_header%3D0%26fasttmpl_type%3D0%26fasttmpl_fullversion%3D7724756-zh_CN-zip%26fasttmpl_flag%3D1&nolastread=1&scene=21#wechat_redirect)

交流群

![图片](https://mmbiz.qpic.cn/mmbiz_jpg/BcFGiaibWRapmBZYibjKKR1Uooc9eBAQSFhUauHCbNOZthFBoXS8q404n3zh4PGSiardl3n9gC1dxqtVjZ4Fhe58xQ/640?wx_fmt=other&from=appmsg&watermark=1&wxfrom=5&wx_lazy=1&randomid=yi9sdxnv&tp=wxpic)

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言