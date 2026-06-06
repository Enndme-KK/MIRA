     最小生成树——prim算法 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

最小生成树——prim算法
=============

原创 李歘歘 编程Cookbook 2020-02-15 19:31 undefined

> 原文地址: [https://mp.weixin.qq.com/s/OI\_LZIX\_PuO52of9uhDTug](https://mp.weixin.qq.com/s/OI_LZIX_PuO52of9uhDTug)

![](https://mmbiz.qpic.cn/mmbiz_gif/Ljib4So7yuWiaLUW71zAt3W8OrBaFPVTJ0tJghIRcyvf6xX2vwwupOC6IkicLnMfEiaGrBKD9cPmuib4v5kvreJUtZw/640?wx_fmt=gif)

点击上方蓝字关注我们！  

> 声明：以下内容参考自《算法笔记》，内容全面，篇幅较大，建议收藏。

最小生成树(Minimum Spanning Tree,MST)是在一个给定的**无向图**G(V,E)中求一棵树T，使得**这棵树拥有图G中的所有顶点，且所有边都是来自图G中的边，并且满足整棵树的边权之和最小**。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapnXf2riagaibe6ajAyGmXPQAicJWfzV7WcJZ7yo8dND3Lxs0A3Oa2VpVMHeGL7CibE7s7ibVicGpDjkkXKQ/640?wx_fmt=png)

下图给出了一个图G及其最小生成树T，其中较粗的线即为最小生成树的边。可以看到，边AB、BC、BD包含了图G的所有顶点，且由它们生成的树的边权之和为6，是所有生成树中权值最小的。  

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapnXf2riagaibe6ajAyGmXPQAicfDePpmPlB5iaFScrj0VmuIqk1TPcb3f0Yv4YIfNnKLqofhl1gqbn2Jw/640?wx_fmt=png)

  

 最小生成树有3个性质需要掌握：

①最小生成树是树，因此其边数等于顶点数减1，且树内一定不会有环。

②对给定的图G(V,E)，其最小生成树可以不唯一，但其边权之和一定是唯一的。

③由于最小生成树是在无向图上生成的，因此其根结点可以是这棵树上的任意一个结点。于是,，如果题目中涉及最小生成树本身的输出，为了让最小生成树唯一，一般都会直接给出根结点，读者只需以给出的结点作为根结点来求解最小生成树即可。

求解最小生成树一般有两种算法，即**prim**算法与**kruskal**算法。这两个算法都是采用了**贪心法**的思想，只是贪心的策略不太一样。

prim算法（读者可以将其读作“普里姆算法”）用来解决最小生成树问题，其基本思想是对图G(V,E)设置集合S，存放已被访问的顶点，然后每次从集合V-S中选择与集合S的最短距离最小的一个顶点（记为u），访问并加入集合S。之后，令顶点u为中介点，优化所有从u能到达的顶点v与集合S之间的最短距离。这样的操作执行n次（n为顶点个数），直到集合S已包含所有顶点。可以发现，prim算法的思想与最短路径中Dijkstra算法的思想几乎完全相同，只是在涉及最短距离时使用了集合S代替 Dijkstra算法中的起点s。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapnXf2riagaibe6ajAyGmXPQAicM1SUkXYYoRYibWDPzT2N08zJ7Mhrwr6emU7XU5xtlCBhbQt26YPc7Kw/640?wx_fmt=png)

  

①将地图上的所有边都抹去，只有当访问一个顶点后オ把这个顶点顶点连接的边显现（这点和Dijkstra算法中相同）。

②将已访问的顶点置于ー个巨型防护罩中。可以沿着这个防护罩连接的边去访问未到达的顶点

③在地图中的顶点V(0≤i≤5)上记录顶点V与巨型防护罩之间的最短距离（即V与每个访问的顶点之间距离的最小值）。由于在①把所有边都抹去了，因此在初始状态下只在顶点V0上标记0，而其他顶点都标记无穷大（记为INF）。为了方便叙述，在下文中某几处出现的最短距离都是指从顶点V与当前巨型防护罩之间的最短距离。

下面是行动策略：

