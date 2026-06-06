     每日一解｜Redis雪崩、穿透、击穿 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

每日一解｜Redis雪崩、穿透、击穿
==================

原创 李歘歘 编程Cookbook 2025-09-09 10:00 安徽

> 原文地址: [https://mp.weixin.qq.com/s/t4-XoapEM-yoovjeenRBBQ](https://mp.weixin.qq.com/s/t4-XoapEM-yoovjeenRBBQ)

> 大家好，这里是**编程Cookbook**。本文先简要介绍为什么需要使用Redis，以及过期键的删除策略，进而详细介绍Redis雪崩、穿透、击穿的发生场景和解决方案。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2QC48qkiaiaiaDPia7Tic70wqTEqy2PXyO82UsBkmoxKd6WFPibJooZowg2Gw/640?wx_fmt=png&from=appmsg)

* * *

**目录**

*   前情提要
    

*   为什么使用redis？
    
*   Redis 的过期键删除策略
    
*   数据读取流程
    

*   三种问题及解决方案
    

*   1\. 缓存雪崩
    
*   2\. 缓存穿透
    
*   3\. 缓存击穿
    
*   对比总结
    

* * *

前情提要
----

### 为什么使用redis？

1.  提高性能：缓存查询速度比数据库查询速度快(内存Vs硬盘)；
    
2.  提高井发能力：缓存分担了部分请求,支持**更高的并发**。
    

### Redis 的过期键删除策略

Redis 为管理内存，对设置了过期时间的键采用了以下三种删除策略：

1.  **定时过期**：
    

*   **描述**：为每个**设置了过期时间**的键创建一个**定时器**，到达过期时间立即清除。
    
*   **优点**：对内存很友好，过期数据能及时清除。
    
*   **缺点**：**需要消耗大量的 CPU 资源**来处理定时器，影响缓存响应时间和吞吐量。
    

3.  **惰性过期**：
    

*   **描述**：只有在**访问某个键时才判断其是否过期**，过期则清除。
    
*   **优点**：最大化节省 CPU 资源。
    
*   **缺点**：可能会有大量过期键未被访问而占用内存。
    

5.  **定期删除**：
    

*   **描述**：**每隔一定时间扫描 `expires` 字典中的部分键，清除过期键**。
    
*   **优点**：**折中策略**，通过调整扫描时间间隔和每次扫描数量，平衡 CPU 和内存资源。
    

默认使用惰性过期 (Lazy Expiration)和定期删除 (Periodic Deletion)两者结合的方式，能够在性能和内存使用之间找到一个良好的平衡。

### 数据读取流程

Redis 的数据读取通常遵循以下步骤：

1.  **缓存命中**：如果数据在缓存中存在，直接从缓存中读取。
    
2.  **缓存未命中**：如果缓存中没有数据，则查询数据库，获取数据后写入缓存供下次使用。
    

三种问题及解决方案
---------

*   **缓存雪崩**：主要解决缓存大规模失效问题，核心在于错峰和高可用。
    
*   **缓存穿透**：主要解决请求不存在数据的问题，核心在于布隆过滤器和空值缓存。
    
*   **缓存击穿**：主要解决热点数据失效问题，核心在于互斥锁和逻辑过期。
    

### 1\. 缓存雪崩

**定义**：在某一时间段内，**缓存集中过期** 或 **Redis 服务宕机**，导致大量请求直接涌向数据库，可能引发数据库崩溃。

**原因**： 内存昂贵且有限，所以Redis需要给数据设置过期时间，将过期键数据删除。

*   缓存中的大量数据设置了相同的过期时间，导致集中失效。
    
*   缓存服务宕机或崩溃，所有缓存失效。
    

**解决方案**：

1.  **缓存失效时间错峰**：
    
        SET key value EX 300 + random(60)  # 过期时间加随机值
    

*   给缓存的过期时间增加一个随机值，减少同一时间段的缓存同时过期。
    

3.  **事发前——Redis 高可用架构**
    

*   实现 Redis 主从架构或 Redis Cluster，避免单点故障。
    
*   使用 Sentinel（哨兵）进行故障转移，尽量避免Redis挂掉这种情况发生。
    

5.  **事发中——本地缓存和限流**
    

*   在 Redis 宕机时，启用本地缓存（如 Ehcache）。
    
*   通过限流（如 Hystrix）保护数据库(起码能保证我们的服务还是能正常工作的)。
    

7.  **事发后——Redis 持久化**
    

*   开启 RDB 或 AOF 持久化，重启后自动从磁盘上加载数据，快速恢复缓存数据。
    

