     Redis数据库——8种内存淘汰机制 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

Redis数据库——8种内存淘汰机制
==================

原创 李歘歘 编程Cookbook 2025-03-14 10:22 山西

> 原文地址: [https://mp.weixin.qq.com/s/jveBBNZ880Z8ybpexryVDw](https://mp.weixin.qq.com/s/jveBBNZ880Z8ybpexryVDw)

> 大家好，这里是**编程Cookbook**，关注公众号「编程Cookbook」，获取更多面试资料。本文详细介绍Redis的8种内存淘汰机制。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2icEGOyOoB5fy0PqR4J0qOaYYlvjNicHmzmh3toOKIm8ttc4Z3d0aaJwQ/640?wx_fmt=png&from=appmsg)

* * *

**目录**

*   过期键删除策略
    
*   内存淘汰机制
    

*   Redis 3.0 的淘汰机制——近似 LRU 算法
    
*   Redis 4.0 的新增的淘汰机制——LFU 算法
    

* * *

过期键删除策略
-------

Redis 为管理内存，对设置了过期时间的键采用了以下三种删除策略：

1.  **定时过期**：
    

*   **描述**：为每个设置了过期时间的键创建一个定时器，到达过期时间立即清除。
    
*   **优点**：对内存很友好，过期数据能及时清除。
    
*   **缺点**：需要消耗大量的 CPU 资源来处理定时器，影响缓存响应时间和吞吐量。
    

3.  **惰性过期**：
    

*   **描述**：只有在访问某个键时才判断其是否过期，过期则清除。
    
*   **优点**：最大化节省 CPU 资源。
    
*   **缺点**：可能会有大量过期键未被访问而占用内存。
    

5.  **定期删除**：
    

*   **描述**：每隔一定时间扫描 `expires` 字典中的部分键，清除过期键。
    
*   **优点**：折中策略，通过调整扫描时间间隔和每次扫描数量，平衡 CPU 和内存资源。
    

默认使用**惰性过期 (Lazy Expiration)和定期删除 (Periodic Deletion)** 两者结合的方式，能够在性能和内存使用之间找到一个良好的平衡。

内存淘汰机制
------

#### 内存限制设置

*   Redis 可以通过参数 `maxmemory` 设置内存最大限制，从而避免 Redis 占满机器的内存，影响其他服务。
    
*   **默认值**：
    

*   `maxmemory=0`，表示没有限制。
    
*   在 **32 位系统** 上，Redis 最大支持内存为 3GB（32 位系统最大内存为 4GB）。
    
*   在 **64 位系统** 上，Redis 的最大内存限制为物理机的可用内存。
    

Redis 的 `maxmemory` 参数和内存淘汰机制，使其成为一种有效的缓存方案，是 Memcached 的有效替代方案。

#### 常见策略

当内存达到 `maxmemory` 限制时，Redis 会按照 `maxmemory-policy` 启动相应的淘汰策略，Redis **默认**的内存淘汰策略是：**noeviction**。**常见策略**如下：

##### 1\. 针对设置了过期时间的键

*   `volatile-lru`：仅对设置了过期时间的键，淘汰最近最少使用的键。
    
*   `volatile-ttl`：仅对设置了过期时间的键，淘汰剩余时间最短的键。
    
*   `volatile-random`：仅对设置了过期时间的键，随机淘汰。
    
*   `volatile-lfu`：仅对设置了过期时间的键，淘汰访问频率最低的键。
    

##### 2\. 针对所有键

*   `allkeys-lru`：对所有键，淘汰最近最少使用的键。
    
*   `allkeys-random`：对所有键，随机淘汰。
    
*   `allkeys-lfu`：对所有键，淘汰访问频率最低的键。
    

##### 3\. 无淘汰策略

*   `noeviction`：不进行淘汰，当内存超限时直接返回错误。
    

### Redis 3.0 的淘汰机制——近似 LRU 算法

**策略**

**含义**

**特性**

`noeviction`

**不淘汰**

内存超限后写命令返回错误（如 OOM，`del` 命令除外）。

`allkeys-lru`

所有键的 `LRU`淘汰

