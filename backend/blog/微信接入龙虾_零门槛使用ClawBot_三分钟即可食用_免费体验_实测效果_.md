     微信接入龙虾，零门槛使用ClawBot，三分钟即可食用，免费体验，实测效果。 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

微信接入龙虾，零门槛使用ClawBot，三分钟即可食用，免费体验，实测效果。
======================================

原创 李歘歘 编程Cookbook 2026-03-23 14:00 安徽

> 原文地址: [https://mp.weixin.qq.com/s/ICkv2yaSW6W9YhEaTttMjg](https://mp.weixin.qq.com/s/ICkv2yaSW6W9YhEaTttMjg)

昨天，微信官方上线了ClawBot插件，晚上在家的时候测试了一下，之前我有发过使用Codex结合GPT5.4去操作微信，感兴趣的朋友可以看这篇帖子：[实测 GPT-5.4 ，用Codex操作微信与你对话，聊下体验和经验！！！](https://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247486034&idx=1&sn=ae2ccbe58ce1125c6776d8f813251e28&scene=21#wechat_redirect)。

这篇帖子我们来聊一下大家如何快速的使用ClawBot插件将龙虾接入你的微信里面。首先是免费，其次是零门槛，最后是从配置到使用只需要三分钟。

首先大家需要把自己的微信版本更新到8.0.70。如下图：

![](https://mmbiz.qpic.cn/sz_mmbiz_jpg/hoOgSFJDrAOnwLd2SFTicr01O5mekkexyiaxr3WbP9oLnugaBMg8ImhIBE1Al7wmQXzWNe7coWs8jANJregEXrSXF4dV1zlicxMfzicTDOZbCTA/640?wx_fmt=jpeg&from=appmsg)

其次，这里我们需要使用的是Qclaw(https://qclaw.qq.com/)，每天有4000万token的免费使用，大家想体验的话这个量肯定是够的。

首先大家先到QClaw的官网去下载这个，这是腾讯官方出的龙虾产品，大家可以放心使用。

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrANibCpYCAufiayCCpJqHr7tu1Ju2Cw9ZicptbDs2OA8PPHFgtWZVBic03ZRpX60nFW3RibshQ8UuOLjBzKxS1FF5RTCuwyUxuf1xE18/640?wx_fmt=png&from=appmsg)

应用下载之后进行正常的安装，之后去通过你的微信注册并且登录这个应用。

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrAOZ6w3EFbyrBIhn9MVerLibYkfUETezAibwNQhXC4QbM5cLpHy04X4aib4SHAesdC2sNiaxXzdAdhVL0H1Jiapksib3UqJx4Slib02Uy8/640?wx_fmt=png&from=appmsg)

大家登录之后，它会弹出来微信远程操控的一个按钮，或者你在左下角点那个手机就可以去关联你的微信。

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrAPCZA4fq7x47ORNLn2rkdHRBF6YSicgB6Um3Z5Kjd2hYnEPUpQQNo9QN23C9iboaHogTs0kNsFibHufPv75qicE43ALPecyFfZOffg/640?wx_fmt=png&from=appmsg)

之后你可以通过你手机的微信去扫这个二维码之后绑定你的微信。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrAN2r72NY8sffeKiaugQc5eBgtNu4umqVYqfsbGfc4upo0Q2C0kzGIJwOgxpspohj0nvsIFdIPpQ1EbRI6MxD3aI9ep0pgK4dVFw/640?wx_fmt=png&from=appmsg)

在QClaw的的设置中你可以看到每一次对话的token使用情况。

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrAPz9icsiazuSwWZUElgeXNHKzSNicpTtW3jDSmt7r5LHILtWnMKhFZ9uwoBBkc4uR3GuJLqibI9zN4ulXUUPiaG2TVY2GicIxvMqRvFA/640?wx_fmt=png&from=appmsg)

到这里你的配置就已经全部完成。就可以在你的微信里面与你的龙虾进行对话。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrANarv1yibgNV0fPjPLIcKK4wYHNaiabiaLG2kk1VWUt5xZtia8mI7cbVdtEwI63zakY2REibvddJ30HSC7icGTicc7J7HkwejlicX80lBo/640?wx_fmt=png&from=appmsg)

以及你每一次在微信中与他的对话，在QClaw的页面也是全部会展示的，包括整个思考的过程。在他思考的时候，我们的微信端的机器人会显示正在输入。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrAPR0FAL7RfdFUGWrDZQfn79ib6BSdVcsTpXvWCdqRs3ic71zicp3nAU4DYh5jEDyPoobJsfdjB641Fy7dSu9Yt0Pz2dBMGdicTG8PY/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrAN5OIECB1Qq0knjkATDOqDupCDcAVKtiaYXDdp9HWcqI23EiaR5M5HgnIVovha7ATelCqQLygHg9vaXd6aMeaYmTVre6HFrsF0l0/640?wx_fmt=png&from=appmsg)

