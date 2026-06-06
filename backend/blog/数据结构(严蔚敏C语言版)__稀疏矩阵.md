     数据结构(严蔚敏C语言版)——稀疏矩阵 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

数据结构(严蔚敏C语言版)——稀疏矩阵
===================

原创 兔子先森&李歘歘 编程Cookbook 2020-03-19 10:00 undefined

> 原文地址: [https://mp.weixin.qq.com/s/LToHUVh8F1seff-8CspFyw](https://mp.weixin.qq.com/s/LToHUVh8F1seff-8CspFyw)

![](https://mmbiz.qpic.cn/mmbiz_gif/Ljib4So7yuWiaLUW71zAt3W8OrBaFPVTJ0tJghIRcyvf6xX2vwwupOC6IkicLnMfEiaGrBKD9cPmuib4v5kvreJUtZw/640?wx_fmt=gif)

点击上方蓝字关注我！

> 如果有错误或者理解不到位的地方还请各位指正！
> 
> 数据结构的相关问题，可以参考笔者写的系列数据结构文章，或者加我交流！
> 
> ![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapn9NkWvD6RUtk5LuUH3j7icGib1e9kQE7Rc1QBxbs4RkGjdsCnYib8K9UqrgCVaY78NYwO2Lev1wiaBKw/640?wx_fmt=png)

> 声明：以下内容是对清华大学出版社出版，由严蔚敏和吴伟民编著的图书《数据结构》(C语言版)的代码实现。  
> 图书PDF版本可移步公众号【李歘歘】回复电子书领取。

《数据结构》（C语言版）是各大高校计算机有关专业的指定教材，还是计算机考研的统考专业课数据结构指定的参考书籍，数据结构作为408专业课的重中之重，值得大家重视。

上次说到了数组，今天我们来说一下稀疏矩阵，在矩阵的压缩存储中，将矩阵分为了特殊矩阵和稀疏矩阵。  

在特殊矩阵（对称矩阵、三角矩阵和对角矩阵等）中，非零元的分布都有一个明显的规律，从而我们都可以将其压缩存储到一维数组中，并找到每个非零元在一位数组中的对应关系。  

一般我们将非零元比零元少，且分布没有一定的规律的矩阵称之为稀疏矩阵，这类矩阵的压缩就要比特殊矩阵复杂，下面就是讨论这一矩阵的基本操作，当然，特殊矩阵的四则运算也可以参考下面的代码。  

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmzscKhr5MLHia7fjsfmov5GMYkuudmoCjXORK3Dlibs08wNsu3rFCHlBo6JR4GIBLpqmJwrk48vibnQ/640?wx_fmt=png)  

书中位置：P97-P103  

函数定义及说明：

    Status CreateSMatrix(TSMatrix &M)  //创建稀疏矩阵

程序代码：  

    #include<cstdio>

### ‍

运行过程需要两次输入，如下：

(1)（执行创造、普通转置、快速转置、复制、矩阵相加、矩阵相减、打印矩阵、销毁矩阵）输入以下内容：

    3 4 4

输出结果：

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmzscKhr5MLHia7fjsfmov5GnT446S7cPia9MMfcSJIlaS9nXQDVTpl4dZibtEdIyLmmOM06lcK8R5dA/640?wx_fmt=png)

(2)执行矩阵的相乘操作，输入以下内容（书中101页矩阵M和N）：

    3 4 4

运行结果：

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmzscKhr5MLHia7fjsfmov5GXxNMatdficGYMzuCX6jJNdQXlsXdHZLFY2h8SA9BEIBFcbLQ9PiaWfjQ/640?wx_fmt=png)

  

  

「往  •  期  •  精  •  选」

      

[数据结构(严蔚敏C语言版)——数组（顺序数组）](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484472&idx=1&sn=bc3ed3462112933193521a49c1d998b0&chksm=9ff020e9a887a9ffa93b7291d7f08dcebcbd4498a73c2a7bbad29df4ad6a91aa950230b0e068&scene=21#wechat_redirect)  

[数据结构(严蔚敏C语言版)——队列（循环队列）](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484467&idx=1&sn=6e73f938cd4bc146927459c57dac1192&chksm=9ff020e2a887a9f40ca8f6cde38b534bef83625084fa94ec6a831fe511ec9e7d0ba0f36aa78f&scene=21#wechat_redirect)  

[数据结构(严蔚敏C语言版)——队列（顺序队列）](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484462&idx=1&sn=2e9682eecd8410b526ca5f5614a5f59b&chksm=9ff020ffa887a9e9922af16a8719b4e57dd99cd56d06fc5dfe42fcd099d89dd3abe63ca264c9&scene=21#wechat_redirect)  

[数据结构(严蔚敏C语言版)——队列（链队列）](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484457&idx=1&sn=58e86f6186b20d4d7f27705d1564df59&chksm=9ff020f8a887a9ee51495888678e207ced070fdf02a6c671126e3946045b9e2df9e5687d9730&scene=21#wechat_redirect)  

[数据结构(严蔚敏C语言版)——栈（链栈）](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484451&idx=1&sn=f6339d5f3126eaadff45f7a787147ae2&chksm=9ff020f2a887a9e4d6bf9150b430c8dcee5ca2d6a4503502a4462eabef5997964d4b55521f20&scene=21#wechat_redirect)  

[数据结构(严蔚敏C语言版)——栈（顺序栈）](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484444&idx=1&sn=cdd1ac6e619f12664a8b3551b31a67ed&chksm=9ff020cda887a9db94d3c8b20ec251574da7fd349bf54ff89fb94dd38409cf1ad4d62ffd3fda&scene=21#wechat_redirect)  
[数据结构(严蔚敏C语言版)——线性表(静态链表)](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484439&idx=1&sn=2d1befbf7a4e1947ac242a13289f2b11&chksm=9ff020c6a887a9d02f9135c436ba057906f6649590793cd1f4bdeb74974c98e39d6203c5df93&scene=21#wechat_redirect)  

[数据结构(严蔚敏C语言版)——线性表(普通链表)](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484434&idx=1&sn=aaece3a53d17e8ad84ae3ed7ba7b446b&chksm=9ff020c3a887a9d5ac023534934fc9834e9848ae7fb52c0c03bc8ef2a52ba473777c5ed525ba&scene=21#wechat_redirect)  

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplib6yNicga8jDnzgYiaeRbbtBhc7GicpPlAugkLBSjXNQjLIibQTMicwnsE2DHfnhuIWDnEEqDSnwNZtcA/640?wx_fmt=png)

在看点这里

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言