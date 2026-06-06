     最短路径——Dijkstra算法这一篇就够了 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

最短路径——Dijkstra算法这一篇就够了
======================

原创 李歘歘 编程Cookbook 2020-02-13 17:43 undefined

> 原文地址: [https://mp.weixin.qq.com/s/5NGNkmwa8qdR3j0BPAI-8g](https://mp.weixin.qq.com/s/5NGNkmwa8qdR3j0BPAI-8g)

![](https://mmbiz.qpic.cn/mmbiz_gif/Ljib4So7yuWiaLUW71zAt3W8OrBaFPVTJ0tJghIRcyvf6xX2vwwupOC6IkicLnMfEiaGrBKD9cPmuib4v5kvreJUtZw/640?wx_fmt=gif)

点击上方蓝字关注我们！  

> 声明：以下内容参考自《算法笔记》，内容全面，篇幅较大，建议收藏。

最短路径是图论中一个很经典的问题：给定图G(V,E)，求一条从起点到终点的路径，使得这条路径上经过的所有边的边权之和最小。  

对任意给出的图G(V,E)和起点S、终点T，如何求从S到T的最短路径。解决最短路径问题的常用算法有Dijkstra算法、Bellman-Ford算法、SPEA算法和Floyd算法。  

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkAwpk2EAlJPZPNuP5xFwoa1QKzjnBApoLEBc1EBjkroaKqz26rTMiaLJTlwSSqnyaYQRPzPZPjTcw/640?wx_fmt=png)

Dijkstra算法（读者可以将其读作“迪杰斯特拉算法”）用来解决**单源最短路径问题**，即给定图G和起点s，通过算法得到S到达其他每个顶点的最短距离。Dijkstra的基本思想是对图G(V,B)设置集合S，存放已被访问的顶点，然后每次从集合V-S中选择与起点s的最短距离最小的一个顶点(记为u)，访问并加入集合S。之后，令顶点u为中介点，优化起点s与所有从u能到达的顶点v之间的最短距离。这样的操作执行n次（n为顶点个数），直到集合S已包含所有顶点。

单源最短路径：从起点V出发，每个顶点之间的路程尽可能短，即从起点到达其他所有顶点都必须是最短距离。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkAwpk2EAlJPZPNuP5xFwoaYErnrRNMJv9P1ZhMk90m3xY74icEZsZXWTs7OukGfn24RVAdiaN2RjkQ/640?wx_fmt=png)

①将地图上所有边都抹去，只有当到达这个顶点后才把从这个顶点出去的边显现（笔者插话：这个操作在实际编写代码时是自然成立、不需要人为控制的，但是在这单独提出来对理解Dijkstra操作的过程很有帮助）。

②在地图中的顶点V(0≤i≤5)上记录从起点V0到达该城市所需要的最短距离。由于在①中所有边都被抹去了，因此在初始状态下除了V0到达V0的距离是0之外，从V到达其他顶点的距离都是无穷大（记为INF）。为了方便叙述，在下文中某几处出现的最短距离都是指从起点V0到达顶点V的最短距离。

下面是行动策略：

①由于要攻占六个顶点，因此将步骤②③执行六次，每次攻占一个顶点（如果是n个顶点，那么就执行n次）。

