     每日一解｜MySQL最左前缀原则 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

每日一解｜MySQL最左前缀原则
================

原创 李歘歘 编程Cookbook 2025-10-20 10:00 安徽

> 原文地址: [https://mp.weixin.qq.com/s/OZzPO6q6U7KfwHMKBSH2XA](https://mp.weixin.qq.com/s/OZzPO6q6U7KfwHMKBSH2XA)

> 大家好，这里是**编程Cookbook**。本文详细介绍MySQL索引的关键潜规则——最左前缀原则。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQSKQahib2TDPxLdff0jJHVAEltTkqNibPDUNfjFy7jFBia51cKEtPcQDEBOhdckmZDWf4yxebxf5xg/640?wx_fmt=png&from=appmsg)

* * *

**目录**

*   图示单值索引和联合索引
    

*   单值索引
    
*   联合索引
    

*   最左前缀原则
    
*   示例分析
    

*   1\. 全值匹配查询时
    
*   2\. 匹配左边的列时
    
*   3\. 匹配列前缀（%）
    
*   4\. 匹配范围值
    
*   5\. 精确匹配某一列并范围匹配另外一列
    
*   6\. 排序
    

*   总结
    

* * *

图示单值索引和联合索引
-----------

### 单值索引

*   **单值索引（唯一索引、主键索引、全文索引等）** 是指在数据库表中创建的、仅涉及单个列的索引。也就是说，单值索引是基于表中的单一列（例如，单个字段）创建的索引结构。单值索引底层的 B+ 树如下所示：![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQSKQahib2TDPxLdff0jJHV7CTr0b1KZia6V8Fwt93XLrH0on5AIcktqQuib1WUv55sib5iaNotoWqcCQ/640?wx_fmt=png&from=appmsg)
    

### 联合索引

*   与单值索引只在一个列上建立，**联合索引建在多个列上的索引**，通常用于**优化多列查询**。当查询条件中涉及多个列时，数据库引擎会使用最适合的索引来提高查询效率。
    
*   联合索引的列顺序非常重要，通常是**根据查询中最常用的过滤列进行排序**。
    

联合索引的结构依旧是一颗 B+ 树，只不过**联合索引的键值数量不是一个**，而是多个，如下图所示：![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQSKQahib2TDPxLdff0jJHVDgxQsPrJDxJN3wybCmy2eGxGuAKtRn4NJS0UMfbqc7UXDiaSnXg1DrA/640?wx_fmt=png&from=appmsg)

当索引为联合索引时，数据库会**依据联合索引最左的字段来构建 B+ 树**，也叫 **最左前缀匹配原则**。

在上图中，我们假如创建一个 `(a, b)` 的联合索引，其中，**a, b 排序分析为：**

*   a顺序：1，1，2，2，3，3
    
*   b顺序：1，2，1，4，1，2
    

可以发现：

*   **a字段是有序排列**，**b字段是无序排列**（因为 B+ 树只能选一个字段来构建有序的树）。
    
*   但在 a 相等的情况下，**b 字段是有序的**。
    

这符合我们的编程习惯，在平时的编程中，我们常常需要对两个字段进行排序：

*   首先按照第一个字段排序。
    
*   如果第一个字段相等，则用第二个字段排序。
    

这种排序思想同样被用到了 B+ 树中。

最左前缀原则
------

*   **最左优先**：以最左边的字段为起点，任何连续的索引都能匹配上。
    
*   **范围查询字段后停止**：例如遇到 `>`、`<`、`BETWEEN`、`LIKE`之后，下一个列就不会再使用索引进行匹配。
    

下面将通过一些例子，来讲清楚最左前缀原则应该遵守的规则。

示例分析
----

我们创建联合索引 `(a, b, c)`：

*   `CREATE INDEX idx_abc ON table_name (a, b, c);`
    

### 1\. 全值匹配查询时

例如：

*   `select * from table_name where a = '1' and b = '2' and c = '3'`
    
*   `select * from table_name where b = '2' and a = '1' and c = '3'`
    
*   `select * from table_name where c = '3' and b = '2' and a = '1'`
    

这些查询都**能用到索引**，因为查询条件顺序调换不影响查询结果，因为 MySQL 中有**查询优化器，会自动优化查询顺序**。

### 2\. 匹配左边的列时

例如：

*   `select * from table_name where a = '1'`
    
*   `select * from table_name where a = '1' and b = '2'`
    
*   `select * from table_name where a = '1' and b = '2' and c = '3'`
    

这些查询都从最左边开始连续匹配，**用到了索引**。

但如果查询条件**没有从最左边开始**，则**不会使用联合索引**，**查询会转为全表扫描**：

*   `select * from table_name where b = '2'`
    
*   `select * from table_name where c = '3'`
    
*   `select * from table_name where b = '1' and c = '3'`
    

这些没有从最左边开始，最后查询**没有用到索引**，用的是全表扫描。

*   `select * from table_name where a = 1 and c = 3`
    

**部分索引**，只有 a 列用到了索引，c 列无法使用索引。

### 3\. 匹配列前缀（%）

对于字符型字段的匹配：

*   如果查询条件是**前缀匹配**（例如 `a like 'As%'`），**可以使用索引**，因为前缀是有序的。
    
*   如果查询条件是**后缀或中缀匹配**（例如 `a like '%As'` 或 `a like '%As%'`），则**不能使用索引**，需要全表扫描。
    

例子：

*   `select * from table_name where a like 'As%'`（前缀匹配，走索引查询）
    
*   `select * from table_name where a like '%As'`（全表查询）
    
*   `select * from table_name where a like '%As%'`（全表查询）
    

### 4\. 匹配范围值

例如：

*   `select * from table_name where a > 1 and a < 3`：一个列进行范围查询，前缀匹配，走索引查询。
    
*   `select * from table_name where a > 1 and a < 3 and b > 1`：多个列同时进行范围查找时。
    

*   只有对索引最左边的列进行范围查找才用到 B+ 树索引。因此，只有 `a` 列用到了索引，`b` 列无法使用索引，查询会基于 `1 < a < 3` 的范围查找记录后，继续逐条过滤。
    

### 5\. 精确匹配某一列并范围匹配另外一列

如果左边的列是精确查找，右边的列可以进行范围查找。例如：

*   `select * from table_name where a = 1 and b > 3`
    

在这种查询中，`a = 1` 的情况下，`b` 字段是有序的，**可以进行范围查找**，联合索引会加速查询。

### 6\. 排序

order by的子句后面的顺序也必须按照索引列的顺序给出，比如：

*   `select * from table_name order by a,b,c limit 10`：**使用索引**。因为 B+ 树索引本身就是按照顺序排序的，所以可以直接从索引中提取数据，然后进行回表操作取出该索引中不包含的列。
    
*   `select * from table_name order by b,c,a limit 10`：这种查询没有按照索引列的顺序进行排序，所以**无法使用索引**。
    
*   `select * from table_name order by a limit 10` 和 `select * from table_name order by a,b limit 10;`：只用到了**部分索引**。
    
*   `select * from table_name where a = 1 order by b,c limit 10`： 会使用联合索引。联合索引左边列为常量，后面的列排序可以用到索引。
    

* * *

总结
--

*   **联合索引** 是**通过多列的值来构建 B+ 树**，而数据库通过 **最左匹配原则** 来利用这些索引。
    
*   查询时要注意**查询条件的顺序**和是否符合最左匹配原则，以便有效利用索引。
    
*   对于范围查询，只有最左侧的字段可以进行范围查询，后续字段则会失去索引效用。
    

  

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