①由于要访问六个顶点，因此将②③步骤执行六次，每次访问一个顶点（如果是n个顶点，那么就执行n次）。

②每次都从还未访问的顶点中选择与当前巨型防护罩最近的顶点（记为Vk(0≤k≤5)），使用“爆裂模式”的能力恢复这条最近的边（并成为最小生成树中的一条边），前往访问。

③访问顶点Vk后，将Vk加入巨型防护罩中，开放地图上Vk连接的所有边，并査看以Vk作为巨型防护罩连接外界的接口的情况下，能否利用Vk刚开放的边使某些还未访问的顶点与巨型防护罩的最短距离变小。如果能，则将那个最短距离覆盖到地图对应的顶点上。

另外，为了得到最小生成树的边权之和，需要在访问顶点之前设置一个初值为0的变量sum，并在攻打过程中将加入最小生成树中的边的边权累加起来。

prim算法解决的是最小生成树问题，即在一个给定的无向图G(V,E)中求一棵生成树T，使得这棵树拥有图G中的所有顶点，且所有边都是来自图G中的边，并且满足整棵树的边权之和最小。prim算法的基本思想是对图G(V,E)设置集合S(即巨型防护罩)来存放已被访问的顶点，然后执行n次下面的两个步骤(n为顶点个数)。

①每次从集合V-S(即未访问的顶点)中选择与集合S(巨型防护罩)最近的一个顶点(记为u)，访问u并将其加入集合S(加入巨型防护罩)，同时把这条离集合S最近的边加入最小生成树中。

②令顶点u作为集合S与集合V-S连接的接口（即把当前访问的顶点作为巨型防护罩与外界的接口），优化从u能到达的未访问顶点v与集合S(巨型防护罩)的最短距离。

prim算法的具体实现：

prim算法需要实现两个关键的概念，即集合S的实现、顶点V(0≤i≤n-1)与集合S(巨型防护罩)的最短距离。

①集合S的实现方法和Dijkstra中相同，即使用一个bool型数组vis\[\]表示顶点是否已被访问。其中vis\[i\]=true表示顶点V\[i\]已被访问，vis\[i\]= false则表示顶点V未被访问。

②不妨令int型数组d\[\]来存放顶点Vi(0≤i≤n-1)与集合S（巨型防护罩）的最短距离。初始时除了起点s的d\[s\]赋为0，其余顶点都赋为一个很大的数来表示INF，即不可达。

可以发现，prim算法与Dijkstra算法使用的思想几乎完全相同，只有在数组的含义上有所区别。其中，Dijkstra算法的数组d\[\]含义为起点s到达顶点伍的最短距离，而prim算法的数组d\[\]含义为顶点Vi与集合S的最短距离，两者的区别仅在于最短距离是顶点i针对“起点s”还是“集合S”。另外，对最小生成树问题而言，如果仅是求最小边权之和，那么在prim算法中就可以随意指定一个顶点为初始点，例如在下面的代码中将默认使用0号顶点为初始点。

根据上面的描述，可以得到下面的伪代码（注意与prim算法基本思想进行联系）：

    //G为图， 一般设置为 全局变量；数组d为顶点与集合S的最短距离

  

  

和Dijkstra算法的伪代码进行比较后发现，Dijkstra算法和prim算法只有优化d\[v\]的部分不同，而其他语句都是相同的。这再次说明：Dijkstra算法和prim算法实际上是相同的思路，只不过是数组的含义不同罢了。在了解了上面这点之后，读者可以参照 Dijkstra算法的写法很容易地写出prim算法的代码，而在此之前，需要先定义MAXV为最大顶点数、INF为一个很大的数字：

    const int MAXV = 100;  //MAXV为最大顶点数

    

  

下面给出分别使用邻接矩阵和邻接表的prim算法代码。

（1）邻接矩阵版

    int n,G[MAXV][MAXV];  //n为顶点数，MAXV为最大顶点数

  

（2）邻接表版

    vector<Node> Adj[MAXV];    //图 G，Adj[u]存放从顶点u出发可以到达的所有顶点

  

  

