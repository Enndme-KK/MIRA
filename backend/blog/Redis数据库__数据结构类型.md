     Redis数据库——数据结构类型 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

Redis数据库——数据结构类型
================

原创 李歘歘 编程Cookbook 2025-02-25 09:04 山西

> 原文地址: [https://mp.weixin.qq.com/s/6mqA507I3PBXCpovopuOcA](https://mp.weixin.qq.com/s/6mqA507I3PBXCpovopuOcA)

> 大家好，这里是**编程Cookbook**。本文详细介绍Redis 提供的5种基本数据结构类型和4种特殊类型，除此之外，还有8种底层数据结构，每种结构类型有其特点和适用场景。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2skmQdp6qy3exicJW1SIthpGQCotGkThWeIS2w7gMhpbbKUfEem7hnbQ/640?wx_fmt=png&from=appmsg)

* * *

**目录**

*   基本数据类型
    

*   1\. String（字符串）
    
*   2\. Hash（哈希）
    
*   3\. List（链表/列表）
    
*   4\. Set（集合）
    
*   5\. Sorted Set（有序集合）
    

*   特殊数据类型
    

*   6\. Bitmaps（位图）
    
*   7\. HyperLogLog
    
*   8\. Geo（地理位置）
    
*   9\. Streams（流）
    

*   底层数据类型
    

*   SDS（Simple Dynamic String）
    
*   LinkedList（链表）
    
*   HashTable
    
*   Zskiplist（跳跃表）
    
*   Intset（整数集合）
    
*   Ziplist（压缩列表）
    
*   Quicklist（快速列表）
    
*   Zipmap（压缩字典）
    

*   redisObject：衔接底层数据结构与 Value Type 的桥梁
    

*   redisObject 的结构
    
*   redisObject 的关键字段
    
*   redisObject 的作用
    

* * *

基本数据类型
------

### 1\. String（字符串）

*   **简介**：Redis **最基本的数据类型**，一个 key 对应一个 value，支持二进制安全，可存储任意数据（如图片、序列化对象）。
    
*   **特点**：
    

*   最大可存储 **512MB** 数据。
    
*   用于缓存、计数器、分布式 ID 生成等场景。
    

*   **常用命令**：
    

*   存储：`SET key value`、`MSET key value [key value ...]`
    
*   获取：`GET key`、`MGET key [key ...]`
    
*   计数器操作：`INCR key`、`DECR key`、`INCRBY key increment`
    

*   **底层实现**：
    

*   使用 **SDS（Simple Dynamic String）** 存储，支持**动态扩容**，避免频繁内存分配，**减少内存碎片**。
    

> 二进制安全的核心是：**将数据视为纯`字节流`，不做额外解释或处理**。在 Redis 和其他支持二进制安全的工具中，这种特性使得它们能够**高效存储和处理多样化的数据类型**，确保数据的完整性和兼容性。

#### 使用场景

##### 缓存

可以**缓存各种信息（字符串、图片、视频等）**，存储在 Redis 中作为缓存，减轻持久层的读写压力；或者将 session 存储在 Redis 中用于共享。

1.  **存储键值对**：
    

*   `SET key value`：存入键值对，覆盖旧值，无视类型。
    
*   `MSET key value [key value ...]`：批量存储字符串键值对。
    

3.  **获取键值对**：
    

*   `GET key`：根据键获取对应的值。
    
*   `MGET key [key ...]`：批量获取字符串键值对。
    

5.  **删除与设置过期时间**：
    

*   `DEL key`：删除对应键的键值对。
    
*   `EXPIRE key seconds`：设置指定键的有效时间。
    

##### 计数器

Redis 是**单线程模型**，命令只能逐个执行，不会出现并发问题导致计数错误。例如，可用于统计文章阅读量。

*   `INCR key`：使键对应的数字加 1。
    
*   `DECR key`：使键对应的数字减 1。
    
*   `INCRBY key increment`：使键的值加上指定增量。
    
*   `DECRBY key decrement`：使键的值减去指定增量。
    

##### ID 生成器

在分布式系统中可以保证生成的序列号唯一。

*   `INCRBY orderId increment`：将键对应的数字加上指定的增量值。
    

