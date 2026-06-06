# Redis 专项训练 40 道单选题（含答案+解析）
## 第 1 题
Redis 属于哪种类型的数据库（）
A. 关系型数据库
B. 文档型数据库
C. 内存型非关系型数据库
D. 列存储数据库

**答案：C**
**解析**：Redis 是基于内存的 key-value 型非关系数据库，读写性能极高。

---

## 第 2 题
Redis 默认端口号是（）
A. 3306
B. 6379
C. 8080
D. 27017

**答案：B**
**解析**：Redis 默认端口 **6379**；3306是MySQL，27017是MongoDB。

---

## 第 3 题
下列不属于 Redis 基本数据类型的是（）
A. String
B. List
C. Set
D. Tree

**答案：D**
**解析**：Redis 5种基础类型：String、List、Set、Hash、ZSet。

---

## 第 4 题
Redis 字符串（String）最大能存储大小是（）
A. 1GB
B. 512MB
C. 256MB
D. 100MB

**答案：B**
**解析**：String 类型最大存储 **512MB** 数据。

---

## 第 5 题
Redis 持久化机制 RDB 的含义是（）
A. 日志追加
B. 快照存储
C. 实时备份
D. 主从同步

**答案：B**
**解析**：RDB 是定时内存数据**快照**，文件小、恢复快。

---

## 第 6 题
Redis AOF 持久化机制的特点是（）
A. 记录执行命令
B. 全量数据快照
C. 占用空间小
D. 恢复速度快

**答案：A**
**解析**：AOF 记录所有写命令，实时性高、数据更安全。

---

## 第 7 题
设置 key 过期时间的命令是（）
A. EXPIRE
B. SETEX
C. TTL
D. DEL

**答案：A**
**解析**：`EXPIRE key seconds` 设置 key 过期时间（秒）。

---

## 第 8 题
查看 key 剩余过期时间的命令是（）
A. TTL
B. EXPIRE
C. PERSIST
D. TYPE

**答案：A**
**解析**：`TTL key` 返回剩余时间，-1=永不过期，-2=不存在。

---

## 第 9 题
Redis List 底层数据结构是（）
A. 数组
B. 双向链表
C. 哈希表
D. 跳表

**答案：B**
**解析**：List 是**双向链表**，支持头尾快速插入删除。

---

## 第 10 题
Redis 实现分布式锁，常用命令是（）
A. SETNX
B. SETEX
C. GET
D. HSET

**答案：A**
**解析**：`SETNX`（不存在则设置）是分布式锁核心命令。

---

## 第 11 题
Redis Hash 类型适合存储（）
A. 单个字符串
B. 对象/键值对
C. 有序列表
D. 唯一集合

**答案：B**
**解析**：Hash 适合存储**对象**（如用户信息），字段可单独修改。

---

## 第 12 题
Redis Set 集合的特点是（）
A. 有序可重复
B. 无序不可重复
C. 有序不可重复
D. 无序可重复

**答案：B**
**解析**：Set 无序、元素**不可重复**，支持交并差集。

---

## 第 13 题
Redis ZSet（有序集合）实现排序依靠（）
A. value
B. score
C. key
D. hash

**答案：B**
**解析**：ZSet 每个元素带 **score** 分值，按分值自动排序。

---

## 第 14 题
删除指定 key 的命令是（）
A. DEL
B. DROP
C. REMOVE
D. CLEAR

**答案：A**
**解析**：`DEL key` 删除指定键值数据。

---

## 第 15 题
Redis 单线程模型的优势是（）
A. 无需加锁、效率高
B. 支持多核并行
C. 高并发写入更快
D. 持久化更稳定

**答案：A**
**解析**：单线程无竞争、无锁开销，内存操作效率极高。

---

## 第 16 题
解决 Redis 缓存穿透方案不包括（）
A. 缓存空值
B. 布隆过滤器
C. 过期时间
D. 接口限流

**答案：C**
**解析**：缓存穿透是查不存在的数据，过期时间无法解决。

---

## 第 17 题
Redis 缓存雪崩指的是（）
A. 大量 key 同时过期
B. 缓存查不到
C. 缓存与DB不一致
D. 内存满了

**答案：A**
**解析**：大量 key **同一时间过期**，请求全部打到数据库导致崩溃。

---

## 第 18 题
Redis 主从复制的作用是（）
A. 读写分离
B. 分布式锁
C. 数据分片
D. 流量控制

**答案：A**
**解析**：主写从读，实现**读写分离**与数据备份。

---

## 第 19 题
Redis 哨兵（Sentinel）的核心作用是（）
A. 自动故障转移
B. 数据分片
C. 持久化
D. 流量清洗

**答案：A**
**解析**：哨兵监控主节点，宕机自动选举新主节点**故障转移**。

---

## 第 20 题
Redis Cluster 集群的作用是（）
A. 数据分片存储
B. 单纯备份
C. 提升单key性能
D. 简化命令

**答案：A**
**解析**：集群采用**哈希槽分片**，将数据分散存储多节点。

