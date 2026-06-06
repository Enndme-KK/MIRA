     全源最短路径问题——Floyd算法 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

全源最短路径问题——Floyd算法
=================

原创 李歘歘 编程Cookbook 2020-02-14 16:21 undefined

> 原文地址: [https://mp.weixin.qq.com/s/mymafMeUKRii5nasrRogwg](https://mp.weixin.qq.com/s/mymafMeUKRii5nasrRogwg)

![](https://mmbiz.qpic.cn/mmbiz_gif/Ljib4So7yuWiaLUW71zAt3W8OrBaFPVTJ0tJghIRcyvf6xX2vwwupOC6IkicLnMfEiaGrBKD9cPmuib4v5kvreJUtZw/640?wx_fmt=gif)

点击上方蓝字关注我们！  

> 声明：以下内容参考自《算法笔记》，内容全面，篇幅较大，建议收藏。

最短路径是图论中一个很经典的问题：给定图G(V,E)，求一条从起点到终点的路径，使得这条路径上经过的所有边的边权之和最小。  

对任意给出的图G(V,E)和起点S、终点T，如何求从S到T的最短路径。解决最短路径问题的常用算法有Dijkstra算法、Bellman-Ford算法、SPEA算法和Floyd算法。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplM1m4nRpMJ3Kckwcz7bcDhDoADMOrjJibO4yiamVt4dYu5PDABsmC7icreycpdkTgX809vw41m7nSaA/640?wx_fmt=png)

Floyd算法（读者可以将其读作“弗洛伊德算法”）用来解决**全源最短路问题**，即**对给定的图G(V,E)，求任意两点u,v之间的最短路径长度，时间复杂度是O(n^3)**。由于n^3的复杂度决定了顶点数n的限制约在200以内，因此使用邻接矩阵来实现Floyd算法是非常合适且方便的。

Floyd算法基于这样一个事实：如果存在顶点k，使得以k作为中介点时顶点i和顶点j的当前最短距离缩短，则使用顶点k作为顶点i和顶点j的中介点,，即当 dis\[i\]\[k\] + dis\[k\]\[j\]< dis\[i\]\[j\]时，令dis\[i\]\[j\]= dis\[i\]\[k\] + dis\[k\]\[j\]（其中dis\[i\]\[j\]表示从顶点i到顶点j的最短距离），基于这样的事实，Floyd算法的流程如下：

    枚举顶点k(k属于1~n)

  

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplM1m4nRpMJ3Kckwcz7bcDhCKiaictpDPeQkkgCXQyODc5MvugHxDAIO5ahIA1plT4fZLo00PWBd3Kw/640?wx_fmt=png)

可以看到，Floyd算法的思想很简单，由此可以写出以下代码：

    #include<cstdio>

  

输入：

    6 8

  

运行结果：![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplM1m4nRpMJ3Kckwcz7bcDhG0ANiarsOOicBGia63kJxcsEpKesuF7cBDic78Y3ZXibtYZBanSLEy2C5GA/640?wx_fmt=png)

对 Floyd算法来说，需要注意的是：不能将最外层的k循环放到内层（即产生i->j->k的三重循环），这会导致最后结果出错。理由是：如果当较后访问的dis\[u\]\[v\]了优化之后，前面访问的dis\[i\]\[j\]会因为已经被访问而无法获得进一步优化。这里i、j先于u、v进行访问。

  
以上就是Floyd的全部内容。

  

「往  •  期  •  精  •  选」

  

[大学三年，我这样学——小白的自述](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484043&idx=1&sn=ea56fa9c247083705f603c6c780f0e7f&chksm=9ff0265aa887af4c1fc995c6eb3a4c740f94f72ede03bd5f60df5eecc07aa690d9e14e0b4870&scene=21#wechat_redirect)

[大学三年来，学开发我用它们。](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484035&idx=1&sn=69feacbbc396d0d9f8c6bfdf98417d2d&chksm=9ff02652a887af4438a3e1f29b470902efcb665987d5f7d03fb5b2d3623c492fdee9aea3eb01&scene=21#wechat_redirect)

[解读项目开发全过程（李歘歘个人博客系统）](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484088&idx=1&sn=9fa47565b60d9627d567e34bdba24005&chksm=9ff02669a887af7f01e09d0716f6cbab056035173c383378ca0dd286ab937342902b3976b4b1&scene=21#wechat_redirect)  

[大学期间，技术和算法的抉择](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484057&idx=1&sn=e709782d7973c4a355b2367dfa372935&chksm=9ff02648a887af5e2a8eeeb30cb2a18886b8ffa346f1b6bd60c8d616d29cbd6bd9987fc616a9&scene=21#wechat_redirect)  

[技术分享的优势——写文章半年的收获](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484163&idx=1&sn=d44dc18e4be4cbdbfdc5d5fa282ff92c&chksm=9ff027d2a887aec49fa04ccb34c07721f31c51ee4e9c1d8d3b20ff6ce8ba28c0d37e3a8a12ca&scene=21#wechat_redirect)  

[考研VS就业——选一条适合自己的路](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484171&idx=1&sn=d1cfa44176e95f963e335e67248ea8bd&chksm=9ff027daa887aecc9cd916fb5f89e4246f79cf61775c2100bc636c3f4f9cf91e36a78d624853&scene=21#wechat_redirect)  

[这些经典排序，你必须掌握](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484246&idx=1&sn=3431bdcd33ac9d8bfe99f145e7aeaef5&chksm=9ff02787a887ae912d303d7e4fb6d6e17aa860ffc7623b0c3d8f2e2563513c724f8c5c3caa0a&scene=21#wechat_redirect)  
[最简单的网络爬虫和数据模拟](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484229&idx=1&sn=ba7df1ecffac997e1e3283c7a94051e9&chksm=9ff02794a887ae82a26b68464eacfddfecfe4c73f2b3cfae1458464c83265f6903489e3140b4&scene=21#wechat_redirect)  

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapn9NkWvD6RUtk5LuUH3j7icGib1e9kQE7Rc1QBxbs4RkGjdsCnYib8K9UqrgCVaY78NYwO2Lev1wiaBKw/640?wx_fmt=png)

  

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplib6yNicga8jDnzgYiaeRbbtBhc7GicpPlAugkLBSjXNQjLIibQTMicwnsE2DHfnhuIWDnEEqDSnwNZtcA/640?wx_fmt=png)

在看点这里

![](https://mmbiz.qpic.cn/mmbiz_gif/BcFGiaibWRaplib6yNicga8jDnzgYiaeRbbtBQbmdkbiaZHLrgzzA6pfypEBsV4w59f5Xj14MXIXSJh4YdibVtGA2nP6w/640?wx_fmt=gif)

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言