##### 分布式锁

方法

是否推荐

问题说明

**`SETNX` + `EXPIRE`**

不推荐

**非原子操作**

，可能导致死锁。

**`SET NX EX`**

推荐

原子操作，避免死锁，更安全可靠。

`SET NX EX` 是现代 Redis 分布式锁的推荐实现方式。

###### 1\. 使用 `SETNX` 命令 + `EXPIRE` 命令

**过程**：

1.  使用 `SETNX` 命令尝试设置锁：
    
        SETNX lock:resource "unique_value"
    
2.  如果 `SETNX` 成功，则设置锁的过期时间：
    
        EXPIRE lock:resource 10
    

**问题**：

*   **非原子操作**：
    

*   `SETNX` 和 `EXPIRE` 是两个独立的命令，执行时无法保证原子性。
    
*   如果 `SETNX` 成功后，客户端崩溃或网络异常，未能执行 `EXPIRE`，可能导致锁永远存在（死锁）。
    

**状态**：

*   由于上述缺陷，这种方式 **不推荐使用**。
    
*   已被原子性更强的 **`SET NX EX` 命令** 取代。
    

* * *

###### 2\. 使用 `SET NX EX` 命令

**过程**：

*   使用 `SET` 命令，同时指定：
    
        SET lock:resource "unique_value" NX EX 10
    

*   `NX`：仅当键不存在时设置。
    
*   `EX`：设置键的过期时间（秒）。
    

**优点**：

*   **原子操作**：
    

*   `SET NX EX` 是单个命令，保证了加锁和设置过期时间的原子性。
    

*   避免了非原子操作导致的死锁问题。
    

**状态**：

*   推荐使用，已成为 Redis 实现分布式锁的标准方式。
    

* * *

### 2\. Hash（哈希）

*   **简介**：**键值对集合**，类似于 HashMap，每个 key 是 field，value 是对应的值。
    
*   **特点**：
    

*   适合**存储对象**，如用户信息、购物车等。
    
*   **支持单个字段更新，节省空间**。
    

*   **常用命令**：
    

*   存储：`HSET key field value`、`HMSET key field value [field value ...]`
    
*   获取：`HGET key field`、`HGETALL key`
    
*   增量操作：`HINCRBY key field increment`
    

*   **底层实现**：
    

*   小数据量时使用 **ziplist（压缩列表）**，节省内存。
    
*   大数据量时使用 **hashtable（哈希表）**，支持快速的插入和查询操作。
    

#### 底层实现

1.  **ziplist（压缩列表）**：
    

*   为了节省内存开销，**小规模的 Hash 数据**使用紧凑的压缩列表存储。
    
*   优点：内存使用极少，适合字段数量少、数据简单的场景。
    
*   缺点：随着字段数量或数据大小增长，查找效率降低。
    

3.  **hashtable（哈希表）**：
    

*   当**数据量增大或字段较多时**，自动切换为哈希表实现。
    
*   优点：查找效率高，时间复杂度为 O(1)。
    
*   缺点：内存开销相对较大。
    

通过这两种实现方式，Redis 平衡了内存使用和性能，适应不同数据规模的需求。

**切换条件** Redis 在以下情况下，自动将 Hash 的底层存储从 **ziplist** 切换为 **hashtable**：

1.  **字段数量超出阈值**：
    

*   默认 `hash-max-ziplist-entries=512`，即当字段数量**超过 512** 时，切换为哈希表。
    

3.  **单个字段或值的大小超出阈值**：
    

*   默认 `hash-max-ziplist-value=64`，即当字段或值的大小**超过 64** 字节时，切换为哈希表。
    

以上两个参数可以通过 Redis 配置文件进行调整，以适应具体业务场景。

* * *

### 3\. List（链表/列表）

*   **简介**：双向链表实现的列表，支持插入、删除操作，有序，可通过下标访问。
    
*   **特点**：
    

*   支持**先进先出（FIFO）队列**、消息队列等场景。时间轴（timeline）或者消息流：例如微博的时间轴，有人发布微博，用lpush加入时间轴，展示新的列表信息。
    