下面是我在使用这个插件的时候测试的一些功能，先说结论：微信对于安全把控非常严格，他不允许你去读任何的联系人信息，不允许去读历史聊天记录，也不允许你在任何群聊中进行会话，也不支持操作任何的微信系统层面的功能。但这已经是很大的一个进步了。

首先，你可以发语音让他介绍一下自己。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrAO5cnPicGGhJtDOgqX4K3S5BtZNMicNRcSLK4l6LKickp1cv75W7BfKUQawgc8uPRz1fPVDtlgmsCf8icQUm0Nvx3Etn2ib4DuCsWiak/640?wx_fmt=png&from=appmsg)

其次，是在你电脑上的交互，它可以把你电脑上的一些文件以对话的形式发到聊天框，也可以把一些文件放到你的电脑上。

让他发送电脑上的文件：

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrAPKsgZnaDKCDqPoykRyplcicMibJxg0icjwOicPdxVThhibAvbDXdbMN2aHrmYr6X6ZtJgehfup2lyjia4DdK4f8xpyL9YhA3rDGq4f4/640?wx_fmt=png&from=appmsg)

生成文件：

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrANrDmxvGbD2vu5ZP5wAsiaU3kAfIqYrB44xjpwCYicDS8QRzPcX6ib6gicJwJ5ZLoia0Bbt9JqhibQDibF4dopYIE37urI5ReMSO7zyj4/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrAPffc7mJIanibd7DZ0e0W5ua151y4xGXMdQf1TjE88xqydibic1jv5VrZVWwk4OFw5UB3wYMRnzGbW8A1Jnc5UNo5Zc36apUsibM9g/640?wx_fmt=png&from=appmsg)

之后，让他定时提醒我，其实也是可以办到的。同时也可以实现语音和文字的双重提醒：

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrANbfQA6212RVtG35gpEiaLBzeUibJLx4icWS2Tf9Gg5umFn727C3Br9ibuaUl3Wq1Qic3coJAqA84TlQhHKtlsUCFTdbEPadpkEOQYs/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrANhElsqmdsCsDrKuzxEIvgbEmsVPBrRdSoO78ibpv3lJBKGicBaQ3PxRY4MEP8lCribFAUPj3fbwYbn0kNNNFDPaubpRWF0bncdjU/640?wx_fmt=png&from=appmsg)

其实，大家可以当做一个备忘录来记，就比如说，你想起来一件事情之后，发给他在微信里面提一嘴，让他到时候提醒你。

最后是涉及到微信本身的一些操作，其实就无法做了比如说我让他给我换一个头像，查找对应的人发消息，以及去搜索聊天记录，发朋友圈等等，就是我之前在使用codex去进行的操作，其实这些都是不能做的：

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrANUBzyvYiaYDJBiadbKtUj5KZL0VMErjQWzPgYYtNGNQhREJMtkSk8zQF9XMTD1q8xbJfXoX3M6iaicPY1u458RibxDUuvO4hh3m1KA/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrAPwG4T8m3JAT2dyS1r6ZaUtdt9s77jahIHjib1oLJ8fBJKM8ibxmEiazcibSaSN0tBUByOOsAQuS2MCHIpVc3fCFRfSZibSTbTvmz1g/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrAMeD31Qxibrp465fBichMoLHFTdfDv9ic2WicC8CDxwMOkh78E548A3Wiac5Z0c7Pu5lku6wQJ9kfYkGaqX9R7DQdVMznPKW1Gouuks/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrAMZcqOSM4aXoOCp1YXaPFGXRHbuTEredicachfSCsq7TOKlVZibA80EYRiatxYM0GiaDHmPnEoZrLWuHCR9eeFUdDADJk66icJx9VLI/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrAMNfTich94FxZ7FnhIjM2bibGSl9Z8cQVXLr7kkdmXL5BAcVqoavCZBVf8XElh9TStDN94XBQILYodrq3RnGicryjW4MtqCQYcj5g/640?wx_fmt=png&from=appmsg)

  

整体来说，其实就目前开放的这些功能而言，没有我之前使用Codex操作的丝滑，但是这是一个很好的开端。  

其实都可以理解，毕竟是全民级应用，涉及大家日常生活。甚至涉及到金钱，安全肯定是第一位，这是一个很好的开端，如果持续在这个方向上发力。相信后面腾讯会放出更多的功能，更高的权限。如果能开放使用小程序的权限，估计整个应用市场会发生很大很大的变化。

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言