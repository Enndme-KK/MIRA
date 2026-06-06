     如何快速上手Go框架Gin？ \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

如何快速上手Go框架Gin？
==============

原创 李歘歘 编程Cookbook 2025-05-23 12:58 山西

> 原文地址: [https://mp.weixin.qq.com/s/tnaob\_-zUBvlvOoCJBXA7g](https://mp.weixin.qq.com/s/tnaob_-zUBvlvOoCJBXA7g)

> 大家好，这里是编程Cookbook。本文详细介绍如何快速上手Go框架Gin，使得零基础也可以入门Gin框架开发，包括Go环境、Gin环境，项目构建等。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgibqyud6R2Mml8cpNXZ1ZXsVIn1oH9zgNdvJYQjr1dmv88TDsaa9ecvw/640?wx_fmt=png&from=appmsg)

* * *

> **目录**
> 
> *   GO环境
>     
> 
> *   Go环境安装
>     
> *   Go环境卸载
>     
> *   配置环境变量
>     
> 
> *   Gin 环境安装和项目初始化
>     
> 
> *   1\. 创建项目并进入
>     
> *   2\. 初始化项目
>     
> *   3\. 添加 Gin 依赖
>     
> *   4\. 创建/下载 main.go 文件
>     
> *   5\. 添加代码所有依赖
>     
> *   6\. 运行项目
>     
> *   7\. 浏览器访问
>     
> 
> *   集成swagger
>     
> 
> *   安装 swag 命令行工具
>     
> *   项目中添加swagger
>     
> *   生成swagger文档
>     
> *   添加Swagger依赖
>     
> *   运行
>     
> 
>   

* * *

GO环境
----

### Go环境安装

环境下载地址：All releases - The Go Programming Language\[1\]

Mac默认将Go环境安装在`/usr/local/go`，可以通过 `go env` 查询GOROOT，也就是Go环境的安装目录。安装完成后在/usr/local/go找到。

> 注意： 下载时候看清楚版本，amd版本在mac的M系列芯片上不能debug，需要下载arm版本

下载完成后可以通过`go version`查看其安装版本：![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgWMxC8pu3wSyQGlBOSEIiaxY8kYLahicHXbWyntic3v68pEdkXwVVzdCtA/640?wx_fmt=png&from=appmsg)

### Go环境卸载

如果需要卸载Go环境，需要在终端中执行下面的命令，删除两个文件

    ounter(lineounter(line

### 配置环境变量

1\. 在终端中执行 `vim ~/.bash_profile`，在文件中添加以下命令：

    ounter(lineounter(line

之后保存，并且退出Vim。

2\. 在终端中执行以下的命令：

    ounter(lineounter(line

再在终端中执行命令`source ~/.bash_profile`，使配置生效。

3\. 最后，执行`go env`查看Go的环境配置生效：

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgqVQu7R0eTicoMrTokoEojpHAViaM3COHxTKr9OHiajyX3HqZoic0Pl38MA/640?wx_fmt=png&from=appmsg)

Gin 环境安装和项目初始化
--------------

### 1\. 创建项目并进入

执行`mkdir gin_project && cd gin_project`创建项目目录并进入

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgSBMOoDEQwoiafGNNK8dnF7emleOHz3N2uE9GgquuraaDCqdO8e3XqXg/640?wx_fmt=png&from=appmsg)

### 2\. 初始化项目

执行`go mod init gin_project` 初始化项目

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgNwicPDx6bxYktE2mouroBGb0Ny17GVt4CSaILuUhTiaOKMMlOZYHyKSQ/640?wx_fmt=png&from=appmsg)

### 3\. 添加 Gin 依赖

执行 `go get -u github.com/gin-gonic/gin` 添加 Gin 依赖

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgp1o79IyC2vEyru6BtgWYV4BOSibTRhlJ3ye5T0SEQWogpibyJ9WpNJgg/640?wx_fmt=png&from=appmsg)

### 4\. 创建/下载 main.go 文件

执行`curl https://raw.githubusercontent.com/gin-gonic/examples/master/basic/main.go > main.go`  拷贝一个初始的模版到项目里的main.go文件中：

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgNoDMZwlhycLWvdJK2KyYN9GPCBx63NRmY9vwI8m5DaEgdx26CIqFibg/640?wx_fmt=png&from=appmsg)

新建 main.go 文件后的目录如下：

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgrRicucgCuQTZzwpmx0RepDfwGVchPVkT9icHG7iaSNr18RduGn5gmzmoA/640?wx_fmt=png&from=appmsg)