*   插入和删除性能优异，API 丰富。
    

*   **常用命令**：
    

*   插入：`LPUSH key value`、`RPUSH key value`
    
*   获取：`LRANGE key start stop`
    
*   阻塞操作：`BLPOP key [key ...] timeout`、`BRPOP key [key ...] timeout`
    

*   **底层实现**：
    

*   使用 **quicklist**（以 ziplist 为节点的双链表），结合链表的灵活性和 ziplist 的内存高效。
    

#### 使用场景总结

模式

使用命令

描述

**Stack (栈)**

`LPUSH`

 

+ `LPOP`

后进先出（LIFO）。

**Queue (队列)**

`LPUSH`

 

+ `RPOP`

先进先出（FIFO）。

**Capped Collection**

`LPUSH`

 

+ `LTRIM`

保持固定长度的列表。

**Message Queue**

`LPUSH`

 

+ `BRPOP`

生产者-消费者消息队列。

**1\. LPUSH + LPOP = Stack (栈)**

*   **栈模型**：后进先出（LIFO）。
    
*   **命令解释**：
    

*   `LPUSH key value`：将值插入到列表的左侧（头部）。
    
*   `LPOP key`：从列表的左侧（头部）弹出并返回值。
    

*   **使用场景**：实现撤销功能、递归算法中的辅助栈。
    

**2\. LPUSH + RPOP = Queue（队列）**

*   **队列模型**：先进先出（FIFO）。
    
*   **命令解释**：
    

*   `LPUSH key value`：将值插入到列表的左侧（头部）。
    
*   `RPOP key`：从列表的右侧（尾部）弹出并返回值。
    

*   **使用场景**：实现任务队列或请求排队。
    

**3\. LPUSH + LTRIM = Capped Collection（有限集合）**

*   **有限集合**：限制列表的长度，仅保留最近的 N 个元素。
    
*   **命令解释**：
    

*   `LPUSH key value`：将值插入到列表的左侧（头部）。
    
*   `LTRIM key start stop`：裁剪列表，仅保留索引范围内的元素（从 `start` 到 `stop`）。
    

*   **使用场景**：实现固定长度的访问记录、日志系统等。
    

**4\. LPUSH + BRPOP = Message Queue（消息队列）**

*   **消息队列模型**：支持阻塞等待，适合生产者-消费者模式。
    
*   **命令解释**：
    

*   如果 `timeout=0`，则表示永不超时，一直阻塞直到有新消息。
    

*   `LPUSH key value`：将消息插入到队列的左侧（头部）。
    
*   `BRPOP key timeout`：从队列的右侧（尾部）弹出消息，若队列为空则阻塞直到超时。
    

*   **使用场景**：任务调度系统，消费者从队列中获取任务。
    

### 4\. Set（集合）

*   **简介**：保存多个字符串的集合，元素**唯一且无序**。
    
*   **特点**：
    

*   **支持集合运算**（交集、并集、差集）。
    
*   常用于标签系统、点赞、好友推荐等。
    

*   **常用命令**：
    

*   添加：`SADD key member`、`SUNION key [key ...]`
    
*   查询：`SMEMBERS key`、`SISMEMBER key member`
    
*   集合运算：`SINTER key [key ...]`（交集）、`SUNION key [key ...]`（并集）
    

*   **底层实现**：
    

*   使用 **hashtable** 存储，大数据量时支持高效的查找、插入和删除。
    
*   小规模集合使用 **intset** 存储（仅包含整数）。
    

> Redis 根据集合中元素的数量和类型，自动在 `intset` 和 `hashtable` 之间切换：
> 
> 1.  如果集合中的所有元素都是整数，且数量较少，则使用 `intset`。
>     
> 2.  如果集合中的元素类型不为整数，或数量超过配置的阈值（默认 512 个），则切换为 `hashtable`。
>     

* * *

### 5\. Sorted Set（有序集合）

*   **简介**：与 Set 类似，但每个元素有一个关联的**分数（score）**，按分数**排序**。
    
*   **特点**：
    

*   适用于排行榜、延迟队列等场景。
    
*   分数可以重复，但元素值必须唯一。
    

*   **常用命令**：
    