* * *

### 2\. 缓存穿透

**定义**：用户**请求的键在`缓存`和`数据库`中`都不存在`**，导致每次请求都会直接访问数据库。

> 为什么说**键在数据库中也不存在**呢？ 因为如果键在数据库中存在，第一次命中，就会写入缓存，下次就不会请求到数据库，不属于缓存穿透

**原因**：

*   恶意攻击：通过大量请求不存在的键对系统进行攻击。例如 ID 为负数或不存在的用户数据。
    
*   数据不全：一些正常请求因为数据未命中而直接访问数据库。
    

**解决方案**：

1.**布隆过滤器**：

*   在缓存前引入布隆过滤器，用于判断请求的键是否**可能**存在：
    
        # 添加数据到布隆过滤器BF.ADD filter "valid_key"# 查询数据是否存在BF.EXISTS filter "invalid_key"  # 返回 false，直接拦截请求
    

*   如果布隆过滤器判断不存在，直接返回，无需访问缓存和数据库。
    
*   如果布隆过滤器判断可能存在，再访问缓存或数据库。
    

2.**缓存空值**：

*   当查询结果为空时，将空值存入缓存，并设置较短的过期时间。
    
        SET key "null" EX 60  # 缓存空值 60 秒
    
    > 这种情况我们一般会将空对象设置一个较短的过期时间（时间太长的话，万一数据库中已经有数据了，但是长时间命中redis发现没有数据，导致用户拿不到数据）。
    

3.**参数校验**：

*   对输入的参数进行校验，避免无效请求到达后端。
    

4.**限流防护**：

*   对频繁请求不存在键的客户端进行限制，防止恶意攻击。
    

* * *

### 3\. 缓存击穿

**定义**：当缓存中某个高频访问的`热点键过期`时，大量请求同时到达数据库，造成数据库压力骤增。

**场景**：

*   一个热点数据被大量访问，且缓存突然失效，失效后请求全部打到数据库。
    

**解决方案**：

1.  **热点键永不过期**：
    

*   热点键不设置过期时间，直接通过覆盖更新来保持数据一致性。
    

3.  **加互斥锁**：
    
        SET lock:key "unique_value" NX EX 10  # 设置分布式锁
    

*   使用 Redis 或 Zookeeper 的**分布式锁**，控制只有**一个线程能访问数据库并更新缓存**，其余线程等待。
    

5.  **热点键限流**：
    

*   对热点键的请求进行限流，避免短时间内大量请求涌入。
    

7.  **热点数据分片**：
    

*   将热点数据分散到不同的 Redis 节点或分布式服务中，减少单点压力。
    

* * *

### 对比总结

**问题**

**定义**

**原因**

**解决方案**

缓存雪崩

大量缓存数据同时失效，导致请求集中打到数据库或服务

缓存失效时间一致，缓存服务宕机

错峰失效、缓存预热、高可用集群、限流降级

缓存穿透

请求的键既不在缓存中，也不在数据库中

恶意攻击、数据不全

布隆过滤器、空值缓存、参数校验、限流防护

缓存击穿

热点数据缓存失效时，大量请求同时查询该数据

热点数据失效，大量请求集中到数据库

互斥锁机制、逻辑过期、请求分流、分布式限流

  

  

热门合集回顾

欢迎订阅我们的Cookbook知识合集，目前《操作系统》、《计算机网络》、《**MySQL数据库**》、《Redis**数据库**》和 《**Go语言**》等 Cookbook 基本更新完成，欢迎**点击下方图片进入合集目录**。

  