文件如下：

    ounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(line

### 5\. 添加代码所有依赖

执行  `go mod tidy` 自动添加代码中导入的所有依赖

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgecRRNFOrLCXyoBJPFgDaibMpGWb8OteyLPQ7FicZicoeF5icmaUJ84quZA/640?wx_fmt=png&from=appmsg)

### 6\. 运行项目

执行`go run main.go`运行项目

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgWmHsTkuVTxdbWnEYJB2K5f5lN3TQDgBnK8WfbvCWnVfJXlZoQqjbTw/640?wx_fmt=png&from=appmsg)

### 7\. 浏览器访问

浏览器访问 `http://localhost:8080/user/:name` 显示如下页面：![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgpZIKvAmEAeC16l0eZRrZ4kflmGECn3hgTRFmKgEAa1D6ELKKZwrXAA/640?wx_fmt=png&from=appmsg)

浏览器访问 `http://localhost:8080/ping` 显示如下页面：![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgdMnn0VVdDuovPbDD0dxM1CDWTicu2J8sggLyzdSWvUjeiaTXoQed127w/640?wx_fmt=png&from=appmsg)启动成功。

集成swagger
---------

### 安装 swag 命令行工具

执行`go get github.com/swaggo/swag/cmd/swag`，在模块内添加 swag 依赖（但不安装工具），在模块外报错。![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgyLaOzqFxfb2UdnnItszS4yGye1aMTE88NibAIvO6Q1r4Vz3JRyIAEiag/640?wx_fmt=png&from=appmsg)

执行`go install github.com/swaggo/swag/cmd/swag`，编译并安装 swag 工具到 $GOPATH/bin，无论是否在模块内。![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgb1lWvnaeVlPpaWPQRTmwicaG42t6PmxPkejUzhsiagDooictpKAzuh1Uw/640?wx_fmt=png&from=appmsg)

### 项目中添加swagger

#### 项目维度