*   添加：`ZADD key score member`
    
*   获取：`ZRANGE key start stop [WITHSCORES]`（正序）、`ZREVRANGE key start stop [WITHSCORES]`（倒序）
    
*   增量操作：`ZINCRBY key increment member`
    

#### 底层实现

*   当 ZSet 较小时，Redis 使用 Ziplist 实现，节省内存。
    
*   当 ZSet 较大时，Redis 切换到使用 跳跃链表（Skiplist） 和 哈希表（Hash Table） 组合实现：
    

*   zskiplist 提供高效的范围查找和排序。
    
*   hashtable 用于快速查找元素。
    

当满足以下两个条件时，Redis 会使用 **ziplist**来实现 ZSET：

*   **元素数量小于 128**：如果集合中存储的元素较少，使用 ziplist 更加高效。它通过压缩数据来节省内存。
    
*   **每个元素的长度小于 64 字节**：如果每个元素的长度较短（例如，成员字符串很短），那么 ziplist 的压缩效率就很高。
    
*   **ziplist 的结构**：在 ziplist 中，ZSET 的成员和分数（score）是交替存储的，数据压缩非常紧凑。
    

当 ZSET 的元素数量超过一定的阈值（例如超过 128 个元素），或者单个元素的长度较长时，Redis 会自动使用 **skiplist（跳跃链表）和哈希表（Hash Table）的组合** 来实现 ZSET。这是 Redis ZSET 中的默认数据结构。

##### zskiplist（跳跃表）

*   **作用**：实现有序集合中的**元素排序和范围查找**。
    
*   **特点**：
    

*   跳跃表是一种随机化的数据结构，类似于平衡树，但实现更简单。
    
*   支持按照分数（score）排序的高效操作，如范围查询、按分数排序等。
    

*   跳跃表中每个节点包含：
    

*   成员元素（`member`）。
    
*   分数值（`score`）。
    
*   前后指针（用于维护链表关系）。
    

*   **时间复杂度**：
    

*   插入、删除、范围查找：`O(log N)`。
    

##### hashtable（哈希表）

*   **作用**：提供**成员元素到分数值的快速映射**。
    
*   **特点**：
    

*   哈希表存储了每个成员元素和对应的分数（`member -> score`）。
    
*   用于快速查找某个成员是否存在，以及其分数值。
    

*   **时间复杂度**：
    

*   查找、插入、删除：`O(1)`。
    

##### zskiplist 和 hashtable 的组合

**为什么需要组合两种结构**？

*   跳跃表（`zskiplist`）：
    

*   支持按分数排序的快速操作。
    
*   能高效实现范围查询和按分数排序的功能。
    

*   哈希表（`hashtable`）：
    

*   提供快速的元素查找和分数更新。
    
*   弥补跳跃表在精确查找上的性能不足。
    

**两者协同工作**：

1.  插入或删除一个元素时：
    

*   在 `hashtable` 中存储或删除成员和分数的映射。
    
*   同时在 `zskiplist` 中插入或删除节点，保持排序。
    

3.  查询元素是否存在时：
    

*   使用 `hashtable` 进行快速查找。
    

5.  进行范围查询或排序时：
    

*   使用 `zskiplist` 高效实现按分数排序或范围扫描。
    

**优势分析**

*   **跳跃表的排序和范围操作**：
    

*   允许快速实现按分数排序和范围查找。
    
*   时间复杂度为 `O(log N)`。
    

*   **哈希表的快速查找**：
    

*   提供成员到分数的直接映射，查找效率为 `O(1)`。
    

*   **内存效率**：
    

*   跳跃表的结构简单，节点的动态分配优化了内存使用。
    
*   哈希表避免了重复排序，提高了效率。
    

* * *

特殊数据类型
------

### 6\. Bitmaps（位图）

*   **概述**：以位的形式存储数据，每个键对应一个字符串，可以**操作字符串的二进制位**。
    
*   **特点**：
    

*   位操作效率高，适合存储二进制状态。
    
*   最大大小同字符串（512 MB）。
    

*   **常见用途**：
    

*   用户签到（按日期设置某天状态）。
    
*   在线状态记录。
    

