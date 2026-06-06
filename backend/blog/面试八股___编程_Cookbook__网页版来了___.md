     面试八股——「编程 Cookbook 」网页版来了！！！ \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

面试八股——「编程 Cookbook 」网页版来了！！！
============================

原创 李歘歘 编程Cookbook 2025-05-06 15:32 山西

> 原文地址: [https://mp.weixin.qq.com/s/cpJdkaSbFhKpcwEcOgupbg](https://mp.weixin.qq.com/s/cpJdkaSbFhKpcwEcOgupbg)

为了方便大家在客户端阅读，已经将大多数的文章上传至网页版，后续文章也会在公众号首发，之后再转发到网页版。大家可以点击文末 阅读原文 跳转到网页版链接。
===========================================================================

> 注意：文章后续的迭代和首发还是主要在公众号中，关注公众号，获得第一手资料。

🎉🎉 欢迎各位朋友来到CodingCookbook，我是🧑‍🍳主厨：**李歘歘**。

*   👯 编程Cookbook，我们的初衷和这个名字一样，像传统食谱给出具体的烹饪步骤和食材用量一样，精准的打造“编程食谱”。
    
*   🔭 这里专注于分享编程知识，包括但不限于编程语言知识，数据库，中间件等，如果你正在准备面试，需要这方面的准备，那么恭喜你，来对了！
    
*   🌱 本系列涵盖软件开发面试/学习过程中的众多相关知识点，目前基本更新完毕的笔记合集如下，内容包括但不限于以下领域：
    

*   **MySQL数据库**：涵盖三范式、存储引擎、事务、索引优化、MVCC、主从复制等核心知识点，助力系统掌握数据库内核机制；
    
*   **Redis数据库**：重点讲解数据结构、内存机制、并发处理、部署模式等，帮助理解其快速运行原理和应对缓存问题的方法；
    
*   **Go语言**：从语言基础到并发模型，深入剖析运行时、调度器、常用标准库和面试常考点；
    
*   **设计模式**：概要介绍创建型、结构型、行为型三大类设计模式，提升系统设计能力；
    
*   **消息队列（MQ）**：拆解基本原理与应用场景，助力快速理解分布式通信关键技术点；
    
*   **RPC**：一站式了解核心机制和演化过程，为理解微服务架构打基础；
    
*   **计算机网络**：涵盖HTTP、TCP/UDP及网络通信补充知识，是面试和系统学习的必备基础。
    

目录
==

MySQL数据库 Cookbook（基本更完）
-----------------------

![MySQL](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapn26n0XznGwUWscXgIlYfIXVbcqffibWl2dicAfMTjg1GGLvpxfxWWddic8khryLma8UEBOiaYQN98EXw/640?wx_fmt=png&from=appmsg)

公众号订阅：[MySQL数据库 Cookbook](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3863027493087100937&scene=126#wechat_redirect)  
网站订阅：MySQL数据库 Cookbook\[1\]  
字数：未知  
状态：更新完毕  
内容：

1.  MySQL数据库——数据库三范式
    
2.  MySQL数据库——存储引擎（InnoDB、MyISAM、MEMORY、ARCHIVE）
    
3.  MySQL数据库——常见的几种锁分类
    
4.  MySQL数据库——索引介绍
    
5.  MySQL数据库——索引结构之B + 树
    
6.  MySQL数据库——索引潜规则（最左前缀原则）
    
7.  MySQL数据库——索引潜规则（回表查询、索引覆盖、索引下推）
    
8.  MySQL数据库——事务介绍
    
9.  MySQL数据库——常见慢查询优化方式
    
10.  MySQL数据库——日志介绍
     
11.  MySQL数据库——主从复制
     
12.  MySQL数据库——多版本并发控制MVCC
     
13.  MySQL数据库——版本号机制和CAS（Compare And Swap）
     
14.  MySQL数据库——索引潜规则（最左前缀原则）
     

Redis数据库 Cookbook（基本更完）
-----------------------

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2bHib5IibxYuiaylKicCUqaicIgibvsrZzYyM4zfALY1DNDfx4wrHIEoGk6wA/640?wx_fmt=png&from=appmsg)

  
  
公众号订阅：[Redis数据库 Cookbook](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3872358459978956805&scene=126#wechat_redirect)  
网站订阅：Redis数据库 Cookbook\[2\]  
字数：未知  
状态：更新完毕  
内容：

1.  Redis数据库——数据结构类型
    
2.  Redis数据库——Redis雪崩、穿透、击穿
    
3.  Redis数据库——8种内存淘汰机制
    
4.  Redis数据库——内存分配器
    
5.  Redis数据库——Hash（哈希）的扩容机制(rehash)
    
6.  Redis数据库——ZSet的底层实现（跳表）
    
7.  Redis数据库——布隆过滤器(BloomFilter)
    
8.  Redis数据库——持久化机制
    
9.  Redis数据库——部署模式
    
10.  Redis数据库——主从复制
     
11.  Redis数据库——内存预分配
     
12.  Redis数据库——Sentinel哨兵机制
     
13.  Redis数据库——Cluster集群模式
     
14.  Redis数据库——单线程和并发请求
     
15.  Redis数据库——Redis快的原因
     

Go语言 Cookbook（基本更完）
-------------------

![Golang](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapn26n0XznGwUWscXgIlYfIXT3Mcg0K09zu84iciafTG7rMwvNR99Rb37Mr81R0OUwuzxbsOdsKb09pw/640?wx_fmt=png&from=appmsg)

公众号订阅：[Go语言 Cookbook](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3874583087514271749&scene=126#wechat_redirect)  
网站订阅：Go语言 Cookbook\[3\]  
字数：未知  
状态：更新完毕  
内容：

1.  Golang——语言基础知识
    
2.  Golang——切片与数组
    
3.  Golang——hashmap
    
4.  Golang——rune和byte
    
5.  Golang——Channel
    
6.  Golang——Interface类型
    
7.  Golang——数组、Slice、Map、Channel的并发安全性
    
8.  Golang——GPM调度器
    
9.  Golang——并发控制
    
10.  Golang——协程同步
     
11.  Golang——new()、make()和简短声明符
     
12.  Golang——error、panic以及defer
     
13.  Golang——内存（内存管理、内存逃逸、垃圾回收(GC)机制）
     
14.  Golang——包的循环引用问题(import cycle not allowed)和匿名导入
     
15.  Golang——常用库sync
     
16.  Golang——常用库context和runtime
     
17.  Golang——常用库reflect和unsafe
     

设计模式 Cookbook（基本更完）
-------------------

![Design-Pattern](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapn26n0XznGwUWscXgIlYfIXrsjEp7oOQUcF9w0LSsia4OdOR2fQCic75VnASCUbUIyPeJTd2Sib1pMqA/640?wx_fmt=png&from=appmsg)

订阅：[设计模式 Cookbook](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3878204015292858377&scene=126#wechat_redirect)  
网站订阅：设计模式 Cookbook\[4\]  
字数：未知  
状态：更新完毕  
内容：

1.  设计模式概要介绍
    
2.  设计模式之创建型
    
3.  设计模式之结构型
    
4.  设计模式之行为型
    

消息队列（MQ） Cookbook（基本更完）
-----------------------

![MQ](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapn26n0XznGwUWscXgIlYfIXibQx4q4z3bMnf3jcwxjPpuAP4KCyJ8M47zPst9oicaoMvIsB1N9rOXFw/640?wx_fmt=png&from=appmsg)

公众号订阅：[消息队列（MQ） Cookbook](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3877512012947144711&scene=126#wechat_redirect)  
网站订阅：消息队列（MQ） Cookbook\[5\]  
字数：未知  
状态：更新完毕  
内容：

1.  消息队列概要讲解（上）
    
2.  消息队列概要讲解（下）
    

RPC Cookbook（基本更完）
------------------

![RPC](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapn26n0XznGwUWscXgIlYfIXfTsy9Ko9b9JdVSQDyVF3moRen6f0yJQzWvMbO4DnhwY8NUuqQEfr3w/640?wx_fmt=png&from=appmsg)

公众号订阅：[RPC Cookbook](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3950709857686274056&scene=126#wechat_redirect)  
网站订阅：RPC Cookbook\[6\]  
字数：未知  
状态：更新完毕  
内容：

1.  RPC概要讲解
    

📢 推广
=====

*   欢迎关注我们的微信公众号「**编程Cookbook**」，获取更多独家内容和最新笔记更新。
    

![codingcookbook-gzh-tuiguang.jpg](https://mmbiz.qpic.cn/mmbiz_jpg/BcFGiaibWRapn26n0XznGwUWscXgIlYfIX6o4nM6FLhfo5RdFblCYCjxGgLy3cE0rXXySmN0bHTtwaJk0u2snHbQ/640?wx_fmt=jpeg&from=appmsg)

codingcookbook-gzh-tuiguang.jpg

### 参考资料

\[1\] 

MySQL数据库 Cookbook: _https://lichuachua.cn/tag/mysql/_

\[2\] 

Redis数据库 Cookbook: _https://lichuachua.cn/tag/redis/_

\[3\] 

Go语言 Cookbook: _https://lichuachua.cn/tag/golang/_

\[4\] 

设计模式 Cookbook: _https://lichuachua.cn/tag/design-pattern/_

\[5\] 

消息队列 Cookbook: _https://lichuachua.cn/tag/mq/_

\[6\] 

RPC Cookbook: _https://lichuachua.cn/tag/rpc/_

点击左下角阅读原文，可直达「编程 Cookbook 」网页版

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言