在所有键中按照最近最少使用（LRU）原则剔除键，释放空间。

`volatile-lru`

设置过期键的 `LRU` 淘汰

仅在设置了过期时间的键范围内按照 LRU 原则淘汰键（未设置过期时间则不淘汰）。

`allkeys-random`

所有键`随机`淘汰

在所有键中随机选择淘汰。

`volatile-random`

设置过期键`随机`淘汰

仅在设置了过期时间的键范围内随机选择淘汰。

`volatile-ttl`

**设置过期键按 TTL 淘汰**

优先删除剩余时间（TTL）最短的键。

#### LRU（Least Recently Used）优化设计

Redis 的 LRU 算法经过优化，保证内存占用与淘汰效果之间的平衡，体现了工程实现中对 **空间与时间的折中**。

> **注意**：在主从复制模式（Replication）下，如果从节点达到 `maxmemory` 限制，不会记录任何异常日志，但增量数据无法同步到从节点。

* * *

##### 1\. LRU 算法优化

*   Redis 3.0 的 LRU 算法是**近似实现**，并非精确 LRU。
    
*   为了平衡内存占用与性能，Redis 在实现 LRU 时使用了 **采样方法**：
    

*   默认从固定数量的键（由 `maxmemory-samples` 决定）中随机挑选一定数量的键进行比较，淘汰其中最符合 LRU 策略的键。
    
*   默认采样值为 **5**，可以通过 `maxmemory-samples` 调整。
    

*   **参数设置**：
    

*   使用 `CONFIG SET maxmemory-samples <count>` 动态调整采样数量，采样越多越接近理论 LRU，但会增加性能开销。
    

##### 2\. 近似 LRU 的特点

*   **优点**：节省内存，只需记录部分键的访问信息。
    
*   **缺点**：可能导致部分键未能准确淘汰，尤其在访问模式复杂时。
    
*   **适用场景**：
    

*   访问模式接近幂次分布时，近似 LRU 效果与理论 LRU 非常接近，几乎无差别。
    

##### 3\. 近似 LRU 与理论 LRU 效果对比

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x22KEBwWffyJeceiayib6hfWH9G4ziabgTdZKcL7ibWFku1ZiaeaC7zOVu1JQ/640?wx_fmt=png&from=appmsg)

*   当数据访问模式接近幂次分布（大部分访问集中于少数键）时，近似 LRU 表现与理论 LRU 几乎无差别。
    

* * *

### Redis 4.0 的新增的淘汰机制——LFU 算法

#### 1\. LFU 算法

*   Redis 4.0 引入了 **LFU（Least Frequently Used）** 算法，专注于键的**访问频率**，而非最近访问时间。
    
*   **LFU 的实现机制**：
    

*   使用 **Morris counters**（一种稀疏计数器算法）记录访问频率，占用内存极小。
    
*   计数器会随着时间衰减，以降低旧访问对频率统计的影响。
    
*   提供参数配置计数更新频率和衰减速度，灵活控制缓存命中率。
    

#### 2\. LFU 的特点

*   **与 LRU 的对比**：
    

*   LRU：基于最近使用时间，适合短期缓存需求。
    
*   LFU：基于访问频率，适合长期缓存需求。
    

*   **优点**：更适合评估键的整体重要性，避免 LRU 中因短期高频访问造成的缓存污染。
    
*   **应用场景**：
    

*   适用于需要长期保留高频访问键的场景，如热点数据。
    

#### 3\. 相关策略

*   `allkeys-lfu`：对所有键按 LFU 策略淘汰。
    
*   `volatile-lfu`：仅对设置了过期时间的键按 LFU 策略淘汰。
    

  

热门文章回顾

欢迎订阅我们的Cookbook知识合集，目前《**MySQL数据库**》合集已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQl7ZWgibZwFCfq5LKkol8ld1XOU3jIiccf0u9aMI2xMLMTA1opQZgGxLDicbVZbtfsbDxEGcDN5npQ/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3863027493087100937&scene=173&sessionid=1740445291&enterid=1740445292&from_msgid=2247484754&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

  

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言