*   **常用命令**：
    

*   `SETBIT key offset value`：设置指定偏移位的值。
    
*   `GETBIT key offset`：获取指定偏移位的值。
    
*   `BITCOUNT key`：统计所有位为 1 的数量。
    

* * *

### 7\. HyperLogLog

*   **概述**：一种基于概率的数据结构，用于估算集合的基数（**去重后的元素数量**）。
    
*   **特点**：
    

*   适合存储大规模数据，内存占用固定为 12 KB。
    
*   结果是近似值，但误差在 0.81% 以内。
    

*   **常见用途**：
    

*   网站 UV 统计（独立访客）。
    
*   近似计数。
    

*   **常用命令**：
    

*   `PFADD key element`：添加元素。
    
*   `PFCOUNT key`：返回估算的基数值。
    

* * *

### 8\. Geo（地理位置）

*   **概述**：用于存储**地理位置信息**（经纬度），并支持基于地理位置的操作。
    
*   **特点**：
    

*   可以计算两点之间的距离。
    
*   支持范围查询（如附近的人）。
    

*   **常见用途**：
    

*   附近位置查询。
    
*   地理信息存储。
    

*   **常用命令**：
    

*   `GEOADD key longitude latitude member`：添加地理位置。
    
*   `GEODIST key member1 member2`：计算两点间距离。
    
*   `GEORADIUS key longitude latitude radius`：按范围查询地理位置。
    

* * *

### 9\. Streams（流）

*   **概述**：Redis 的**消息队列实现**，用于生产者-消费者模型。
    
*   **特点**：
    

*   支持消费者组、消息确认。
    
*   可以持久化消息。
    

*   **常见用途**：
    

*   实时日志。
    
*   消息分发。
    

*   **常用命令**：
    

*   `XADD key * field value`：添加消息。
    
*   `XRANGE key start end`：按范围读取消息。
    
*   `XREADGROUP`：消费者组读取消息。
    

* * *

底层数据类型
------

Redis 对用户暴露的基本类型 `Value Type`（如字符串、哈希、列表等）实际是通过**底层多种高效数据结构**实现的。这些数据结构在性能、内存占用、以及适用场景上各有特点，以下为详细介绍：

1.  **SDS（Simple Dynamic String）**：简单动态字符串，支持高效扩容。
    
2.  **LinkedList**：双向链表。
    
3.  **HashTable**：哈希表，支持平滑扩容。
    
4.  **Zskiplist**：跳跃表，支持排序和范围查询。
    
5.  **IntSet**：整数集合，存储小规模整数。
    
6.  **ZipList**：压缩列表，节省内存。
    
7.  **QuickList**：结合链表和压缩列表，兼顾内存和效率。
    
8.  **ZipMap**：轻量级字典，适合小规模场景。
    

以下是 Redis 的 8 种底层数据结构及其用途汇总：

底层数据结构

数据类型使用场景

特点/用途

SDS

String

存储字符串，支持动态扩容，二进制安全。

intset

Set

存储小规模整数集合，内存节省。

ziplist

Hash、List、Sorted Set

小数据量场景，连续内存存储，节省内存。

linkedlist

List（早期实现）

双向链表，已被 quicklist 替代。

quicklist

List

链表+ziplist 的结合，内存高效、操作灵活。

hashtable

Hash、Set

大数据量场景，提供 O(1) 的查找性能。

Zskiplist

Sorted Set

跳跃表，支持范围查询和排序。

dict

Hash、Set、Sorted Set

通用哈希表，动态扩容，支持快速查找。

Redis 的灵活实现结合了不同数据结构的优点，针对不同场景优化性能与内存占用。

* * *

### SDS（Simple Dynamic String）

*   **简介**： SDS 是 Redis 用于存储字符串的动态字符串结构，能够支持二进制数据和动态扩容。
    
*   **特点**：
    

*   **二进制安全**：可以存储任意二进制数据（如图片、序列化对象）。
    
*   **动态扩容**：自动扩展和缩小，避免频繁的内存分配。
    
*   **高效操作**：记录已用长度和未用空间，减少字符串拼接时的性能损耗。
    

