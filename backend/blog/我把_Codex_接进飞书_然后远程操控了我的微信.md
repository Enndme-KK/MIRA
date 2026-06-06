     我把 Codex 接进飞书，然后远程操控了我的微信 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

我把 Codex 接进飞书，然后远程操控了我的微信
=========================

原创 李歘歘 编程Cookbook 2026-03-30 10:14 安徽

> 原文地址: [https://mp.weixin.qq.com/s/Mnv-RAjQO8b4w-SGJpvB3Q](https://mp.weixin.qq.com/s/Mnv-RAjQO8b4w-SGJpvB3Q)

其实我一直都有一个很强的诉求：**远程操控我的另一个微信**。

因为 iPhone 本身没有应用双开的功能，而市面上一些第三方插件又很容易被封号，所以我只能长期带着两台手机，说实话真的非常不方便。平时出门很麻烦。我一直在想，有没有一种更自然、更安全的方式，能让我只用一台主力设备，就把另一个微信也顺手管起来。

周末的时候，我突然冒出了一个想法：既然我已经可以通过飞书去指挥 OpenClaw / Codex 执行一些操作，那为什么不能进一步通过它去远程控制微信呢？

之前其实已经有微信官方推出过 **Clawbot** 这类插件，用来操作微信。  
但这类官方方案出于安全性考虑，权限限制非常多（更详细的可以去看我之前的帖子：[微信接入龙虾，零门槛使用ClawBot，三分钟即可食用，免费体验，实测效果。](https://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247486081&idx=1&sn=1015dd6dea1f899e830d1d1d2bb32c58&scene=21#wechat_redirect)），比如：

*   不能自由搜索联系人
    
*   不能随意翻历史聊天记录
    
*   很多桌面端真实用户能做的事，它做不了
    

这就意味着，如果我的目标是实现一个“像人一样去操作微信”的能力，官方插件路线其实并不够。所以这里还是得回到一个更现实的方案：**GUI Agent**。

前段时间我就测试过用 **Codex** 去直接操作微信（[实测 GPT-5.4 ，用Codex操作微信与你对话，聊下体验和经验！！！](https://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247486034&idx=1&sn=ae2ccbe58ce1125c6776d8f813251e28&scene=21#wechat_redirect)）。它本质上走的是本地 GUI 自动化，也就是通过视觉理解 + 鼠标键盘操作去使用桌面应用。最近 Claude Code 也推出了类似的能力，比如 Computer Use，本质上也是同一个方向。

我自己的判断是：

> **短期内官方不太可能彻底放开微信权限，所以很多自动化需求，最终还是得靠 GUI 这种“看屏幕 + 操作桌面”的方式来实现。**

于是，这条链路就很自然地形成了：飞书 → Codex → 本地微信

也就是说，我在飞书里下指令，Codex 接收到之后，再去操作我本机的微信桌面端，从而实现“远程操控微信”。

第一步：先把飞书接到 Codex

要实现这件事，首先得让飞书能够连到 Codex。之前把小龙虾接入飞书已经有很完善的流程介绍了，但是飞书接到 Codex还是比较局限的，这里我推荐一个非常实用的 Skill：https://github.com/op7418/Claude-to-IM-skill

它本质上是一个“消息桥”，可以把 IM 工具（比如飞书）和 Codex 接起来。

### 1）安装 Skill

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrAOSErvYXr8lhQnPdmBXRSfVtdAa45vDJYvNKD1zyz35jzOrJicmd8Xo8uG92736em3QldctrBUwLSKRAicffLCREwmq9Jry2w8Yc/640?wx_fmt=png&from=appmsg)

如果是 Codex，官方推荐这样安装：

    git clone https://github.com/op7418/Claude-to-IM-skill.git ~/code/Claude-to-IM-skill

因为我后续要进行二次开发，所以这里保留本地可开发仓库，推荐用 link 方式：

    bash ~/code/Claude-to-IM-skill/scripts/install-codex.sh --link

    

### 2）配置飞书

接下来要去飞书开放平台完成配置，大致包括这些步骤：

*   创建自建应用
    
*   获取 App ID 和 App Secret
    
*   开启 Bot
    
*   配置权限
    
*   配置事件与回调
    
*   发布版本
    

这一步本身并不复杂，但稍微有点繁琐。如果之前没配过飞书开放平台，第一次会花一些时间。

创建自建应用

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrANqICEDFT0uJtDxeqOP4qtp848XOCT8YWeLfsn1mGV5Co6gmg5rs9oicaGnRDCu6WLqicQNjTX69zE3xrA006bOsLmlHEoM74ZN4/640?wx_fmt=png&from=appmsg)

获取 App ID 和 App Secret

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrAOndDPsrUc4Hbo0GIQtWlg57T92QCKyUtlQX0S79M335ZuNiarOQWYfic6YYAybxXA7Z5j1bUS8PlYO3nzsYUraRvBqwicibkFK638/640?wx_fmt=png&from=appmsg)

