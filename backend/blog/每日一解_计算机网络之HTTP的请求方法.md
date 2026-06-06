     每日一解｜计算机网络之HTTP的请求方法 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

每日一解｜计算机网络之HTTP的请求方法
====================

原创 李歘歘 编程Cookbook 2025-08-08 10:00 安徽

> 原文地址: [https://mp.weixin.qq.com/s/lnB7M7YNaz5uIpsd8DoLTw](https://mp.weixin.qq.com/s/lnB7M7YNaz5uIpsd8DoLTw)

> 大家好，这里是编程Cookbook。本文详细介绍计算机网络中的HTTP的请求方法。

* * *

> **目录**
> 
> *   HTTP 常见方法及作用
>     
> *   GET 和 POST 的区别
>     
> *   PUT 和 POST 的区别
>     
> *   PUT 和 PATCH 的区别
>     
> *   GET 请求中 URL 编码的意义
>     
> *   URI、URL和URN的区别
>     

HTTP请求方法
========

### HTTP 常见方法及作用

方法

作用

使用场景

**GET**

获取资源

请求页面、查询数据（如搜索）。

**POST**

提交数据

提交表单、上传文件、创建资源。

**PUT**

更新或创建资源（全量更新）

更新或创建指定资源（如更新用户信息）。

**PATCH**

部分更新资源

更新资源的某一部分（如修改用户邮箱）。

**DELETE**

删除资源

删除指定资源（如删除用户）。

**HEAD**

获取资源的元信息（不返回主体）

检查资源是否存在或是否被修改。

**OPTIONS**

获取服务器支持的 HTTP 方法

检查服务器支持的请求方法。

**TRACE**

回显客户端的请求（用于调试）

调试或诊断网络问题。

**CONNECT**

建立隧道（用于 HTTPS 代理）

通过代理建立安全连接。

* * *

### GET 和 POST 的区别

*   **GET**：
    

*   **作用**：**请求获取资源，不修改服务器数据**。
    
*   **参数传递方式**：URL。
    
*   **幂等性**：GET请求是**幂等的**，意味着多次相同请求返回结果相同。
    
*   **缓存**：可以被缓存。
    
*   **数据大小**：数据大小有限，通常受浏览器或服务器对URL长度的限制。
    

*   **POST**：
    

*   **作用**：用于**提交数据到服务器**，通常用于创建或更新资源。
    
*   **参数传递方式**：请求体。
    
*   **幂等性**：POST请求**不是幂等的**，意味着多次提交可能会产生不同的结果。
    
*   **缓存**：不应被缓存。
    
*   **数据大小**：数据量**没有明确限制**，适用于较大数据提交。
    

**总结如下：**

特性

GET

POST

**`数据位置`**

数据附加在 URL 中（查询参数）。

数据放在请求体中。

**`数据大小`**

受 URL 长度限制（通常 2048 字符）。

无限制（受服务器配置限制）。

**`安全性`**

数据暴露在 URL 中，不安全。

数据在请求体中，相对安全。

**缓存**

可被缓存。

默认不可缓存。

**`幂等性`**

幂等（多次请求结果相同）。

非幂等（多次请求可能产生不同结果）。

**使用场景**

`获取数据`

（如搜索、查看页面）。

`提交数据`

（如登录、上传文件）。

* * *

### PUT 和 POST 的区别

PUT和POST都是**给服务器发送新增资源**，但他们的作用不同：

*   **POST**：
    

*   **用途**：用于提交数据，通常用于**创建新资源**。服务器根据请求体中的数据创建新资源，**并返回资源的URL或ID**。
    
*   **幂等性**：POST请求**不是幂等的**，可能产生不同的结果，如多次提交同一表单会创建多个资源。
    
*   **场景**：表单提交、上传文件等。
    

*   **PUT**：
    

*   **用途**：用于**更新现有资源**，或**如果资源不存在，则创建资源**。PUT请求会**完全替换目标资源**，必须**提供完整的资源信息**。
    
*   **幂等性**：PUT请求是**幂等的**，意味着多次相同请求会返回相同结果（同样的资源会被更新为相同的状态）。
    
*   **场景**：更新资源（如更新用户信息、文章内容等）。
    

**总结如下：**

特性

PUT

POST

**作用**

`更新或创建指定资源`

（全量更新）。

`创建`

新资源或提交数据。

**`幂等性`**

幂等（多次请求结果相同）。

非幂等（多次请求可能产生不同结果）。

**URI**

URI 指向具体资源（如 `/users/1`）。

URI 指向资源集合（如 `/users`）。

**使用场景**

**更新**

或**创建**指定资源（如更新用户信息）。

**创建**

新资源（如新增用户）。

* * *

### PUT 和 PATCH 的区别

PUT和PATCH都是给服务器发送修改资源，但他们的作用不同：

*   **PUT**：
    

*   **用途**：更新指定资源的所有内容（**全量更新**）。如果资源不存在，可能会创建该资源。
    
*   **请求体**：**提供资源的完整新版本**。
    
*   **幂等性**：PUT请求是**幂等**的，多个相同的请求会产生相同的结果。
    
*   **场景**：**完全替换现有资源**，如更新某个对象的全部字段。
    

*   **PATCH**：
    

*   **用途**：部分修改指定资源（**局部更新**）。只发送需要修改的数据，而不是整个资源。
    
*   **请求体**：提供需要更新的字段。
    
*   **幂等性**：PATCH请求**不一定是幂等的**，但**可以设计为幂等**。
    
*   **场景**：更新资源的某一部分，如修改用户的部分信息（如只修改邮箱地址）。
    

**总结如下：**

特性

PUT

PATCH

**作用**

`全量更新`

资源（替换整个资源）。

`部分更新`

资源（仅修改指定字段）。

**幂等性**

幂等（多次请求结果相同）。

非幂等（多次请求**可能**产生不同结果）。

**数据量**

需要发送**完整**资源数据。

仅需发送需要修改的**部分**数据。

**使用场景**

**更新整个资源**

（如替换用户信息）。

**更新部分资源**

（如修改用户邮箱）。

* * *

### GET 请求中 URL 编码的意义

*   **URL 编码**（也称为百分号编码）是将 URL 中的特殊字符转换为 `%` 后跟**两位十六进制数**的形式。
    
*   **意义**：
    

1.  **兼容性**：URL 中只能包含 ASCII 字符，**非 ASCII 字符**（如中文）和特殊字符（如空格、`&`、`=`）**需要通过 URL 编码进行转换**。
    
2.  **安全性**：防止 URL 中的特殊字符被误解为控制字符（如 `&` 被误解为参数分隔符）。
    
3.  **标准化**：确保 URL 的唯一性和一致性。
    

*   **示例**：
    

*   空格编码为 `%20`。
    
*   中文字符 `你` 编码为 `%E4%BD%A0`。
    

* * *

### URI、URL和URN的区别

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmr5nJdYOfOWTUa312y9b2n1W2xGNdC3H6S6pC0LB6LNticBicKibG3dVQ3jbgU11Boiaqu6NqJvBJ58g/640?wx_fmt=png&from=appmsg)

