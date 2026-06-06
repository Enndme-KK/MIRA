     MySQL数据库——主从复制 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

MySQL数据库——主从复制
==============

原创 李歘歘 编程Cookbook 2025-03-09 09:42 山西

> 原文地址: [https://mp.weixin.qq.com/s/TDfWm4lJZGw3ouWtjiK51g](https://mp.weixin.qq.com/s/TDfWm4lJZGw3ouWtjiK51g)

> 大家好，这里是**编程Cookbook**，关注公众号「编程Cookbook」，获取更多面试资料。本文详细介绍 MySQL 的主从复制，从原理到配置再到同步过程。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQl7ZWgibZwFCfq5LKkol8llurApiaUUCyvGicwp2W9Ue2YrqUFlqqvVrLjqb59fuveIDr8CrlosybQ/640?wx_fmt=png&from=appmsg)

* * *

**目录**

*   简介
    
*   核心组件
    
*   主从复制的原理
    
*   作用
    

*   主从复制的线程模型
    

*   主从复制的模式
    
*   形式
    

*   一主一从
    
*   一主多从
    
*   多主一从
    
*   双主复制
    
*   级联复制
    

*   复制的方式
    

*   基于语句的逻辑复制（Statement-Based Replication, SBR）
    
*   基于行的物理复制（Row-Based Replication, RBR）
    
*   混合复制（Mixed Replication, MIXED）
    

*   设计复制机制
    

*   主从复制执行流程
    
*   其他
    

*   主从复制的配置步骤
    
*   优化和改进
    
*   总结
    

* * *

简介
--

MySQL 主从复制（Replication）是一种**数据分布和同步的技术**，通过将主库（Master）的数据和操作复制到一个或多个从库（Slave），实现数据的同步和备份。它常用于**读写分离、数据容灾、数据分布**等场景。

核心组件
----

1.  **主库（Master）**：
    

*   负责记录所有数据变更操作到 Binary Log 中。
    
*   通过网络将 Binary Log 提供给从库。
    

3.  **从库（Slave）**：
    

*   负责从主库获取 Binary Log，并通过中继日志（Relay Log）将其重放在本地，最终实现与主库的数据同步。
    

5.  **二进制日志（Binary Log）**：
    

*   主库**记录所有数据变更的日志文件**。
    
*   包含数据变更的具体操作（语句或行数据）。
    

7.  **中继日志（Relay Log）**：
    

*   从库**将主库发送的 Binary Log 存储为中继日志**。
    
*   从库 SQL 线程根据中继日志执行对应的操作。
    

* * *

主从复制的原理
-------

1.  **基于二进制日志（Binary Log）**：
    

*   MySQL 主从复制依赖主库的二进制日志（Binary Log）。主库将所有数据变更操作（如 `INSERT`、`UPDATE`、`DELETE`）记录到 Binary Log 中。
    

3.  **复制过程**：
    

*   **日志同步**：从库向主库请求二进制日志，从主库读取日志文件中最近的更新操作。
    
*   **日志重放**：从库接收到二进制日志后，存储到自己的中继日志（Relay Log），并重放这些操作以保持与主库数据一致。
    

5.  **主从独立运行**：
    

*   主库和从库的操作相互独立，从库的备份操作不会干扰主库，主库可以继续处理写操作。
    

* * *

作用
--

1.  **数据冗余，宕机保护**：
    

*   数据冗余：在从库上保存主库的数据副本，防止数据丢失。
    
*   宕机保护：主库宕机时，可以快速启用从库，保障业务连续性。
    

3.  **读写分离，性能提升**：
    

*   支持读写分离：主库处理写操作，从库处理读操作。
    
*   流量分担：多台从库分担主库的查询压力，提升系统性能。
    

5.  **扩展性**：
    

*   易于扩展：通过增加从库节点应对流量增长。
    
*   平滑升级：可以优先升级从库，验证新版本的稳定性后再升级主库。
    

7.  **负载均衡**：
    

*   多从库分担读流量，实现负载均衡，提升并发能力。
    

* * *

### 主从复制的线程模型

主从复制主要涉及以下线程：

1.  **主库线程**：
    

*   **Binlog Dump 线程**：**主库**为每个从库分配一个 Binlog Dump 线程，**将 Binary Log 发送到从库**。
    

3.  **从库线程**：
    

*   **I/O 线程**：从库从主库拉取 Binary Log 并保存为 Relay Log。
    
*   **SQL 线程**：从库读取 Relay Log，并将日志中的操作在从库中重放。
    