---

## 第 21 题
Redis 中清空所有数据库的命令是（）
A. FLUSHALL
B. FLUSHDB
C. DROPALL
D. CLEARDB

**答案：A**
**解析**：`FLUSHALL` 清空所有库；`FLUSHDB` 清空当前库。

---

## 第 22 题
判断 key 是否存在的命令是（）
A. EXISTS
B. EXISTSKEY
C. KEYEXIST
D. HASKEY

**答案：A**
**解析**：`EXISTS key` 存在返回1，不存在返回0。

---

## 第 23 题
Redis 事务开启命令是（）
A. MULTI
B. EXEC
C. DISCARD
D. WATCH

**答案：A**
**解析**：`MULTI` 开启事务，命令入队列，`EXEC` 执行。

---

## 第 24 题
Redis 事务执行命令是（）
A. EXEC
B. MULTI
C. COMMIT
D. ROLLBACK

**答案：A**
**解析**：`EXEC` 执行队列中所有事务命令。

---

## 第 25 题
Redis 取消事务命令是（）
A. DISCARD
B. ROLLBACK
C. CANCEL
D. STOP

**答案：A**
**解析**：`DISCARD` 取消事务，清空命令队列。

---

## 第 26 题
Redis 发布订阅模型中，发布消息命令是（）
A. PUBLISH
B. SUBSCRIBE
C. PUSH
D. SEND

**答案：A**
**解析**：`PUBLISH 频道 消息` 发布消息。

---

## 第 27 题
Redis 内存淘汰策略 LRU 含义是（）
A. 最近最少使用
B. 最不经常使用
C. 随机删除
D. 过期删除

**答案：A**
**解析**：LRU：**Least Recently Used**，删除最近最少使用的key。

---

## 第 28 题
下列不属于 Redis 内存淘汰策略的是（）
A. volatile-lru
B. allkeys-lru
C. random-delete
D. noeviction

**答案：C**
**解析**：Redis 无 random-delete 策略，淘汰策略均内置定义。

---

## 第 29 题
Redis 与 MySQL 数据一致性最优方案是（）
A. 先更新DB，再删除缓存
B. 先更新缓存，再更新DB
C. 只更新缓存
D. 只更新DB

**答案：A**
**解析**：最优方案：**更新数据库 + 删除缓存**，避免脏数据。

---

## 第 30 题
Redis 实现限流常用数据类型是（）
A. String
B. List
C. Hash
D. ZSet

**答案：A**
**解析**：String + INCR 可快速实现计数器限流。

---

## 第 31 题
Redis 连接测试命令是（）
A. PING
B. TEST
C. CONN
D. CHECK

**答案：A**
**解析**：`PING` 正常返回 PONG，代表连接正常。

---

## 第 32 题
Redis 中自增命令是（）
A. INCR
B. DECR
C. ADD
D. PLUS

**答案：A**
**解析**：`INCR key` 原子自增1，适合生成唯一ID。

---

## 第 33 题
Redis 自减命令是（）
A. DECR
B. INCR
C. SUB
D. REDUCE

**答案：A**
**解析**：`DECR key` 原子自减1。

---

## 第 34 题
Redis 阻塞队列基于哪种类型实现（）
A. List
B. Set
C. ZSet
D. Hash

**答案：A**
**解析**：List 支持 `BLPOP` 阻塞弹出，实现轻量消息队列。

---

## 第 35 题
Redis 为什么比 MySQL 快（）
A. 基于内存+单线程无锁+IO多路复用
B. 多线程并行
C. 磁盘高速读写
D. 数据结构简单

**答案：A**
**解析**：内存操作+单线程无竞争+IO多路复用，决定高性能。

---

## 第 36 题
WATCH 命令在 Redis 中的作用是（）
A. 监控key，事务执行前被修改则放弃执行
B. 实时监听key变化
C. 锁定key禁止修改
D. 记录key日志

**答案：A**
**解析**：WATCH 实现**乐观锁**，监控key保证事务原子性。

---

## 第 37 题
下列哪种场景不适合用 Redis（）
A. 海量数据永久存储
B. 缓存
C. 分布式锁
D. 计数器

**答案：A**
**解析**：Redis 不适合海量**永久落地存储**，适合热数据/缓存。

---

## 第 38 题
Redis Hash 获取指定字段值命令是（）
A. HGET
B. HSET
C. HMGET
D. HDEL

**答案：A**
**解析**：`HGET hashkey field` 获取单个字段值。

---

## 第 39 题
Redis ZSet 实现底层数据结构是（）
A. 跳表（SkipList）
B. 二叉树
C. 链表
D. 数组

**答案：A**
**解析**：ZSet 底层由**哈希表+跳表**实现，查询效率极高。

---

## 第 40 题
Redis 默认支持的数据库数量是（）
A. 16
B. 10
C. 8
D. 32

**答案：A**
**解析**：Redis 默认分 **16个库**（0-15），可通过配置修改。

---