开启 Bot

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrAOqFg4TAncgnLzJgiaK3qictSKJth2J0zFia9g5KMzd0NZZqNmVYEOZWh2RDiaFyGvwpz4FAiacva4kdAice52IbAaVdUFxKHklSDl9g/640?wx_fmt=png&from=appmsg)

倒入下面的权限：

    {

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrAMZHDeDJc73dAraRdI0cvlV8zFgXzibUMxYd00a7OzAQibqQf68BL1jGA6cGC1u3w6Bhfc49EH3DuyeRXEC9qbnv8uad7OALyS6Y/640?wx_fmt=png&from=appmsg)

配置事件与回调

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrAOiaAtib85wl6jHz7XImMXcNR0TcD3ODtA6eibyzRexdysa3H7FPurAHapz0mYJw09jEKVCZ5fHD2wn40fWRbu4J6rIVOmYrrPd20/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrAMqhGBnCricMzDTT93a69vwrjwUvIYTaN9Nw0Eaqeiat53z6JOdOLPrZIBmtiac8VDoLKWKQFNibDPbO4u6kiay5Er9OicRSdkVMW4YY/640?wx_fmt=png&from=appmsg)

发布版本

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrANxabVAg1GSUVYDOD0kKfsfZ1eMxkMGm8dvHCVsVARAic3w40tX72YXiaKE2XkicofsUOvDWOHZobD2c0vgokVc3Mp4wvbA9vADKA/640?wx_fmt=png&from=appmsg)

###   

### 3）告诉 Codex 去完成配置

安装完成后，可以直接在 Codex 里说：

claude-to-im setup`   `

*   `claude-to-im setup`
    
*   `配置相关的key【你刚刚拿到的App ID 和 App Secret】`
    
*   `帮我连接飞书`
    

###   

### 4）启动桥接服务

官方推荐的启动方式是：

    start bridge

    claude-to-im start

###   

懒人方案：让 Codex 直接帮你装
------------------

当然，如果你不想自己一条命令一条命令地配，其实也可以直接让 **Codex 帮你自动化安装**。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrAOdcANmxfvxkCYiaFYW6lLQiaNAYrn5B3G1N4d73lBWxlXFQxTOiapDc7dlSQevxqiaAGvwC2sef3NXic0l7yCAfgt89Vzzjy6r23gA/640?wx_fmt=png&from=appmsg)

  

你只需要最后补充飞书那边拿到的密钥信息就可以了。

  

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrANfyP8tQKNEGDtP7XVb5oAsZib1iae6FsVibcuzGxLwfHh4bmfz8XbcFOt4ib7ibUUPY65lnOfgJvfNvOic5aPIpA2sdqibia7EwseNiaFU/640?wx_fmt=png&from=appmsg)

这一点我自己实测下来还是挺省时间的，尤其是当你已经习惯让 Codex 帮你处理本地环境、脚本安装和依赖问题之后，这种方式会轻松很多。

到这里，其实就已经算是把“飞书连接 Codex”这一步跑通了。

可以测试一下：

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrAPic0ou1WTJ10jbX86RtW5D4icYmETwHRcLl2PWUuztzP5ZZibeicQ6oOKho75vWmqNxxefNPibyUeYIia4rHuMtr4afj0pDNEONyJgQ/640?wx_fmt=png&from=appmsg)

  

第二步：Qclaw文件传输
-------------

飞书接通之后，我第一件事就是先测试 Codex 的实际使用效果。结果我很快发现了一个问题：当我让它去发文件的时候，它并没有真正把文件作为附件发给我，而只是发来了对应的文件地址。

这就很尴尬了。我原本以为消息桥打通之后，文件收发也应该是顺手支持的，但实际情况并不是这样。

更巧的是，我之前本地还装过 **QClaw**。于是我就想着，既然流程差不多，那不如也把 QClaw 按同样的方式接进飞书。反正它每天有 4000 万 token，平时拿来做一些文件上传下载之类的事，理论上完全够用了。

于是我又把 **QClaw** 配到了飞书里。结果装完一测，发现它也依旧不能直接完成文件传输。

