     Redis数据库——布隆过滤器(BloomFilter) \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

Redis数据库——布隆过滤器(BloomFilter)
============================

原创 李歘歘 编程Cookbook 2025-03-19 08:30 山西

> 原文地址: [https://mp.weixin.qq.com/s/85AWJ5qsfuYW9xWgwYFuRA](https://mp.weixin.qq.com/s/85AWJ5qsfuYW9xWgwYFuRA)

> 大家好，这里是**编程Cookbook**。本文详细介绍Redis的布隆过滤器，解决缓存穿透的原理，及其改进的计数型布隆过滤器。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkwZaozibeePjvAFiaLhkXNPz0tfHV3IpVpIk7FzvVWgibH28UopeGXiaSBZd8E18YNS4QwcKTFISrkMg/640?wx_fmt=png&from=appmsg)

* * *

**目录**

*   布隆过滤器概述
    

*   用途
    
*   原理
    
*   实现过程
    
*   误判率（假阳性率）与设计参数
    
*   优点
    
*   缺点
    

*   计数型布隆过滤器（Counting Bloom Filter）
    

*   1\. 基本结构
    
*   2\. 插入操作
    
*   3\. 查询操作
    
*   4\. 删除操作
    
*   优点
    
*   缺点
    
*   总结
    

* * *

布隆过滤器概述
-------

布隆过滤器（Bloom Filter）是一种概率型数据结构，用于检测某个元素是否在一个集合中。其特点是能告诉你某个元素“**一定不存在** 或者 **可能存在**”于某个集合中。布隆过滤器实际上是**由一个很长的二进制向量和多个随机映射函数构成**：

**二进制向量**：由0和1组成，初始状态为0。

*   **0**表示某元素**一定不在**集合中。
    
*   **1**表示该元素**可能**在集合中。
    

### 用途

布隆过滤器广泛应用于需要**高效处理大规模数据的场景**，尤其是减少磁盘I/O或网络请求的场合。例如：

*   **网页 URL 去重**：通过布隆过滤器检查网址是否已存在，若已存在则不再读取。
    
*   **垃圾邮件识别**：通过发送方地址命中布隆过滤器的黑名单来过滤垃圾邮件。
    
*   **黑名单**：用于检测某个元素是否在黑名单中。
    
*   **查询加速**：尤其是基于键值对（KV）结构的数据查询。
    
*   **集合元素重复判断**：判断一个元素是否已经出现。
    
*   **Redis 缓存穿透问题**：避免不必要的缓存查询。
    

### 原理

在常规的数据结构中，判断某个元素是否存在通常使用 **HashMap**，通过哈希函数将元素映射为键（key），再通过哈希表查询。HashMap 的时间复杂度是 **O(1)**，但其存储开销较大（尤其是在数据集很大时）。当数据集存储在远程服务器上时，内存限制使得 HashMap 不适用。

布隆过滤器采用的 **K个哈希函数** 能够通过映射一个元素到 **位数组中的K个位置**

布隆过滤器通过使用 **K个哈希函数** 和 **长度为m的位数组** 来判断一个元素是否属于某个集合。它的核心思想是将元素映射到位数组的多个位置，这些位置被置为1。查询时检查对应位置是否为1，若有任一位置为0，则该元素绝对不存在。如果所有位置都为1，元素**可能**存在，但不一定真实存在。由于映射点是共享的，多个元素可能覆盖相同的位，因此布隆过滤器可能会存在误报。

**关键组件：**

*   **位数组（Bit Array）**：用于**存储数据的位数组**，所有位初始化为 0。每个元素通过哈希函数映射到位数组中的多个位置。
    
*   **哈希函数（Hash Functions）**：布隆过滤器使用多个不同的哈希函数（通常是 **k 个哈希函数**）来对同一个元素进行哈希运算，得到多个不同的哈希值，这些值将指向位数组中的不同位置。
    

### 实现过程

#### 插入元素

1.  给定一个元素 `x`，使用 **k 个哈希函数** `H1(x), H2(x), ..., Hk(x)` 计算出 **k 个索引**。
    
2.  将这些哈希值映射到位数组中对应的位置，将该位置的位设置为 1。
    

#### 查询元素的过程

1.  给定一个元素 `x`，使用相同的 **k 个哈希函数** 计算出 **k 个索引**。
    
2.  检查位数组中这些位置的值。如果 **所有位置** 都是 1，那么元素“**可能存在**”于集合中。
    
3.  如果 **任一位置** 是 0，则该元素**绝对不存在**于集合中。
    

### 误判率（假阳性率）与设计参数

布隆过滤器的假阳性率取决于以下几个因素：

*   **位数组的大小（m）**：位数组越大，每个元素对应的位置越多，哈希冲突的几率越小，误判率越低。
    
