     学AI最快速的方法，是观察大厂的产品，从ChatGPT的个性化设置开始，看看能学到什么！ \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

学AI最快速的方法，是观察大厂的产品，从ChatGPT的个性化设置开始，看看能学到什么！
============================================

原创 李歘歘 编程Cookbook 2026-01-17 10:14 安徽

> 原文地址: [https://mp.weixin.qq.com/s/nvSIQl9mG3vfsgykDJSXfg](https://mp.weixin.qq.com/s/nvSIQl9mG3vfsgykDJSXfg)

在大模型时代，AI发展日新月异，许多产品和技术层出不穷，几乎一天一个样。很多朋友会问：我们应该学什么？怎样才能更好地理解AI产品的设计思维与相关技术的发展？

其实我认为，答案很简单——观察大厂的产品和技术动态。通过学习大厂发布产品中一些的“微末知识”，我们不仅能学到先进的技术，还能从中获得深刻的设计理念，如果你是创业，勇闯大厂在搞的领域，可能已经太迟了，但如果你是在学习，没有比观察和研究大厂发布的产品和技术最好的方式了。

最近我在使用ChatGPT的时候，发现它提示了如下的：“记忆几乎已满”【这蹩脚的意思】

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkPMyiaPMgQtoMibaxIzL96bLGIco0gJcicOsLKVmYmz2VkqXs2wHQicnZJMJibUia7H1JVLkxEuBLhJ3Fg/640?wx_fmt=png&from=appmsg)

既然提示的是几乎，那么就是还没有满，我就继续去生成了我的年度报告，想着等会再去研究，但是忍无可忍的是：它提示生成年度报告需要开启Memory(记忆)功能。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkPMyiaPMgQtoMibaxIzL96bL57iaLtoMZOF4nzubklyusPkGxNfSu58nwkmPQCDbuw06jCibZrNqpkow/640?wx_fmt=png&from=appmsg)

聪明的你肯定知道为什么年度报告需要Memory(记忆)功能。简而言之就是他需要读取的是你今年的交互记录，所有你的问答记录，结合起来才是你的年度报告，这就涉及到短期记忆和长期记忆。所以在好奇心的驱使下，就需要仔细的看一下他的记忆相关能力是怎么样做。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkPMyiaPMgQtoMibaxIzL96bLZaiclHibXfNFrbCE2KlpbAq5248FOZz5FZIct09LNUlI5hrtCXJnCudg/640?wx_fmt=png&from=appmsg)

在这里你可以看到他所有的记录是什么样的，几乎包含了你之前的所有的问答，如果你观察的很仔细，你会发现有趣的事情：

在2025年1月份的时候的记忆，只会显示保存时间，而2025年1月份之后的记忆是有显示来源是聊天的，并且能跳过去的，那么我们是不是可以合理的怀疑能反向根据记忆得到聊天的功能是在这个期间上线的？

![](https://mmbiz.qpic.cn/mmbiz_jpg/BcFGiaibWRapkPMyiaPMgQtoMibaxIzL96bLk1ChRCY2Dt6CKmFfr4UmkgyBt5su2TzTQ82iaboXdZHibicl3LD1tw8LQ/640?wx_fmt=jpeg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/BcFGiaibWRapkPMyiaPMgQtoMibaxIzL96bLLab2o3bibTdZgm3DkvO6YsBQpibF5ZNemTf1VVOaA54XSXX3ZD4mutGw/640?wx_fmt=jpeg)

ChatGPT的记忆能力，是在“设置”中的“个性化”中，在这里你可以看到：有很多的设置是可以自定义的，这是GPT更有人情味，更符合你口味的AI配置。这是做 AI 产品的教科书级示范，从 “千人一面” 到 “千人千面”

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkPMyiaPMgQtoMibaxIzL96bLahr553jSelNQ1bJpuiafBnQArPibTecCl6UgrxmGzRm36suTY4enQz1w/640?wx_fmt=png&from=appmsg)

而在接下来的关于你的模块，你可以看到更多好玩的，这里你可以自定义他对你的称呼，你的职业和详细的信息。这里我让他称呼我为宝宝。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkPMyiaPMgQtoMibaxIzL96bLex71uiaywfl8uwJkoLY08sgLCpd5iaSicJV5lvYRwErYJqkN3QpWYb5jQ/640?wx_fmt=png&from=appmsg)