[![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZ0qadWkMmy4ZfZDkQF1TtVmLqnaJ261iblulm1urVt4qGFC8HQ9USxLQ/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3972105647054798849&subscene=0&scenenote=https%3A%2F%2Fmp.weixin.qq.com%2Fs%3F__biz%3DMzA4Mzc2ODc2Ng%3D%3D%26mid%3D2247485421%26idx%3D1%26sn%3D267c15faff0411888333239cd291bdf7%26chksm%3D9ee0f862243f8e9eedbacfc5eb579c2a6e395ba5d12718333edfcd6d715274662f43964a2511%26scene%3D0%26xtrack%3D1%26key%3Ddaf9bdc5abc4e8d031669e4b31ad03bd0a7f85f6d20be04bf15348ab596d84fbdbb706c98a946ad38ff311172496c5ae0d0531a127036b1a8f512e4810b3098bc64e63dda6dd815bc64b90ee3a0833576126ce9daed7338358e30de14e7969144807abc03f0e99d6ee0954e2c3ad502bab1c97d39fcdbd1ad1df7980f44bd44c%26ascene%3D15%26uin%3DMTI3Nzg3ODg3MQ%253D%253D%26devicetype%3DiMac%2BMac14%252C9%2BOSX%2BOSX%2B13.2.1%2Bbuild\(22D68\)%26version%3D13080215%26nettype%3DWIFI%26lang%3Dzh_CN%26session_us%3Dgh_c0ff303a35ed%26countrycode%3DBS%26fontScale%3D100%26exportkey%3Dn_ChQIAhIQt1dM2ihFkEuCCMQ%252FjktHxhKQAgIE97dBBAEAAAAAAHIWMWwxOt8AAAAOpnltbLcz9gKNyK89dVj0dRkMjH9qU6WPPx%252Bb4DJK5it%252FUJHUyCfrLVw%252Bns6nxwkXSMrAK%252FhSRI5sePAkn%252FGPf%252Bf9KQvdqCH3tdI2jEGojvCG9M02%252Bk2XkA8DQAYI%252B2aXTBegDXEU1SBJSZohAQ4JZUjGhV3bv2harb09%252BUc4RRvgmX4agT7VU76p2UExOgzE2ffbxrnZX9wzzypczcgt48sGlXt83jwbP8SXkR3nGzU3rZwDIVxmYs1M9FUD7Un8Ivb898JEEuxvqClmwGpjLFjmy4s3Dt22wVY8r2MTDXCiWwc80oOmQuSsABMIAEN%252BXVu8UiC6XW6s%26acctmode%3D0%26pass_ticket%3DSMWcH0UcP3qj3%252BPtVz3tmk4JrwibxgZW6QJtllCatjtgDzt2erRTWK1vVRlY1Q2F%26wx_header%3D0%26fasttmpl_type%3D0%26fasttmpl_fullversion%3D7724756-zh_CN-zip%26fasttmpl_flag%3D1&nolastread=1&scene=21#wechat_redirect)

  
[![图片](https://mmbiz.qpic.cn/mmbiz_jpg/BcFGiaibWRapmreF5QWBUFCbNIJg126W0IsHy6GgTkFIddJ7sEL43opVUjZuFNIV3vZicq9QouVIauZpOoXG2nfQw/640?wx_fmt=jpeg&from=appmsg&watermark=1&tp=wxpic&wxfrom=5&wx_lazy=1)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=4026982702766342159&scene=21#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQl7ZWgibZwFCfq5LKkol8ld1XOU3jIiccf0u9aMI2xMLMTA1opQZgGxLDicbVZbtfsbDxEGcDN5npQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3863027493087100937&scene=173&sessionid=1740445291&enterid=1740445292&from_msgid=2247484754&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2bHib5IibxYuiaylKicCUqaicIgibvsrZzYyM4zfALY1DNDfx4wrHIEoGk6wA/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3872358459978956805&scene=173&sessionid=1740535581&enterid=1740535582&from_msgid=2247484881&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkwZaozibeePjvAFiaLhkXNPzRNcZGQAaoKeE0t2ay78nG7GTYOzYicdNwaTqrqbtVE87thE9z1armew/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3874583087514271749&scene=173&subscene=&sessionid=svr_f2d6b3390fc&enterid=1740710012&from_msgid=2247485127&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmJrNdnZf2icvLsDk3V223j9QCt0dY3FX1XEEdtZVyVq1hyBREAXF5XhOeXS1BbxV0yAVCfPKiaMYwA/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3878204015292858377&scene=126#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmJrNdnZf2icvLsDk3V223j9aVriboJlWGW8o32nBlHPRnLtf58ZoYRXD05G5I4TiclRrJLnxyJE9g0A/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3877512012947144711&scene=126#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZcjzIdDwqQNYnFw7cqW9ef5aMiav3BJgGG4uOCV08r0HGho8ib9TjiaiaibQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247485348&idx=1&sn=6f7de0df609ad0691e1ce455496d54da&scene=21#wechat_redirect)

  

  
  

  

交流群

![图片](https://mmbiz.qpic.cn/mmbiz_jpg/BcFGiaibWRapkN0ibDlMgcn2pxPyvL51j0yvZMMMcdrqyaYricOZcnhAoF5FHNIStPbbpicf5HGTjNc8TQKT2zNrSXw/640?wx_fmt=other&from=appmsg&watermark=1&wxfrom=5&wx_lazy=1&tp=wxpic)

  

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言