*   **哈希函数的个数（k）**：使用更多的哈希函数能够降低误判率，但也会增加计算开销。
    
*   **元素的数量（n）**：插入的元素越多，位数组中的填充率越高，误判率越高。
    

### 优点

*   **节省空间**：布隆过滤器只使用二进制数据，占用空间非常小。
    
*   **高效查询**：查询时间复杂度为 **O(K)**，K为哈希函数个数，查询速度非常快。
    
*   **保密性**：布隆过滤器本身不存储任何原始数据，仅存储二进制数据。
    

### 缺点

*   **误报**：由于哈希函数的映射特性，布隆过滤器可能会误报，**即返回元素“可能存在”，但实际上并不存在**。
    
*   **不能删除**：布隆过滤器**无法删除某个元素**，因为**多个元素可能共享同一哈希位**，删除某个元素可能影响其他元素的查询。
    

计数型布隆过滤器（Counting Bloom Filter）
-------------------------------

### 1\. 基本结构

与标准布隆过滤器的结构不同，计数型布隆过滤器使用一个 **计数器数组**（而不是位数组）。每个数组元素被替换成一个整数值，用来**记录该位置被多少次哈希映射过**。这些计数器通常是无符号整数（比如 `uint`），并且初始化为 0。

*   **位数组（bit array）**：布隆过滤器通常是一个只包含 0 和 1 的数组，用于表示一个集合中的元素是否存在。
    
*   **计数器数组（count array）**：计数型布隆过滤器中的每个位置包含一个计数器，记录该位置被多少个不同元素哈希映射到。
    

### 2\. 插入操作

插入操作的过程与标准布隆过滤器类似，但每次哈希映射到某个位置时，不是将该位置的位设置为 1，而是**将对应位置的计数器加 1**。

1.  对元素 `x` 使用 **k 个哈希函数**，生成 `k` 个哈希值，得到 `k` 个对应的数组索引。
    
2.  对每个哈希值对应的计数器进行 **加 1**，即增加该位置的计数器值。
    

### 3\. 查询操作

查询操作与标准布隆过滤器相似，通过 **k 个哈希函数** 计算出元素映射的位置，并检查这些位置的计数器值。

1.  对元素 `x` 使用 **k 个哈希函数**，计算出 `k` 个数组位置。
    
2.  检查这些位置的计数器值。如果所有的计数器值都大于 0，则元素“**可能存在**”。如果任意位置的计数器为 0，则该元素**绝对不存在**于集合中。
    

### 4\. 删除操作

删除操作是**计数型布隆过滤器的一个重要特性**。由于计数器数组用于跟踪每个位置的插入次数，我们可以通过减少计数器的值来实现删除操作。

1.  对元素 `x` 使用 **k 个哈希函数**，计算出 `k` 个数组位置。
    
2.  对每个位置的计数器进行 **减 1**，如果计数器值大于 0，则减少，否则不做任何操作。
    

### 优点

*   **支持删除操作**：标准的布隆过滤器不能删除元素，因为删除一个元素可能会破坏其他元素的查询结果。而计数型布隆过滤器通过维护计数器来支持删除操作，从而使得某个元素可以被删除。
    
*   **插入和查询时间复杂度都为 O(k)**，与标准布隆过滤器相同，因此查询效率依然非常高。
    

### 缺点

*   **内存消耗**：由于每个位置都使用一个计数器（而不是位数组的单一二进制位），计数型布隆过滤器的内存消耗比标准布隆过滤器大。特别是如果计数器的位数较多（例如使用 32 位计数器），则会显著增加内存开销。
    
*   **计数溢出问题**：计数器的值有上限（如 32 位计数器最大值为 `2^32 - 1`），当计数器溢出时，可能会导致错误的删除或查询结果，因此需要注意计数器溢出的情况。可以使用更大的计数器类型来减少溢出的风险，或者设计一定的溢出机制。
    

### 总结

布隆过滤器是一种用于高效判断元素是否存在于集合中的数据结构，具有空间节省和查询高效的优点，但存在误报率和无法删除元素的缺点。通过合理选择位数组长度和哈希函数个数，可以在空间效率和误报率之间进行平衡。计数型布隆过滤器通过扩展哈希位为计数器，解决了删除元素的问题。

  

热门文章回顾

欢迎订阅我们的Cookbook知识合集，目前《**MySQL数据库**》合集已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQl7ZWgibZwFCfq5LKkol8ld1XOU3jIiccf0u9aMI2xMLMTA1opQZgGxLDicbVZbtfsbDxEGcDN5npQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3863027493087100937&scene=173&sessionid=1740445291&enterid=1740445292&from_msgid=2247484754&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

  

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言