那么我保存后，问一下他他会回答什么呢？

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkPMyiaPMgQtoMibaxIzL96bLskmASF0q4xhsXHibtfgGmO0WbFwwVQSSnH3uQFqvV11l4l38p2Gv2ew/640?wx_fmt=png&from=appmsg)

其实我更好奇的是，为什么会有主任这个称呼，到底是谁“调教”它叫“主人”？？？？

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkPMyiaPMgQtoMibaxIzL96bLCCWYnOYpO0KaJicxYw6LrrxfvuYibdv3Ricb1tnN5SLfVsyMR0RqMReXQ/640?wx_fmt=png&from=appmsg)

再问一次就对了

接下来就是最重要的就是记忆相关的模块了，他们采用了双记忆开关：

参考保存的记忆：这是长期记忆的总开关，打开后，ChatGPT 会把你之前聊过的职业、偏好、长期任务都存下来，下次对话直接调用。

参考历史聊天记录：这是短期记忆的开关，让它能记住你当前对话上下文，不用反复交代背景。

这也是我们在构建AI应用的时候会主流的记忆划分方式。其实可以发现大家的思想是一样的只不过他们做的好，我们做的差一点而已（当然也可能是我一个人差，各位肯定有比我做的好的）。

大家可以看到最下面还有一行小字：

> GPT 可使用记忆库，通过必应等搜索提供商进行个性化查询。了解更多

当你点击了解更多跳转后，可以看到 ChatGPT search 的介绍，这也是为什么AI应用会危险到百度，Google等传统搜索引擎的原因，因为没人看广告了。

> ChatGPT 现在能以比以前更好的方式搜索网页。你可以快速获得及时的答案，并附上相关网页来源链接，无需再去单独的搜索引擎。

在这个页面会发现两点有趣的事情：

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkPMyiaPMgQtoMibaxIzL96bLqMxNO7l1PdXga2WGic9ibm9BsO4TMTj4k3HeO4QC7ibWQcCsy1ZMYu1OA/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkPMyiaPMgQtoMibaxIzL96bLX6wZES4a1MQ0Xx2HxeMR3FVw8Wxp5I1NQxknolS8krzz0C5BZSq5UQ/640?wx_fmt=png&from=appmsg)

> ChatGPT 搜索通常会将你的查询改写为一个或多个更有针对性的查询，并将其发送给搜索的提供商。

> 如果你启用了“记忆”，当 ChatGPT 搜索将你的提示改写为搜索查询时，也可能会利用记忆中的相关信息，让查询更好、更有用。比如，用户开启了“记忆”，并问 ChatGPT “我附近有哪些我会喜欢的餐厅”，同时记忆里包含该用户是纯素食者且居住在旧金山，那么 ChatGPT 可能会把用户的提示改写为“旧金山 好的纯素餐厅”。

你会发现，ChatGPT也有将用户问题改写为一个或者多个，这是不是和我们之前在构建RAG系统的时候有异曲同工之处？

记忆的用处：是会在你不知不觉的时候调用，让你觉得AI应用更聪明。并且长短期记忆的能力和作用范围也是不一样的。

至于为什么用的是Bing，我就不得而知了。知道原因的的uu可以聊一下。

当然，下面还有一些高级的个性化功能，值得大家前去探索：

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkPMyiaPMgQtoMibaxIzL96bLE3NosRQ1CYhDJGxfiagAs03Npibibu8fnNH9ic9qOlBwgecOxEnnEaPA7A/640?wx_fmt=png&from=appmsg)

大家可以发现，大厂的一些设置是有自己的独到之处的，那么我们自己做一个AI应用，在创业或者面试的时候，是不是也能做到这些呢？最起码我们知道可以提高答复准确性的操作，这些大厂的APP也在用，例如用户问题改写，记忆能力的使用。

大厂的产品都是聪明人搞出来的，毋庸置疑，那么学习和了解这些人是怎么想的怎么做的，这很重要，OpenAI、Google、阿里、字节等几乎每天都在复制新的AI产品，这些产品背后蕴藏着前沿的技术、创新的设计以及强大的工程能力。我们只需要在平时使用的时候，花点心思，观察和分析这些产品，理解它们背后的技术架构和产品设计逻辑。

以上，既然看到这里了，如果觉得不错，随手点个赞、在看、转发三连吧，如果想第一时间收到推送，也可以给我个星标⭐～谢谢你看我的文章，我们，下次再见。

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言