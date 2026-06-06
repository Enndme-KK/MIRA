     Bellman--Ford算法和SPFA算法 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

Bellman--Ford算法和SPFA算法
======================

原创 李歘歘 编程Cookbook 2020-02-14 16:21 undefined

> 原文地址: [https://mp.weixin.qq.com/s/6C2YYt\_UonsNi\_rgQWySqg](https://mp.weixin.qq.com/s/6C2YYt_UonsNi_rgQWySqg)

![](https://mmbiz.qpic.cn/mmbiz_gif/Ljib4So7yuWiaLUW71zAt3W8OrBaFPVTJ0tJghIRcyvf6xX2vwwupOC6IkicLnMfEiaGrBKD9cPmuib4v5kvreJUtZw/640?wx_fmt=gif)

点击上方蓝字关注我们！  

> 声明：以下内容参考自《算法笔记》，内容全面，篇幅较大，建议收藏。  

最短路径是图论中一个很经典的问题：给定图G(V,E)，求一条从起点到终点的路径，使得这条路径上经过的所有边的边权之和最小。  

对任意给出的图G(V,E)和起点S、终点T，如何求从S到T的最短路径。解决最短路径问题的常用算法有Dijkstra算法、Bellman-Ford算法、SPEA算法和Floyd算法。  

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplM1m4nRpMJ3Kckwcz7bcDhBEwo0GZXNveLkiaw7Libzg5Jb9iaH3cowBhpY7IomVcC8S8FKnkav4ACw/640?wx_fmt=png)

Dijkstra算法可以很好地解决无负权图的最短路径问题，但如果出现了负权边，Dijkstra算法就会失效，例如下图中设置A为源点时，首先会将点B和点C的dist值变为-1和1，接着由于点B的dist值最小，因此用点B去更新其未访问的邻接点（虽然并没有）。在这之后点B标记为己访问，于是将无法被从点C出发的边CB更新，因此最后 dist\[B\]就是-1，但显然A到B的最短路径长度应当是A→C→B的4。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplM1m4nRpMJ3Kckwcz7bcDhuGiakb7z54r0Q9C9OWziaiaMKoNe29nm3c5zRJLtbTAZnku6c9ficAicIicA/640?wx_fmt=png)

为了更好地求解有负权边的最短路径问题，需要使用Bellman-Ford算法（简称BF算法）。和Dijkstra算法一样，Bellman-Ford算法可解决**单源最短路径问题**，但也能处理有负权边的情况。

Bellman-Ford算法的思路简洁直接，易于读者掌握。现在考虑环，也就是**从某个顶点出发、经过若干个不同的顶点之后可以回到该顶点的情况**。而根据环中边的边权之和的正负，可以将环分为零环、正环、负环（如下图所示，环A→B→C中的边权之和分别为零、正、负）。显然，图中的零环和正环不会影响最短路径的求解，因为零环和正环的存在不能使最短路径更短；而如果图中有负环，且从源点可以到达，那么就会影响最短路径的求解；但如果图中的负环无法从源点出发到达，则最短路径的求解不会受到影响。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplM1m4nRpMJ3Kckwcz7bcDhu3Y7NlQG5vrZxeiaPQyXretRiciaovdBXQYvBWsBW1CYbzSiccXD9fHwow/640?wx_fmt=png)

与Dijkstra算法相同，Bellman-Ford算法设置一个数组d\[\]，用来存放从源点到达各个顶点的最短距离。同时Bellman-Ford算法返回一个bool值：如果其中存在从源点可达的负环，那么函数将返回false；否则，函数将返回true，此时数组d\[\]中存放的值就是从源点到达各顶点的最短距离。