![](https://mmbiz.qpic.cn/mmbiz_jpg/hoOgSFJDrAPGNTDxR2CQ56iaK0xktOInKTwEv4Dzic2vgP7B9tcLfVpPLic5HYBNouHetk7FG63WTj2WlKkw3tpiax7jckuqlgLYYRYHBsr6l0g/640?wx_fmt=jpeg&from=appmsg)

不过后来我还是找到了一个可行的解决方案：

> **先把文件复制到 workspace，再让它去发送。发送完成后记得把文件删掉，复制那么多分占内存。**

![](https://mmbiz.qpic.cn/mmbiz_jpg/hoOgSFJDrAMOiaYa5icwDtIic9nQWcMjNYYqSQuTvVLNHH4icjlNenM9Bh2dicBB5yMZxq55n57ibZx6R0icKkCO25w42nXbukuRNRZQibEcEeict57M/640?wx_fmt=jpeg&from=appmsg)

这个办法虽然不算特别优雅，但非常实用。某种程度上，它绕过了桥接过程中对本地路径和文件访问方式的限制。

也就是说，经过这一轮折腾之后，我已经基本完成了：

*   通过飞书操纵 Codex / QClaw
    
*   通过 workspace 实现文件传输
    
*   打通“远程下指令 → 本地执行 → 返回结果”的完整闭环
    

至少在“消息”和“文件”这两个层面，整个链路已经能用了。

第三步：通过**飞书给微信发消息/读信息**

**飞书可以把消息发到 Codex，但这并不等于 Codex 就能直接操作我本机的微信。**

原因很简单。`claude-to-im` 本质上只是一个消息桥，它负责把飞书里的消息转发给 Codex，再把 Codex 的结果回传回来。它解决的是“能不能对话”的问题，但并不直接解决“能不能控制本机桌面应用”的问题。

所以，我后来自己开发了一个专门 让**Codex 本地执行层里的桌面自动化能力**的 skill：**`wechat-desktop-automation`**。

从我的本地目录结构来看，这套能力其实就是两层并存的：

    /Users/limouren/.codex/skills├── claude-to-im└── wechat-desktop-automation

其中：

*   `claude-to-im` 负责把飞书接进来
    
*   `wechat-desktop-automation` 负责真正去控制本机 macOS 微信桌面客户端
    

也就是说，**前者是通信入口，后者才是微信的执行器。**

`wechat-desktop-automation` 本质上是一个 **“控制本机 macOS 微信桌面客户端”的技能**。通过本地 GUI 自动化的方式，去模拟真实用户在桌面端的操作流程。

它目前主要封装了几类核心能力：

*   按联系人名搜索微信聊天对象，并且发送消息，本地文件等。
    
*   读取最近可见的微信聊天内容
    

到这里，整个系统的能力其实已经不只是“发消息”了，而是开始具备了真正的 **微信桌面自动化能力**。`   `

从这个调用方式就能看出来，它其实已经把一整套桌面操作封装成了一个稳定入口。也就是说，在 Codex 看来，这不再是“想办法去操作微信”，而是：

> **调用一个本地 skill，传入联系人、文本和文件路径，然后让 skill 去完成后续动作。**

### 注意，中文消息不是逐字输入，而是走剪贴板粘贴，这点其实非常关键。如果直接模拟键盘逐字输入中文，经常会遇到输入法切换、候选词、焦点丢失之类的问题，稳定性很差。  
所以我这里没有采用“一个字一个字敲进去”的方案，而是直接用 **剪贴板粘贴** 的方式发送中文消息。

这样做的好处是：

*   更稳定
    
*   不容易被输入法干扰
    
*   中文长文本发送更可靠
    

###   

### 除了发消息，它其实还能“读微信聊天”，一开始我主要是拿它做发送能力，但后来觉得干都干了，就又把“读取微信聊天”的能力也接进去了。

这个功能对应的是类似这样的调用方式：

这时候它可以做的事情包括：

*   搜索并进入指定联系人聊天
    
*   读取最近可见消息
    
*   自动截图并保存到 `wxread/` 目录
    

  

也就是说，这个 skill 现在已经不只是一个“微信发消息工具”，而更像是一个 **本地微信桌面 Agent 的最小雏形**。

**飞书负责发指令，Codex 负责理解任务，`wechat-desktop-automation` 负责真正操作本机微信。**

最后，大家来看一下效果吧，我们把codex和qclaw拉到一个群里：
----------------------------------

  

---

![](https://mmbiz.qpic.cn/sz_mmbiz_jpg/hoOgSFJDrAOCkjJbEEJlnYpaYusZoYJ99EBp5UNnCCt4xYVEot6f44Bd4IgjFgNbscicrpFMKB5jd93iaJPwiax1gOMJ500NVDO2M8TRI9IibIk/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/hoOgSFJDrAN4COsgIh0XkqVEFrMmM0pHKtKWI7oZkapDVffYfbtrpt5PBBhfpbZLibnYjbsVfJge5HtLR2uOwcOv8OribF0llOuMDEfTf2jfA/640?wx_fmt=jpeg&from=appmsg)

  

这次折腾下来，我最大的感受是：目前各个公司不开放API权限的时候，通过GUI操作依旧是最容易实现的方式

**飞书接 Codex 这件事，本身并不难；真正有意思的地方，在于你可以把它继续往下延伸成一个“远程操作入口”。**

对我来说，这件事最初只是想解决一个很现实的小问题：  
**我不想再一直带两台手机了。**

但当我真的把链路一点点打通之后，我发现它其实已经不只是“远程回微信”这么简单，而是在逐渐变成一个更通用的本地控制系统：

*   飞书负责下指令
    
*   Codex 负责理解任务
    
*   本地自动化 skill 负责执行
    
*   微信只是第一个落地场景
    

后面能接进去的，其实远不止微信。如果继续往下做，这套东西还可以扩展到更多桌面应用，甚至变成一个完整的个人自动化工作流。

以上，既然看到这里了，如果觉得不错，随手点个赞、在看、转发三连吧，如果想第一时间收到推送，也可以给我个星标⭐～谢谢你看我的文章，我们，下次再见。

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言