和Dijkstra算法一样，使用这种写法的复杂度是O(V^2)，其中邻接表实现的prim算法可以通过**堆优化**使时间复杂度降为 O(VlogV+E)。另外，O(V^2)的复杂度也说明，尽量在**图的顶点数目较少而边数较多的情况下（即稠密图上）使用prim算法**。

下面是本节讲解的图例题代码：

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapnXf2riagaibe6ajAyGmXPQAicM1SUkXYYoRYibWDPzT2N08zJ7Mhrwr6emU7XU5xtlCBhbQt26YPc7Kw/640?wx_fmt=png)

  

    #include<cstdio>

输入数据：  

    6 10

输出结果：

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapnXf2riagaibe6ajAyGmXPQAicTlYJ9NxuzZ9MH9jsfHezhoo2TYRL47pYcPvS3zDnatwf44F0hR7TSQ/640?wx_fmt=png)

  

  

以上就是prim算法的全部内容。

  

「往  •  期  •  精  •  选」

      

[程序员自学攻略——分享珍藏多年的学习网站](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484347&idx=1&sn=e5159ea0cc08d47490698aa4de0ce744&chksm=9ff0276aa887ae7c0b9e06909508cd0249f51ac69274c246dfc8038ce36ac3b0dce7601bfe53&scene=21#wechat_redirect)

[在B站，我看到了不同的技术人生](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484292&idx=1&sn=02789a3ced56e7ffc3fa25b48890ea17&chksm=9ff02755a887ae432223419348661f4728d4b5195bd2b70673871d179a70ea2e25098888dbe9&scene=21#wechat_redirect)

[原谅我，是我不配！！！](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484259&idx=1&sn=a7967cca817d0aa02fb9bb779bdbeb86&chksm=9ff027b2a887aea4f11adaf7297cd457122871ec08fd56087556dfdf8c78b7a13878ade76a9b&scene=21#wechat_redirect)  

[技术分享的优势——写文章半年的收获](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484163&idx=1&sn=d44dc18e4be4cbdbfdc5d5fa282ff92c&chksm=9ff027d2a887aec49fa04ccb34c07721f31c51ee4e9c1d8d3b20ff6ce8ba28c0d37e3a8a12ca&scene=21#wechat_redirect)  

[考研VS就业——选一条适合自己的路](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484171&idx=1&sn=d1cfa44176e95f963e335e67248ea8bd&chksm=9ff027daa887aecc9cd916fb5f89e4246f79cf61775c2100bc636c3f4f9cf91e36a78d624853&scene=21#wechat_redirect)  

[这些经典排序，你必须掌握](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484246&idx=1&sn=3431bdcd33ac9d8bfe99f145e7aeaef5&chksm=9ff02787a887ae912d303d7e4fb6d6e17aa860ffc7623b0c3d8f2e2563513c724f8c5c3caa0a&scene=21#wechat_redirect)  
[最短路径——Dijkstra算法这一篇就够了](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484391&idx=1&sn=72fa6bed5524986a601237f3caffadc8&chksm=9ff02736a887ae203344e4484b1997a4408214d97d5e449f7b054798158385e2a4e3f495b3ca&scene=21#wechat_redirect)

[全源最短路径问题——Floyd算法](http://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247484401&idx=2&sn=35163945960937c83b5a7e71162228fe&chksm=9ff02720a887ae369e20c67ce6ad1e00d2490dfcc4d8f2cc94babc001b33d28df46e7f52282c&scene=21#wechat_redirect)  

  

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapn9NkWvD6RUtk5LuUH3j7icGib1e9kQE7Rc1QBxbs4RkGjdsCnYib8K9UqrgCVaY78NYwO2Lev1wiaBKw/640?wx_fmt=png)

  

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplib6yNicga8jDnzgYiaeRbbtBhc7GicpPlAugkLBSjXNQjLIibQTMicwnsE2DHfnhuIWDnEEqDSnwNZtcA/640?wx_fmt=png)

在看点这里

![](https://mmbiz.qpic.cn/mmbiz_gif/BcFGiaibWRaplib6yNicga8jDnzgYiaeRbbtBQbmdkbiaZHLrgzzA6pfypEBsV4w59f5Xj14MXIXSJh4YdibVtGA2nP6w/640?wx_fmt=gif)

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言