*   **结构**：
    
        struct sdshdr {    int len;         // 已使用长度    int free;        // 未使用长度    char buf[];      // 字符数组};
    
*   **应用场景**：
    

*   用于实现 Redis 的字符串类型。
    
*   实现键值对中的键和某些简单值。
    

* * *

### LinkedList（链表）

*   **简介**： Redis 的链表是一个通用的双向链表，节点通过指针连接。
    
*   **特点**：
    

*   **双向链表**：每个节点包含前驱和后继指针。
    
*   **通用性强**：节点的数据由 `void*` 指针指向，可以存储任意类型数据。
    
*   **灵活性高**：适合频繁插入和删除操作的场景。
    

*   **结构**：
    
        typedef struct listNode {    struct listNode *prev;  // 前向指针    struct listNode *next;  // 后向指针    void *value;            // 节点值} listNode;
    
*   **应用场景**：
    

*   实现早期 Redis 的列表类型（已被 quicklist 替代）。
    
*   用于其他需要链表结构的功能。
    

* * *

### HashTable

*   **简介**： Redis 的字典使用双哈希表实现，支持高效的查找、插入和删除操作。
    
*   **特点**：
    

*   **双哈希表**：一个用于存储数据，另一个在扩容时用于渐进式数据迁移。
    
*   **平滑扩容**：通过渐进式扩展减少扩容对性能的影响。
    

*   **结构**：
    
        typedef struct dictht {    dictEntry **table;      // 哈希表数组    unsigned long size;     // 哈希表大小    unsigned long sizemask; // 掩码，用于计算索引    unsigned long used;     // 已用节点数量} dictht;
    
*   **应用场景**：
    

*   实现 Redis 的哈希类型。
    
*   用于内部数据存储，如保存键空间。
    

* * *

### Zskiplist（跳跃表）

*   **简介**： 跳跃表是一种基于链表的有序数据结构，支持高效的范围查询和排序。
    
*   **特点**：
    

*   **多层索引**：通过额外的索引层提高查找效率。
    
*   **简单高效**：实现简单，性能接近平衡树。
    

*   **结构**：
    
        typedef struct zskiplistNode {    double score;                // 分数    robj *obj;                   // 成员对象    struct zskiplistNode *backward; // 后向指针    struct zskiplistLevel {        struct zskiplistNode *forward; // 前向指针        unsigned int span;           // 层跨度    } level[];} zskiplistNode;
    
*   **应用场景**：
    

*   实现 Redis 的有序集合（Sorted Set）类型。
    

* * *

### Intset（整数集合）

*   **简介**： Redis 的整数集合是一个有序的整数数组，用于存储小规模整数集合。
    
*   **特点**：
    

*   **有序存储**：通过二分查找快速定位元素。
    
*   **节省内存**：自动根据数据类型调整存储大小（如 int16、int32、int64）。
    

*   **结构**：
    
        typedef struct intset {    uint32_t encoding;      // 当前编码方式    uint32_t length;        // 元素数量    int8_t contents[];      // 数据内容} intset;
    
*   **应用场景**：
    

*   用于实现 Redis 的 Set 类型（当集合较小时）。
    

* * *

### Ziplist（压缩列表）

*   **简介**： 压缩列表是一种内存紧凑型的双向链表，用于存储小规模数据。
    
*   **特点**：
    

*   **节省内存**：数据紧凑存储，适合存储少量元素。
    
*   **操作简单**：支持顺序遍历、插入和删除操作。
    

*   **结构**：
    
        struct ziplist {    uint32_t zlbytes;        // 列表总字节数    uint32_t zltail;         // 表尾偏移量    uint16_t zllen;          // 列表元素数量    unsigned char entries[]; // 数据条目};
    
*   **应用场景**：
    

*   实现 Redis 的列表和哈希类型（当数据量较小时）。
    

* * *

### Quicklist（快速列表）

*   **简介**： quicklist 是 ziplist 和链表的结合体，兼顾内存利用率和操作效率。
    
*   **特点**：
    

*   **高效存储**：链表中的每个节点存储一个 ziplist。
    
*   **灵活性强**：既支持高效的插入删除，又节省内存。
    

*   **结构**：
    
        typedef struct quicklistNode {    unsigned char *zl;       // ziplist 数据    struct quicklistNode *prev; // 前驱节点    struct quicklistNode *next; // 后继节点} quicklistNode;
    
*   **应用场景**：
    

*   实现 Redis 的列表类型（List）。
    

* * *

### Zipmap（压缩字典）

*   **简介**： zipmap 是一种轻量级的哈希表结构，用于小规模场景。
    
*   **特点**：
    

*   **内存占用小**：适合存储少量键值对。
    
*   **直接持有数据**：不支持嵌套结构。
    

*   **结构**：
    

*   由紧凑的键值对序列组成，节省内存。
    

*   **应用场景**：
    

*   实现 Redis 的哈希类型（当数据量较小时）。
    

* * *

redisObject：衔接底层数据结构与 Value Type 的桥梁
------------------------------------

在 Redis 中，`redisObject` 是一个核心的数据结构，主要用于衔接 Redis 的 **Value Type（数据类型）** 和 **底层存储实现**。每个 Redis 中的 Key 和 Value 实际上都是一个 `redisObject` 实例。

### redisObject 的结构

`redisObject` 的主要结构如下：

    typedef struct redisObject {    unsigned type:4;       // 数据类型（Value Type），如 String、Hash、List、Set、ZSet。    unsigned encoding:4;   // 数据的底层编码类型，如 raw、int、ziplist、hashtable。    unsigned lru:24;       // 最近一次访问时间（LRU，用于内存管理）。    int refcount;          // 引用计数，用于内存回收。    void *ptr;             // 指向具体数据的指针。} robj;

### redisObject 的关键字段

1.**`type`（数据类型）**：

*   表示 Value 的逻辑类型。
    
*   包括：String、Hash、List、Set、ZSet 等。
    
*   决定了 Redis 对外暴露的操作接口。
    

2.**`encoding`（底层实现编码）**：

*   指定该数据类型使用的底层存储结构。
    
*   不同的数据类型可能有多种底层实现，例如：
    

*   String 类型：`raw`（普通字符串）或 `int`（整型优化）。
    
*   Hash 类型：`ziplist`（压缩列表）或 `hashtable`（哈希表）。
    
*   List 类型：`quicklist`。
    

*   Redis 会根据数据规模自动选择最合适的底层结构。
    

3.**`lru`（最近访问时间）**：

*   用于记录该对象的最近访问时间（以秒为单位）。
    
*   配合 Redis 的 LRU 内存淘汰策略，决定是否需要将对象从内存中删除。
    

4.**`refcount`（引用计数）**：

*   用于引用管理，避免重复内存分配。
    
*   当引用计数为 0 时，Redis 会回收该对象的内存。
    

5.**`ptr`（指针）**：

*   指向实际存储数据的地址。
    
*   数据存储的具体形式由 `encoding` 决定。
    

* * *

### redisObject 的作用

1.**连接 Value Type 和底层实现**：

*   RedisObject 的 `type` 表示数据的逻辑类型。
    
*   RedisObject 的 `encoding` 表示底层实现，负责优化内存和性能。
    
*   通过 `redisObject`，Redis 能在不改变逻辑接口的前提下，动态切换底层实现。
    

2.**内存管理**：

*   使用 `refcount` 和 `lru` 实现高效的内存管理。
    
*   支持对象的生命周期管理和 LRU 淘汰机制。
    

3.**提高灵活性**：

*   RedisObject 的多层抽象允许 Redis 在各种场景中灵活优化性能，例如：
    

*   小数据用压缩结构（如 `ziplist`）节省内存。
    
*   大数据用高效结构（如 `hashtable`）提高操作速度。
    

  

  

热门文章回顾

欢迎订阅我们的Cookbook知识合集，目前《**MySQL数据库**》合集已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQl7ZWgibZwFCfq5LKkol8ld1XOU3jIiccf0u9aMI2xMLMTA1opQZgGxLDicbVZbtfsbDxEGcDN5npQ/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3863027493087100937&scene=173&sessionid=1740445291&enterid=1740445292&from_msgid=2247484754&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言