Bellman-Ford算法的主要思路如下面的伪代码所示。需要对图中的边进行V-1轮操作，每轮都遍历图中的所有边：对每条边u→v，如果以u为中介点可以使d\[v\]更小，即d\[u\]+length\[u->v\]<d\[v\]成立时，就用d\[u\]+length\[u->v\]更新d\[v\]。同时也可以看出，Bellman-Ford算法的时间复杂度是O(VE)，其中n是顶点个数，E是边数。

    for(int i=0;i<n-1;i++){    //执行n-1轮操作，其中n为顶点数

  

此时，如果图中没有从源点可达的负环，那么数组d\[\]中的所有值都应当已经达到最优。因此，如下面的伪代码所示，只需要再对所有边进行一轮操作，判断是否有某条边u→v仍然满足d\[u\]+length\[u->v\]<d\[v\]，如果有，则说明图中有从源点可达的负环，返回 false；否则，说明数组d\[\]中的所有值都已经达到最优，返回true。

    for(each edge u->v){  //对每条边进行判断

  

首先，如果最短路径存在，那么最短路径上的顶点个数肯定不会超过V个。于是，如果把源点s作为一棵树的根结点，把其他结点按照最短路径的结点顺序连接，就会生成一棵最短路径树。显然，在最短路径树中，**从源点S到达其余各顶点的路径就是原图中对应的最短路径，且原图和源点一旦确定，最短路径树也就确定了**。另外，由于最短路径上的顶点个数不超过个，因此**最短路径树的层数一定不超过V**。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplM1m4nRpMJ3Kckwcz7bcDhoLoIz9teD3UmBvlv6iaIEnS8KepLln4jrqsian4PEvTA0Q2TfAPcdWpg/640?wx_fmt=png)

由于初始状态下d\[s\]为0，因此在接下来的步骤中d\[s\]不会被改变(也就是说，最短路径树中第一层结点的d值被确定)。接着，,通过Bellman-Ford算法的第一轮操作之后，最短路径树中的第二层顶点的d值也会被确定下来；然后进行第二轮操作，于是第三层顶点的d值也被确定下来。这样计算直到最后一层顶点的d值确定。由于最短路径树的层数不超过V层，因此 Bellman-Ford算法的松弛操作不会超过V-1轮。证毕。由于 Bellman-Ford算法需要遍历所有边，显然使用邻接表会比较方便；如果使用邻接矩阵，则时间复杂度会上升到O(V^3)。因此下面的代码将使用邻接表作为举例：

    struct Node{

  

注意到，如果在某一轮操作时，发现所有边都没有被松弛，那么说明数组d\[\]中的所有值都已经达到最优，不需要再继续，提前退出即可，这样做可以稍微加快一点速度，代码留给读者实现。至于最短路径的求解方法、有多重标尺时的做法均与Dijkstra算法中介绍的相同。唯一要注意的是**统计最短路径条数的做法**：由于 Bellman-Ford算法期间会多次访问曾经访问过的顶点，如果单纯按照Dijkstra算法中介绍的num数组的写法，将会反复累计已经计算过的顶点。为了解决这个问题，需要设置记录前驱的数组 set<int> pre\[ MAXV\]，当遇到一条和已有最短路径长度相同的路径时，必须重新计算最短路径条数。

虽然Bellman-Ford算法的思路很简洁，但是O(VE)的时间复杂度确实很高，在很多情况下并不尽如人意。仔细思考后会发现，Bellman-Ford算法的每轮操作都需要操作所有边，显然这其中会有大量无意义的操作，严重影响了算法的性能。于是注意到，只有当某个顶点u的d\[u\]值改变时，从它出发的边的邻接点v的d\[v\]值才有可能被改变。由此可以进行一个**优化**：建立一个队列，每次将队首顶点u取出，然后对从u出发的所有边u→v进行松弛操作，也就是判断d\[u\]+length\[u->v\]<d\[v\]是否成立，如果成立，则用d\[u\]+length\[u->v\]覆盖d\[v\]，于是d\[u\]获得更优的值，此时如果v不在队列中,，就把v加入队列。这样操作直到队列为空（说明图中没有从源点可达的负环），或是某个顶点的入队次数超过V-1（说明图中存在从源点可达的负环）。下面给出的是伪代码：

    queue<int> Q;

  

这种优化后的算法被称为SPFA(Shortest Path Faster Algorithm)，它的期望时间复杂度是O(kE)，其中E是图的边数,，k是一个常数，在很多情况下k不超过2，可见这个算法在大部分数据时异常高效，并且经常性地优于堆优化的Dijkstra算法。但如果图中有从源点可达的负环，传统SPFA的时间复杂度就会退化成O(VE)。理解SPFA的关键是理解它是如何从Bellman-Ford算法优化得来的，因此，如果没有理解，可以再阅读一下上面的部分。下面给出邻接表表示的图的SPEA代码，读者可以把它和伪代码结合起来看，以便理解。另外，如果事先知道图中不会有环，那么num数组的部分可以去掉。注意：使用SPFA可以判断是否存在从源点可达的负环，如果负环从源点不可达，则需要添加一个辅助顶点C，并添加一条从源点到达C的有向边以及V-1条从C到达除源点外各顶点的有向边才能判断负环是否存在（了解）。

    vector<Node> Adj[MAXV];    //图G的邻接表

  

SPFA十分灵活，其内部的写法可以根据具体场景的不同进行调整。例如上面代码中的FIFO队列可以替换成优先队列(prionity\_queue)，以加快速度；或者替换成双端队列( deque)，使用SLF优化和LLL优化，以使效率提高至少50%。除此之外，上面给出的代码是SPFA的BFS版本，如果将队列替换成栈，则可以实现DFS版本的SPFA，对判环有奇效。

  

以上就是Bellman--Ford算法和SPFA算法的全部内容。

  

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