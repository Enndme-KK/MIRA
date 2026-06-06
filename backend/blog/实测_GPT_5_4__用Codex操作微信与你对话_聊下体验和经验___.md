     实测 GPT-5.4 ，用Codex操作微信与你对话，聊下体验和经验！！！ \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

实测 GPT-5.4 ，用Codex操作微信与你对话，聊下体验和经验！！！
=====================================

原创 李歘歘 编程Cookbook 2026-03-11 10:25 安徽

> 原文地址: [https://mp.weixin.qq.com/s/Dw5uE\_S0r8LzAPw1GvtpCQ](https://mp.weixin.qq.com/s/Dw5uE_S0r8LzAPw1GvtpCQ)

大家最近应该都被GPT-5.4刷屏了吧？各种榜单屠榜、能力飙升、数据暴涨的新闻满天飞——但说真的，我更好奇的是：这家伙到底能不能帮我干活？我关心的是：编程能力 + 原生操作计算机。说白了，就是让它写代码，还能自己动鼠标、敲键盘的本事。

在Codex里，我对这两个场景做了实测，效果怎么说呢，不是我夸张，它的表现远远超出预期。想象一下：AI不仅能看懂你屏幕上的界面，还能像真人一样操作它——点击、输入、拖拽、执行。而且这不是未来的剧本，是现在已经能跑通的操作。可能下次你在微信上收到我的消息，对面并不是“我”在打字——而是另一个AI在打字和你聊天。

微信作为目前国内不可缺少的应用，不像飞书、QQ那样对外大开权限，想要微信自动化？只能靠“肉眼+手”。所以，这次我的终极flag很明确：让Codex像人一样，盯着微信界面，自己动手干活。

不过，饭得一口一口吃。首先我们从一些简单的开开胃，看一下操作电脑基础应用的能力。【下面的视频为了方便大家查看实际运行效果，我没有做加速处理，大家可以自行拖拽或者点击右下角的加速】

第一，让他操作日历：帮我新建一个日历事项，今天是李某人的生日。

第二个是换壁纸的工作：帮我去网络上找一个风景的图片，替换为本机的壁纸。

不管是操作日历，还是换壁纸，在执行过程中，大家可以发现，他主要是通过写一系列的脚本，之后去执行，操作本地计算机去实现这一系列的步骤。

* * *

  

以上主要是写代码的能力，那么他的视觉和操作鼠标和键盘的能力如何呢？先说结论：

*   视觉能力可以；
    
*   鼠标操作可以；
    
*   键盘操作（中文情况，特殊字符），有点拉。
    

  

比如，我们让他使用计算器计算：打开本机的计算器，计算1234+4321等于多少。

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrANsjlzKQWlWuaQDPZta5zzrWNlCdDibXbUUqCmnMXRpzzPNd7jDN6Xo4oUH0P63N4lkWlW2FULnCkzaH2qIA10ukgQ1VWWEDuibw/640?wx_fmt=png&from=appmsg)

其实他只是调起了计算器，但是没有在计算器里面进行计算。

那么我们就需要说的再明确一点：你应该在计算器中输入1234+4321，之后点击=，计算结果。

大家可以看到在第三秒的时候，一闪而过的计算，你可能会没有看清楚，我来给你截出来看一下：

大家可以看到他打出来了1234

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrAOeujjcBgRwACiaEmibrqb2Xr12ge2fByEOpxG9WLS0Zer6vKnT6y7WK7hPGDQorIT2pq5kM4L0GfFU8APpkC4iafdHZ7S87P4G34/640?wx_fmt=png&from=appmsg)

之后点击了+4321

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrAOqk80biaib8GMUoHaGagqYUXdzL4gNEwibXWlP1iaZLo3Riat39b5j2s9YXZgq51IpO1SsoZ0YLopJseh6Lp5526XJ865C9vHGCicn0/640?wx_fmt=png&from=appmsg)

  

* * *

  

那么下面将进入到本文的正题：操作微信，前面我们给出了结论，操作鼠标和键盘的能力如何呢？鼠标操作可以；键盘操作（中文情况，特殊字符），有点拉。

比如我要他帮我执行这个操作：帮我打开微信，找到大头，发送：你觉得这个图片怎么样?，并且发送这张图片/Users/limouren/Desktop/images.jpeg

大家看视频的结尾，可以发现他最后操作搜索的时候打印的是aa，而不是我们要的大头，因为我的电脑目前是汉字拼音的输入法。

![](https://mmbiz.qpic.cn/mmbiz_png/hoOgSFJDrAPFtjkEQjDIB5wMibutgsib61CaZmCVt4BRMIceBcYzdLJrQd5MwhicrbrAoNxbQMhxe33oeHUSjfpibzQuHL6ibp94rvN8mBd0730E/640?wx_fmt=png&from=appmsg)

其实这只是在中文场景下存在的问题，我在这之后把备注的中文改为英文，并且发送的文字也改为英文，键盘输入法切换为英文，其实是可以准确执行的。

那我们在国内使用，肯定不可能全部都改成英文模式啊，也不符合我们的使用诉求，所以，我换了一种做法，让他不要使用键盘了，直接通过复制粘贴的形式去进行搜索和发送，反正我已经给了他要发送的内容了，执行的结果如下，他得确是按照我给的要求去执行了。

在微信中搜索“大头”，选中结果进入会话后切到输入区，切到输入区粘贴发送“你忙什么呢？看我这个图片好看不？”和图片/Users/limouren/Desktop/images.jpeg，以及链接https://mp.weixin.qq.com/s/iPIq7a5ou3CYAQGAEICkhw

全程用剪贴板粘贴文字，避免逐字输入，减少输入法干扰。

大家可以看到他是按照我们预想的情况下执行的。

在这里本篇就进入尾声了，其实我后面还有测试了批量的发送一些消息，甚至根据上一次的交流时间进行过滤，大部分准确无误，如下：

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrAPmdUSzuvGOAkmckeKibqiaoQh5dbTzIAhMGeRe3PmHMsNwnuSlfY6tPr8nuDGQNPORCUviaYeVzHocy0IQ6nxYZpn3P51ZkMTBGI/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/sz_mmbiz_png/hoOgSFJDrAM3Vv6ZvEapQFoYLYswBTl9SHJXU81ZrBETxd7V5oYLLVUQWjdeq0uxJmj8z4ZMyIRy1cI1LEH5lyoVC3d3FUkCKZy53eao2rQ/640?wx_fmt=png&from=appmsg)

  

更多内容，其他大家一起挖掘。

  

以上，既然看到这里了，如果觉得不错，随手点个赞、在看、转发三连吧，如果想第一时间收到推送，也可以给我个星标⭐～谢谢你看我的文章，我们，下次再见。

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言