*   **URI** 本身只是提供了对资源的标识，是一个总的概念，包含 URL 和 URN。
    
*   **URL** 是带有定位信息的 URI，**指定如何访问资源**。
    
*   **URN** 提供一个资源的唯一名称，但不关心资源的访问路径或位置。
    

**三者区别如下：**

特性

**URI**

**URL**

**URN**

**定义**

**统一资源标识符**

，包含资源的标识，可以是 URL 或 URN。

**统一资源定位符**

，指定如何定位和访问资源。

**统一资源名称**

，只提供资源的标识，不涉及定位。

**包含访问路径**

可能包含，也可能不包含。

总是包含定位信息，如协议、主机和路径。

不包含定位信息，只包含资源的名称。

**示例**

`http://www.example.com`

 

或 `urn:isbn:0451450523`

`https://www.example.com/index.html`

`urn:isbn:0451450523`

**主要用途**

标识资源，无论是否涉及位置或访问方法。

标识并定位资源，通常包含访问路径。

唯一标识资源，常用于不依赖于位置的标识。

  

完整版Cookbook

目前《**计算机网络Cookbook**》已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZ0qadWkMmy4ZfZDkQF1TtVmLqnaJ261iblulm1urVt4qGFC8HQ9USxLQ/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3972105647054798849&subscene=0&scenenote=https%3A%2F%2Fmp.weixin.qq.com%2Fs%3F__biz%3DMzA4Mzc2ODc2Ng%3D%3D%26mid%3D2247485421%26idx%3D1%26sn%3D267c15faff0411888333239cd291bdf7%26chksm%3D9ee0f862243f8e9eedbacfc5eb579c2a6e395ba5d12718333edfcd6d715274662f43964a2511%26scene%3D0%26xtrack%3D1%26key%3Ddaf9bdc5abc4e8d031669e4b31ad03bd0a7f85f6d20be04bf15348ab596d84fbdbb706c98a946ad38ff311172496c5ae0d0531a127036b1a8f512e4810b3098bc64e63dda6dd815bc64b90ee3a0833576126ce9daed7338358e30de14e7969144807abc03f0e99d6ee0954e2c3ad502bab1c97d39fcdbd1ad1df7980f44bd44c%26ascene%3D15%26uin%3DMTI3Nzg3ODg3MQ%253D%253D%26devicetype%3DiMac%2BMac14%252C9%2BOSX%2BOSX%2B13.2.1%2Bbuild\(22D68\)%26version%3D13080215%26nettype%3DWIFI%26lang%3Dzh_CN%26session_us%3Dgh_c0ff303a35ed%26countrycode%3DBS%26fontScale%3D100%26exportkey%3Dn_ChQIAhIQt1dM2ihFkEuCCMQ%252FjktHxhKQAgIE97dBBAEAAAAAAHIWMWwxOt8AAAAOpnltbLcz9gKNyK89dVj0dRkMjH9qU6WPPx%252Bb4DJK5it%252FUJHUyCfrLVw%252Bns6nxwkXSMrAK%252FhSRI5sePAkn%252FGPf%252Bf9KQvdqCH3tdI2jEGojvCG9M02%252Bk2XkA8DQAYI%252B2aXTBegDXEU1SBJSZohAQ4JZUjGhV3bv2harb09%252BUc4RRvgmX4agT7VU76p2UExOgzE2ffbxrnZX9wzzypczcgt48sGlXt83jwbP8SXkR3nGzU3rZwDIVxmYs1M9FUD7Un8Ivb898JEEuxvqClmwGpjLFjmy4s3Dt22wVY8r2MTDXCiWwc80oOmQuSsABMIAEN%252BXVu8UiC6XW6s%26acctmode%3D0%26pass_ticket%3DSMWcH0UcP3qj3%252BPtVz3tmk4JrwibxgZW6QJtllCatjtgDzt2erRTWK1vVRlY1Q2F%26wx_header%3D0%26fasttmpl_type%3D0%26fasttmpl_fullversion%3D7724756-zh_CN-zip%26fasttmpl_flag%3D1&nolastread=1&scene=21#wechat_redirect)