打开项目的main.go文件，在函数前添加Swagger对此项目的注解 ：

    ounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(lineounter(line

并添加swagger的路由和包的导入：

    ounter(lineounter(line

和

    ounter(line

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekguW96NIl73sHmSVib14cWQSaXfp8HqAGq4pPxjj2yCz0X4epDBnv5gdQ/640?wx_fmt=png&from=appmsg)

#### 函数维度

将main.go文件中的函数setupRouter中的/ping提取出为一个函数，并添加swagger注解：

    ounter(lineounter(lineounter(lineounter(line

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekggeXpTUZYib6lfc8cXVurnBiavb1Jt6aicoVDPmotILkTqmV1fdyY0knnQ/640?wx_fmt=png&from=appmsg)

### 生成swagger文档

执行 `swag init` 生成swagger文档![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgyAcgEiaQsF5lWDgicjH7bbckwBDtvuiaQCTtam3qAdoib0A0rt9JWicUaZA/640?wx_fmt=png&from=appmsg)目录如下：![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgz1Ucb0kROcqicS7icdZCIk3ns4nkB2ibFqFRDQ4eD6ZcicpJ63qTbylapA/640?wx_fmt=png&from=appmsg)

`main.go`中文件添加：\_ "gin\_project/docs"，初始化swagger文档![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgI3TZdk7tckj0OqbzuS0haHBAibqF50StTuRywicl63zww0MJBE15OSuw/640?wx_fmt=png&from=appmsg)

### 添加Swagger依赖

执行  `go mod tidy` 自动添加代码中新导入的Swagger依赖![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgfne499jTYSLB4CtJUddhDR4NVhILBL6VVzdrZuPiaB0eDeC89v9o0aw/640?wx_fmt=png&from=appmsg)

### 运行

执行`go run main.go`运行项目，![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgV1xMqynD7hRWwwIuaicwk773clnKhwPCP5ibLiaa2179HoPyicroTxDRzw/640?wx_fmt=png&from=appmsg)访问`http://localhost:8080/swagger/index.html`![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgb2pLxoiciaicPrnTWFRRUy5RncjXXB5mVgHBwYckGBWDtkiaEibickdpvZ4g/640?wx_fmt=png&from=appmsg)Postman：![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmW7njCDUUEohAGunKLHekgTmzubblc6UhplmvGCSdRfUghoGkQibJqT1AqhUWKb7ooSgicG1apgBFw/640?wx_fmt=png&from=appmsg)

### 参考资料

\[1\] 

All releases - The Go Programming Language: _https://golang.google.cn/dl/_

  

热门合集回顾

欢迎订阅我们的Cookbook知识合集，目前《**MySQL数据库**》、《Redis**数据库**》和 《**Go语言**》已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQl7ZWgibZwFCfq5LKkol8ld1XOU3jIiccf0u9aMI2xMLMTA1opQZgGxLDicbVZbtfsbDxEGcDN5npQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3863027493087100937&scene=173&sessionid=1740445291&enterid=1740445292&from_msgid=2247484754&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2bHib5IibxYuiaylKicCUqaicIgibvsrZzYyM4zfALY1DNDfx4wrHIEoGk6wA/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3872358459978956805&scene=173&sessionid=1740535581&enterid=1740535582&from_msgid=2247484881&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkwZaozibeePjvAFiaLhkXNPzRNcZGQAaoKeE0t2ay78nG7GTYOzYicdNwaTqrqbtVE87thE9z1armew/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3874583087514271749&scene=173&subscene=&sessionid=svr_f2d6b3390fc&enterid=1740710012&from_msgid=2247485127&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmJrNdnZf2icvLsDk3V223j9QCt0dY3FX1XEEdtZVyVq1hyBREAXF5XhOeXS1BbxV0yAVCfPKiaMYwA/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3878204015292858377&scene=126#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmJrNdnZf2icvLsDk3V223j9aVriboJlWGW8o32nBlHPRnLtf58ZoYRXD05G5I4TiclRrJLnxyJE9g0A/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3877512012947144711&scene=126#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZcjzIdDwqQNYnFw7cqW9ef5aMiav3BJgGG4uOCV08r0HGho8ib9TjiaiaibQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp)](https://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247485348&idx=1&sn=6f7de0df609ad0691e1ce455496d54da&scene=21#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZ0qadWkMmy4ZfZDkQF1TtVmLqnaJ261iblulm1urVt4qGFC8HQ9USxLQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3972105647054798849&subscene=0&scenenote=https%3A%2F%2Fmp.weixin.qq.com%2Fs%3F__biz%3DMzA4Mzc2ODc2Ng%3D%3D%26mid%3D2247485421%26idx%3D1%26sn%3D267c15faff0411888333239cd291bdf7%26chksm%3D9ee0f862243f8e9eedbacfc5eb579c2a6e395ba5d12718333edfcd6d715274662f43964a2511%26scene%3D0%26xtrack%3D1%26key%3Ddaf9bdc5abc4e8d031669e4b31ad03bd0a7f85f6d20be04bf15348ab596d84fbdbb706c98a946ad38ff311172496c5ae0d0531a127036b1a8f512e4810b3098bc64e63dda6dd815bc64b90ee3a0833576126ce9daed7338358e30de14e7969144807abc03f0e99d6ee0954e2c3ad502bab1c97d39fcdbd1ad1df7980f44bd44c%26ascene%3D15%26uin%3DMTI3Nzg3ODg3MQ%253D%253D%26devicetype%3DiMac%2BMac14%252C9%2BOSX%2BOSX%2B13.2.1%2Bbuild\(22D68\)%26version%3D13080215%26nettype%3DWIFI%26lang%3Dzh_CN%26session_us%3Dgh_c0ff303a35ed%26countrycode%3DBS%26fontScale%3D100%26exportkey%3Dn_ChQIAhIQt1dM2ihFkEuCCMQ%252FjktHxhKQAgIE97dBBAEAAAAAAHIWMWwxOt8AAAAOpnltbLcz9gKNyK89dVj0dRkMjH9qU6WPPx%252Bb4DJK5it%252FUJHUyCfrLVw%252Bns6nxwkXSMrAK%252FhSRI5sePAkn%252FGPf%252Bf9KQvdqCH3tdI2jEGojvCG9M02%252Bk2XkA8DQAYI%252B2aXTBegDXEU1SBJSZohAQ4JZUjGhV3bv2harb09%252BUc4RRvgmX4agT7VU76p2UExOgzE2ffbxrnZX9wzzypczcgt48sGlXt83jwbP8SXkR3nGzU3rZwDIVxmYs1M9FUD7Un8Ivb898JEEuxvqClmwGpjLFjmy4s3Dt22wVY8r2MTDXCiWwc80oOmQuSsABMIAEN%252BXVu8UiC6XW6s%26acctmode%3D0%26pass_ticket%3DSMWcH0UcP3qj3%252BPtVz3tmk4JrwibxgZW6QJtllCatjtgDzt2erRTWK1vVRlY1Q2F%26wx_header%3D0%26fasttmpl_type%3D0%26fasttmpl_fullversion%3D7724756-zh_CN-zip%26fasttmpl_flag%3D1&nolastread=1#wechat_redirect)

  

交流群

  

![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplyFHkECRJia53jeJzvw3iaI1PzYaf8I4x6PV6ekINKz1mjLqrZe4xw0GNVXcPyYxTQx1Uypbc4lQ3w/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp)

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言