②每次都**从还未攻占的城市中选择当前距离起点V0最近的城市**（即地图的顶点上记录的最短距离最小的未到达的顶点，记为Vk(0≤k≤5）。

③到达顶点Vk后，开放地图上从Vk出发的所有边，并査看以Vk为中介点的情况下，能否使从起点V0到达某些还未到达的顶点的最短距离变小。如果能，则将那个最短距离覆盖到对应的城市上（因为开放了从Vk出发的边，因此有了改善某些顶点最短距离的可能，且当前只有Vk能够优化这个最短距离）。

首先，Dijkstra算法解决的是单源最短路问题，即给定图G(V,E)和起点s（起点又称为源点），求从起点s到达其它顶点的最短距离。Dijkstra算法的策略是：设置集合S存放已被访问的顶点（即已到达的顶点），然后执行n次下面的两个步骤（n为顶点个数）。

①每次从集合V-S（即未到达的顶点）中选择与起点s的最短距离最小的一个顶点（记为u），访问并加入集合S（即令其已被访问）。

②之后，令顶点u为中介点，优化起点s与所有从u能到达的顶点v之间的最短距离。

Dijkstra算法的具体实现：由于Dijkstra算法的策略比较偏重于理论化，因此为了方便编写代码，需要想办法来实现策略中两个较为关键的东西，即集合S的实现、起点s到达顶点Vi(0≤i≤n-1)的最短距离的实现。

①集合S可以用一个bool型数组vis\[\]来实现，即当vis\[i\]=true时表示顶点Vi已被访问，当vis\[i\]=false时表示顶点Vi未被访问。

②令int型数组表示起点s到达顶点V的最短距离，初始时除了起点s的的d\[s\]赋为0，其余顶点都赋为一个很大的数（10^9）来表示INF，即不可达。

接下来看看实现Dijkstra算法的伪代码。其实很短，不难，希望读者能够结合上面好好理解一下这个伪代码，然后再往下看：

    //G为图，一般设成全局变量；数组d为源点到达各点的最短路径长度，s为起点

  

由于图可以使用邻接矩阵或者邻接表来实现，因此也就会有两种写法，但是这两种写法都是以上面的伪代码为基础的，区别主要集中在枚举从u出发能到达的顶点v上面：邻接矩阵需要枚举所有顶点来查看v是否可由u到达；邻接表则可以直接得到u能到达的顶点v。在写出具体函数之前，需要先定义MAXV为最大顶点数、INF为一个很大的数字：

    const int MAXV = 1000;  //最大顶点数

  

下面来看邻接矩阵和邻接表对Dijkstra算法的具体实现代码。

### (1)邻接矩阵版

适用于点数不大（例如V不超过1000）的情况，相对好写。代码如下：

    int n,G[MAXV][MAXV];  //n为顶点数，MAXV为最大顶点数

  

从复杂度来看，主要是外层循环O(V)（V就是顶点个数n）与内层循环(寻找最小的d\[u\]需要O(V)、枚举v需要O(V)）产生的，总复杂度为O(V\*(V+V))=O(V^2)。

### (2)邻接表版

    vector<Node> Adj[MAXV];    //图 G，Adj[u]存放从顶点u出发可以到达的所有顶点

  

从复杂度来看，主要是外层循环O(V)与内层循环（寻找最小的d\[u\]需要O(V)、枚举V需要O(adj\[u\].size)）产生的。又由于对整个程序来说，枚举v的次数总共为O(E)，因此总复杂度为O(V^2+E)。

可以注意到，上面的做法都是复杂度O(V)级别的，其中由于必须把每个顶点都标记为已访问，因此外层循环的O(V)时间是无法避免的，但是寻找最小d\[u\]的过程却可以不必达到O(V)的复杂度，而可以**使用堆优化来降低复杂度**。最简洁的写法是直接使用STL中的优先队列priority\_ queue，这样使用邻接表实现的Dijkstra算法的时间复杂度可以降为O(VlogV+E)。此外，Dijkstra算法只能应对所有边权都是非负数的情况，如果边权出现负数，那么 Dijkstra算法很可能会出错，这时最好使用SPFA算法。

下面以上面的例图为例编写代码，并最终输出从起点V0到达所有顶点（包括V0）的最短距离，程序代码如下：

    #include<cstdio>

  

输入数据：

    6 8 0

  

输出结果：

    0 1 5 3 4 6

  

有的读者会有疑问，如果题目给出的是无向边（即双同边）而不是有向边，又该如解决呢？这其实很容易，只需要**把无向边当成两条指向相反的有向边**即可。对邻接矩阵来说，一条u与v之间的无向边在输入时可以分别对G\[u\]\[v\]和G\[v\]\[u\]赋以相同的边权；而对邻接表来说，只需要在u的邻接表Adj\[u\]末尾添加上v，并在v的邻接表Adj\[v\]末尾添加上u即可。

之前一直在讲最短距离的求解，但是还没有讲到最短路径本身怎么求解。那么接下来学习一下最短路径的求法。在Dijkstra算法的伪代码部分，有这么一段：

    if(v未被访问&&以u为中介点使s到顶点v的最短距离d[v]更优){

  

这个地方提到的条件“以u为中介点可以使起点s到顶点v的最短距离d\[v\]更优”隐含了这样一层意思：使d\[v\]变得更小的方案是让u作为从s到v最短路径上v的前一个结点（即s→…→u→v）。这就给我们一个启发：不妨把这个信息记录下来。于是可以设置数组pre\[\]令pre\[v\]表示从起点s到顶点v的最短路径上v的前一个顶点（即前驱结点）的编号。这样当伪代码中的条件成立时，就可以将u赋给pre\[v\]，最终就能把最短路径上每一个顶点的前驱结点记录下来。而在伪代码部分只需要在if内增加一行：

    if(v未被访问&&以u为中介点使s到顶点v的最短距离d[v]更优){

  

具体实现中，以邻接矩阵为例：

    int n,G[MAXV][MAXV];  //n为顶点数，MAXV为最大顶点数

  

新增的只有3、8~9、27行。

到这一步，只是求出了最短路径上每个点的前驱，那么如何求整条路径呢？以下图这个很简单的路径来说明。从算法中已经可以得到了每个顶点的前驱：

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkAwpk2EAlJPZPNuP5xFwoaXX5DjbIX1AWteQYrDrqmUN6XrYJNJibSCZ81SEpibv7RibiapLCfQSJIfA/640?wx_fmt=png)

    pre[4] = 3;

  

那么，当想要知道从起点V1到达V4的最短路径，就需要先从pre\[4\]得到V4的前驱顶点是V3，然后从pre\[3\]得到V3的前驱顶点是V2，再从pre\[2\]得到V2的前驱顶点是V1。

这听起来有点像递归？没错，就是用递归不断利用pre\[\]的信息寻找前驱，直至到达起点V1后从递归深处开始输出。

这个递归写起来很简洁，读者可以好好体会一下：

    void DFS(int s, int v){    //s为起点编号，v为当前访问的顶点编号（从终点开始递归）

  

至此，Dijkstra算法的基本用法大家都应该已经掌握。但是题目肯定不会考得这么“裸”，更多时候会出现这样一种情况，即从起点到终点的最短距离最小的路径不止一条。例如上面的例子中如果把V0→V3的距离改为3，那么从V0→V3就会有两条最短路径，即V0→V1→V3与V0→V3，它们都可以达到最短路径3。

于是，碰到这种有两条及以上可以达到最短距离的路径，题目就会给出一个第二标尺（第一标尺是距离），要求在所有最短路径中选择第二标尺最优的一条路径。而第二标尺常见的是以下三种出题方法或其组合：

①给每条边再增加一个边权（比如说花费），然后要求在最短路径有多条时要求路径上的花费之和最小（如果边权是其他含义，也可以是最大）。

②给每个点增加一个点权（例如每个顶点能得到的权重），然后在最短路径有多条时要求路径上的点权之和最大（如果点权是其他含义的话也可以是最小）。

③直接问有多少条最短路径。

对这三种出题方法，都只需要增加一个数组来存放新增的边权或点权或最短路径条数，然后在Dijkstra算法中修改优化d的那个步骤即可，其他部分不需要改动。下面对这三种出题方法对代码的修改给出解释：

①新增边权。以新增的边权代表花费为例，用 cost\[u\]\[v\]表示u→v的花费（由题目输入），并增加一个数组c\[\]，令从起点s到达顶点u的最少花费为c\[u\]，初始化时只有c\[\]为0、其余c\[u\]均为INF。这样就可以在d\[u\]+G\[u\]\[v\]<d\[v\]（即可以使s到v的最短距离更优）时更新d\[v\]和c\[v\]，而当d\[u\]+G\[u\]\[v\]=d\[v\]（即最短距离相同）且c\[u\]+cost\[u\]\[v\]<c\[v\]（即可以使s到v的最少花费更优）时更新c\[v\]。代码如下：

    for(int v=0;v<n;v++){

  

②新增点权。以新增的点权代表顶点中能得到的权重为例，用 weight\[u\]表示城市u中的物资数目（由题目输入），并增加一个数组w\[\]，令从起点s到达顶点u可以收集到的最大物资为w\[u\]，初始化时只有w\[s\]为 weight\[s\]、其余w\[u\]均为0。这样就可以在d\[u\]+G\[u\]\[v\]<d\[v\]（即可以使s到v的最短距离dv更优）时更新d\[v\]和c\[v\]，而当d\[u\]+G\[u\]\[v\]=d\[v\]（即最短距离相同）且w\[u\]+weight\[v\]>w\[v\]（即可以使s到v的最大物资数目更优）时更新w\[v\]。代码如下：

    for(int v=0;v<n;v++){

  

③)求最短路径条数。只需要增加一个数组num\[\]，令从起点s到达顶点u的最短路径条数为num\[u\]，初始化时只有num\[u\]为1、其余num\[u\]均为0。这样就可以在d\[u\]+G\[u\]\[v\]<d\[v\]（即可以使s到v的最短距离d\[v\]更优）时更新d\[v\]，并让num\[v\]继承num\[u\]，而当d\[u\]+G\[u\]\[v\]=d\[v\]（即最短距离相同）时将 num\[u\]加到num\[v\]上。代码如下：

    for(int v=0;v<n;v++){

以上就是Dikjstra的全部内容。

  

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