* * *

主从复制的模式
-------

1.  **异步复制（Asynchronous Replication）**：
    

*   主库提交事务后立即返回客户端，从库异步同步数据。延迟低，但存在数据丢失风险。
    
*   默认复制模式。
    
*   主库不等待从库的确认即完成事务提交。
    
*   延迟低，但如果主库崩溃，可能会导致从库数据不一致。
    

3.  **半同步复制（Semi-Synchronous Replication）**：
    

*   提高数据安全性。
    
*   延迟较低，但仍比异步复制稍高。
    
*   从 MySQL 5.5 开始支持（需要插件）。
    

*   主库在事务提交后会等待至少一个从库确认接收 Binary Log。，才返回客户端。
    
*   特点：
    

6.  **全同步复制（Synchronous Replication）**：
    

*   主库必须等待从库同步完成后，才向客户端返回写入成功。延迟较高，但数据一致性强。
    
*   所有从库都确认接收到 Binary Log 后，主库才提交事务。
    
*   数据一致性最高，但性能损耗较大。
    

* * *

形式
--

### 一主一从

*   简单高效的主从架构，适用于小型系统或简单业务场景。
    
*   **特点**：
    

*   支持基本的高可用性。
    
*   从库可用于查询、备份等，主库专注写操作。
    

### 一主多从

*   主库将数据同步到多个从库，适合读多写少的场景。
    
*   **特点**：
    

*   提升并发能力，实现负载均衡。
    
*   每个从库可以分配特定任务，如查询或备份。
    

### 多主一从

*   多个主库的数据同步到一台从库。
    
*   **特点**：
    

*   用于整合不同业务线的数据到一个中心数据库。
    
*   对从库的存储性能要求较高。
    
*   **补充**：由于主库间没有自动同步，需确保主库之间的写操作不会冲突。
    

### 双主复制

*   两台服务器互为主从，支持双机热备。
    
*   **特点**：
    

*   任一主库宕机后，另一主库可继续提供服务。
    
*   双向同步，数据一致性需谨慎处理，防止循环复制或冲突。
    
*   **适用场景**：高可用场景，如业务不允许服务中断。
    

### 级联复制

*   一些从库直接从主库同步数据，其他从库通过这些从库同步。
    
*   **特点**：
    

*   缓解主库压力。
    
*   降低主库对网络带宽的依赖。
    
*   **适用场景**：大规模分布式系统。
    

一主一从和一主多从是我们现在见的最多的主从架构，使用起来简单有效，不仅可以实现高可用，而且还能读写分离，进而提升集群的并发能力。

* * *

复制的方式
-----

### 基于语句的逻辑复制（Statement-Based Replication, SBR）

*   **特点**：
    

*   二进制日志**记录 SQL 语句，操作逻辑在从库重放**。
    
*   日志体积小，传输效率高。
    

*   **缺点**：
    

*   语句重放依赖于上下文环境，可能导致主从数据不一致（如 `NOW()` 或 `UUID()` 生成的值不同）。基于语句更新依赖于其它因素，比如插入数据时利用了时间戳。因此在开发当中，我们应该尽量将业务逻辑逻辑放在代码层（创建时间，不应该是mysql的创建时间），而不应该放在 MySQL 中，不易拓展。
    
*   多表操作或复杂查询时，性能可能不理想。
    

*   **适用场景**：
    

*   操作简单且可预测的业务场景。
    
*   设表里有一百万条数据，一条sql更新了所有表，基于语句的复制仅需要发送一条sql，而基于行的复制需要发送一百万条更新记录
    

### 基于行的物理复制（Row-Based Replication, RBR）

*   **特点**：
    

*   二进制日志**记录每一行的数据变更，直接同步数据**。
    
*   精确可靠，不受上下文影响。
    

*   **缺点**：
    

*   日志体积大，占用更多存储和带宽。
    

*   **适用场景**：
    

*   数据更新频繁，且对数据一致性要求较高的场景。
    
*   例如一条更新用户总积分的语句，需要统计用户的所有积分再写入用户表。如果是基于语句复制的话，从库需要再一次统计用户的积分，而基于行复制就直接更新记录，无需再统计用户积分。
    

### 混合复制（Mixed Replication, MIXED）

*   **特点**：
    

*   **默认使用语句复制**，当遇到复杂场景（如函数、触发器）时切换为行复制。
    
*   动态选择复制方式，兼具两种方式的优点。
    

*   **缺点**：
    