[](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3972105647054798849&subscene=0&scenenote=https%3A%2F%2Fmp.weixin.qq.com%2Fs%3F__biz%3DMzA4Mzc2ODc2Ng%3D%3D%26mid%3D2247485421%26idx%3D1%26sn%3D267c15faff0411888333239cd291bdf7%26chksm%3D9ee0f862243f8e9eedbacfc5eb579c2a6e395ba5d12718333edfcd6d715274662f43964a2511%26scene%3D0%26xtrack%3D1%26key%3Ddaf9bdc5abc4e8d031669e4b31ad03bd0a7f85f6d20be04bf15348ab596d84fbdbb706c98a946ad38ff311172496c5ae0d0531a127036b1a8f512e4810b3098bc64e63dda6dd815bc64b90ee3a0833576126ce9daed7338358e30de14e7969144807abc03f0e99d6ee0954e2c3ad502bab1c97d39fcdbd1ad1df7980f44bd44c%26ascene%3D15%26uin%3DMTI3Nzg3ODg3MQ%253D%253D%26devicetype%3DiMac%2BMac14%252C9%2BOSX%2BOSX%2B13.2.1%2Bbuild\(22D68\)%26version%3D13080215%26nettype%3DWIFI%26lang%3Dzh_CN%26session_us%3Dgh_c0ff303a35ed%26countrycode%3DBS%26fontScale%3D100%26exportkey%3Dn_ChQIAhIQt1dM2ihFkEuCCMQ%252FjktHxhKQAgIE97dBBAEAAAAAAHIWMWwxOt8AAAAOpnltbLcz9gKNyK89dVj0dRkMjH9qU6WPPx%252Bb4DJK5it%252FUJHUyCfrLVw%252Bns6nxwkXSMrAK%252FhSRI5sePAkn%252FGPf%252Bf9KQvdqCH3tdI2jEGojvCG9M02%252Bk2XkA8DQAYI%252B2aXTBegDXEU1SBJSZohAQ4JZUjGhV3bv2harb09%252BUc4RRvgmX4agT7VU76p2UExOgzE2ffbxrnZX9wzzypczcgt48sGlXt83jwbP8SXkR3nGzU3rZwDIVxmYs1M9FUD7Un8Ivb898JEEuxvqClmwGpjLFjmy4s3Dt22wVY8r2MTDXCiWwc80oOmQuSsABMIAEN%252BXVu8UiC6XW6s%26acctmode%3D0%26pass_ticket%3DSMWcH0UcP3qj3%252BPtVz3tmk4JrwibxgZW6QJtllCatjtgDzt2erRTWK1vVRlY1Q2F%26wx_header%3D0%26fasttmpl_type%3D0%26fasttmpl_fullversion%3D7724756-zh_CN-zip%26fasttmpl_flag%3D1&nolastread=1&scene=21#wechat_redirect)

交流群

![图片](https://mmbiz.qpic.cn/mmbiz_jpg/BcFGiaibWRapmmNr0tHKjFE9BiaWfeB6Q86iaE1ZEfNvkibUQ0erDKckgGqHVp0l0NfZjWu0AM8WwJvyLabbVrLe4Jg/640?wx_fmt=other&from=appmsg&watermark=1&wxfrom=5&wx_lazy=1&randomid=yi9sdxnv&tp=webp)

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言