*   复杂度较高，需要额外的资源判断何时切换。
    

*   **适用场景**：
    

*   通用场景，特别是既有简单语句，又有复杂操作的业务。
    

* * *

设计复制机制
------

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2j4tic3ANbibodPjiaCCOiaI2a0iaQLZPicOxwFjZOkgYPS0BN3LIUnmAs2MA/640?wx_fmt=png&from=appmsg)

### 主从复制执行流程

以下是主从复制的详细执行流程：

1.  **主库写入 Binary Log**：
    

*   任何修改数据的操作（如 `INSERT`、`UPDATE`、`DELETE`）都会记录到主库的 Binary Log。
    

3.  **从库 I/O 线程拉取 Binary Log**：
    

*   从库的 I/O 线程向主库请求 Binary Log。
    
*   主库会生成一个 log dump 线程，将 Binary Log 发送给从库。
    

5.  **从库存储中继日志**：
    

*   从库将主库的 Binary Log 存储为中继日志（Relay Log）。
    

7.  **从库 SQL 线程执行 Relay Log**：
    

*   从库的 SQL 线程读取 Relay Log，将日志中的操作在从库重放，完成数据同步。
    

9.  **后续新数据到达主库**：
    

*   主库执行写操作后，事务提交时会将修改记录写入 Binary Log。主库的 Log Dump 线程实时检测 Binary Log 更新，并通过长连接主动推送到从库。
    

### 其他

**注意：**

*   **同步过程是实时推送日志**。
    
*   **第一次连接**：**从库**的 I/O 线程**主动**向主库发起请求，**同步历史数据**。
    
*   **后续新数据到达主库**：**主库主动**推送**新数据**实时同步到从库。
    
*   **长连接保持**：从库的 **I/O 线程与主库的 Log Dump 线程**建立**长连接**。从库无需反复发起请求去检查主库是否有新数据，而是等待主库通过长连接推送新的日志。
    

**长连接保持的关键**在于：

1.  **TCP 持久连接**：从库的 I/O 线程与主库的 Log Dump 线程通过 TCP 连接持续通信。
    
2.  **复制心跳机制**：即使**主库**没有新数据生成，也会**定期发送心跳包**，保持连接活动。
    
3.  **自动重连机制**：当连接意外中断时，从库的 I/O 线程会自动尝试重新连接主库。
    

MySQL 设计了完整的断点续传和自动重连机制，确保长连接断开后可以尽快恢复。

*   从库记录了上次成功同步的日志位置（`MASTER_LOG_FILE` 和 `MASTER_LOG_POS`）。
    
*   重新连接后，从库会从上次中断的位置继续同步，避免重复同步或数据丢失。
    

* * *

主从复制的配置步骤
---------

1.  **配置主库（Master）**：
    

*   启用 Binary Log：
    
        [mysqld]log-bin=mysql-binserver-id=1
    
*   重启 MySQL 服务。
    

3.  **配置从库（Slave）**：
    

*   设置从库的 `server-id`：
    
        [mysqld]server-id=2
    
*   连接主库：
    
        CHANGE MASTER TOMASTER_HOST='主库IP',MASTER_USER='复制用户',MASTER_PASSWORD='密码',MASTER_LOG_FILE='mysql-bin.000001',MASTER_LOG_POS=120;
    
*   启动从库复制：
    
        START SLAVE;
    

5.  **验证主从复制状态**：
    

*   在从库执行：
    
        SHOW SLAVE STATUS\G;
    

* * *

优化和改进
-----

1.  **使用半同步复制**：
    

*   提高数据一致性，降低数据丢失风险。
    

3.  **多线程复制**：
    

*   MySQL 5.6 开始支持多线程复制（**Parallel Replication**），从库的 SQL 线程可以并行处理不同表的数据，提升同步效率。
    

5.  **监控和告警**：
    

*   定期检查主从同步状态（`SHOW SLAVE STATUS`）。
    
*   设置告警系统监控复制延迟、复制状态。
    

7.  **主从自动切换**：
    

*   使用高可用工具（如 MHA、Keepalived、Orchestrator）实现主从自动切换，避免主库故障时人工干预。
    

* * *

总结
--

MySQL 主从复制是实现高可用性和负载均衡的重要机制。通过合理的复制模式配置（如半同步、并行复制）以及结合监控和自动化工具，可以显著提高数据库系统的性能和可靠性。同时，了解主从复制的缺点（如数据延迟和单点故障）并采取适当的优化措施，可以进一步提升系统的稳定性。

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言