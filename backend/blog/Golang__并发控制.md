     Golang——并发控制 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

Golang——并发控制
============

原创 李歘歘 编程Cookbook 2025-04-09 09:36 山西

> 原文地址: [https://mp.weixin.qq.com/s/pGhyp\_uXXlyTSoYE3rrd5Q](https://mp.weixin.qq.com/s/pGhyp_uXXlyTSoYE3rrd5Q)

> 大家好，这里是**编程Cookbook**。本文介绍Go并发，同步，顺序执行等设计的一些常见的场景，顺序执行主要用channel实现。在这种同步信号的使用场景中，使用无缓冲通道，可以选择不关闭通道，程序依然能够正常运行（但是建议关闭）。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapnLrKD5vAj8tficweIiaCicqlUiaDZ48uEibFzhu96ibIyiclYVH7FoXhj0m2NmmzplIQqI5bic6w3sQzFRwg/640?wx_fmt=png&from=appmsg)

* * *

**目录**

*   协程同步背景介绍
    

*   无缓冲通道的作用
    
*   为什么不需要关闭通道
    
*   何时需要关闭通道
    
*   总结
    

*   常见的同步场景
    

*   顺序执行10个Goroutine
    
*   两个 Goroutines 的交替执行，交替打印偶数和奇数
    
*   两个 server 的任意一个执行完成，就执行第三个
    
*   两个 server 必须全部执行完成，再执行第三个。
    
*   三个 server 的必须按 1 2 3 顺序执行
    
*   一个生产者Goroutine，多个消费者Goroutine（每条消息，一次消费）
    
*   一个生产者Goroutine，多个消费者Goroutine（每条消息每个消费者都会消费）
    

  

* * *

协程同步背景介绍
--------

**无缓冲通道**（unbuffered channel）通常用于 **`同步` Goroutine 的执行顺序**。它的作用是让 Goroutines 在指定的时刻按顺序执行，而不是用来传递数据。因此，在这种同步信号传递的场景中，**不需要关闭通道**，程序依然能够正常运行。

### 无缓冲通道的作用

无缓冲通道的特性是：

*   发送方必须等待接收方接收数据，才能继续发送下一个数据。
    
*   它本质上是一个同步机制，用于**协调不同 Goroutine 的执行顺序**。
    

这种同步机制**不涉及数据传输，只是信号传递**。

### 为什么不需要关闭通道

*   **同步控制**：通道仅仅用于同步 Goroutine 的执行，而不用于传输实际的数据。在同步场景下，**通道充当的是“信号”的角色**。接收方只关心信号的到来，处理完后就继续执行，通道是否关闭不会影响这一行为。
    
*   **没有资源泄漏**：由于**通道没有存储任何数据**，而是仅用于发送和接收信号，通道的关闭**不会带来资源泄漏**。即使不关闭通道，程序也会正确地运行，因为没有对通道进行进一步的发送操作。
    
*   **避免复杂性**：关闭通道通常用于“通知接收方数据已经完成传输”，而在同步控制场景下，接收方只是在等待信号，不需要关心通道的关闭状态。因此，不关闭通道反而使得程序逻辑更简洁，避免了复杂的资源管理。
    
*   **垃圾回收机制close()**：Go 的垃圾回收机制**会自动处理那些不再使用的对象和数据结构，包括通道**。所以即使没有显式关闭通道，程序结束时，未关闭的通道也会被垃圾回收。
    

### 何时需要关闭通道

在其他情况下，关闭通道是必要的，尤其是在以下几种场景：

*   **多接收方模式**：如果你有多个接收方从同一个通道接收数据，关闭通道可以通知所有接收方没有更多的数据可以接收。
    
*   **通知没有更多数据**：如果通道用于传输数据，关闭通道可以标识发送方不再有数据发送，这对于避免接收方阻塞和避免无限等待是非常重要的。
    

### 总结

在 **无缓冲通道** 的同步信号传递场景下：

*   **不关闭通道是合理的**，因为通道的作用仅仅是控制同步，而不是用于传输数据。
    
*   通道的关闭通常是在传输数据时，通知接收方“没有更多数据了”，而在同步信号的场景中，这种关闭操作并不必要。
    

所以，在 **顺序执行的同步场景** 中，如果你是通过无缓冲通道传递信号，**不关闭通道**完全没有问题。

常见的同步场景
-------

### 顺序执行10个Goroutine

这里选择了关闭channel，其实可以删掉close()，后续的例子不会再关闭channel。

    package mainimport ("fmt""time")func main() {// 创建多个无缓冲的 Channel，用来控制 Goroutine 的顺序 steps := make([]chanstruct{}, 10)for i := 0; i < 10; i++ {  steps[i] = make(chanstruct{}) }// 定义 10 个 Goroutine，按照顺序执行for i := 0; i < 10; i++ {gofunc(i int) {   if i == 0 {    // 第一个 Goroutine 不需要等待    fmt.Println("Goroutine 1: Start")    time.Sleep(1 * time.Second) // 模拟工作    fmt.Println("Goroutine 1: Done")    // 通知 Goroutine 2 可以开始    steps[0] <- struct{}{}    close(steps[0])   } else {    // 等待上一个 Goroutine 完成    <-steps[i-1]    fmt.Printf("Goroutine %d: Start\n", i+1)    time.Sleep(1 * time.Second) // 模拟工作    fmt.Printf("Goroutine %d: Done\n", i+1)    // 通知下一个 Goroutine 可以开始    if i < 9 {     steps[i] <- struct{}{}     close(steps[i])    } else {     // 最后一个 Goroutine，通知主线程完成     steps[9] <- struct{}{}     close(steps[9])    }   }  }(i) }// 等待最后一个 Goroutine 完成 <-steps[9] fmt.Println("All Goroutines Finished!")}

输出：

    Goroutine 1: StartGoroutine 1: DoneGoroutine 2: StartGoroutine 2: DoneGoroutine 3: StartGoroutine 3: DoneGoroutine 4: StartGoroutine 4: DoneGoroutine 5: StartGoroutine 5: DoneGoroutine 6: StartGoroutine 6: DoneGoroutine 7: StartGoroutine 7: DoneGoroutine 8: StartGoroutine 8: DoneGoroutine 9: StartGoroutine 9: DoneGoroutine 10: StartGoroutine 10: DoneAll Goroutines Finished!

### 两个 Goroutines 的交替执行，交替打印偶数和奇数

    package mainimport ("fmt")func main() {// 定义两个channel，分别用于控制打印顺序 ch1 := make(chanstruct{}) ch2 := make(chanstruct{}) done := make(chanstruct{}) // 用于通知主协程完成// 启动第一个goroutine，负责打印偶数gofunc() {for i := 0; i <= 9; i += 2 {   <-ch1             // 等待信号   fmt.Println(i)    // 打印当前偶数   ch2 <- struct{}{} // 通知另一个goroutine  } }()// 启动第二个goroutine，负责打印奇数gofunc() {for i := 1; i <= 9; i += 2 {   <-ch2          // 等待信号   fmt.Println(i) // 打印当前奇数   if i == 9 {    done <- struct{}{} // 打印完成通知主协程   } else {    ch1 <- struct{}{} // 通知另一个goroutine   }  } }()// 主协程启动打印过程 ch1 <- struct{}{} // 先给ch1发送信号，开始打印偶数// 主协程等待所有任务完成 <-done}

输出：

    0123456789

### 两个 server 的任意一个执行完成，就执行第三个

这里执行了5次，以验证随机性，time.Sleep代表server的一些执行的逻辑。

    package mainimport ("fmt""time")func server1(ch chan string) { time.Sleep(1 * time.Second) ch <- "server1"}func server2(ch chan string) { time.Sleep(1 * time.Second) ch <- "server2"}func main() {for i := 0; i < 5; i++ {  output1 := make(chanstring)  output2 := make(chanstring)go server1(output1)go server2(output2)select {case s1 := <-output1:   fmt.Println(s1, "server3")case s2 := <-output2:   fmt.Println(s2, "server3")  }  fmt.Println("--------------") } fmt.Println("5组执行完成")}

输出： 下面输出5组，前面的server顺序不一定（哪个先完成都行）。

    server1 server3--------------server2 server3--------------server1 server3--------------server1 server3--------------server1 server3--------------5组执行完成

**说明：** select如果加上default会直接命中default，不会等待两个通道。

### 两个 server 必须全部执行完成，再执行第三个。

这里执行了5次，以验证随机性，time.Sleep代表server的一些执行的逻辑。

    package mainimport ("fmt""time")func server1(ch chan string) { time.Sleep(1 * time.Second) ch <- "server1"}func server2(ch chan string) { time.Sleep(1 * time.Second) ch <- "server2"}func main() {for i := 0; i < 5; i++ {  output1 := make(chanstring)  output2 := make(chanstring)go server1(output1)go server2(output2)for i := 0; i < 2; i++ {   select {   case s1 := <-output1:    fmt.Println(s1)   case s2 := <-output2:    fmt.Println(s2)   }  }  fmt.Println("server3")  fmt.Println("--------------") } fmt.Println("5组执行完成")}

上面使用了for+select控制2个server完成，也可以使用WaitGroup，如下：

    package mainimport ("fmt""sync""time")func server1(wg *sync.WaitGroup) {defer wg.Done() // 在函数退出时通知 WaitGroup time.Sleep(1 * time.Second) fmt.Println("server1")}func server2(wg *sync.WaitGroup) {defer wg.Done() // 在函数退出时通知 WaitGroup time.Sleep(1 * time.Second) fmt.Println("server2")}func main() {for i := 0; i < 5; i++ {  wg := sync.WaitGroup{}  wg.Add(2)go server1(&wg)go server2(&wg)  wg.Wait()  fmt.Println("server3")  fmt.Println("--------------") } fmt.Println("5组执行完成")}

**输出：** 下面输出5组，前面的server顺序不一定（哪个先完成都行）。

    server1server2server3--------------server1server2server3--------------server2server1server3--------------server1server2server3--------------server1server2server3--------------5组执行完成

### 三个 server 的必须按 1 2 3 顺序执行

这里执行了5次，以验证随机性，time.Sleep代表server的一些执行的逻辑。

    package mainimport ("fmt""sync""time")func server1(ch chan string, wg *sync.WaitGroup) {defer wg.Done()             // 在函数退出时通知 WaitGroup time.Sleep(1 * time.Second) // 模拟工作 ch <- "server1"}func server2(ch chan string, wg *sync.WaitGroup) {defer wg.Done()             // 在函数退出时通知 WaitGroup time.Sleep(1 * time.Second) // 模拟工作 ch <- "server2"}func main() {for i := 0; i < 5; i++ {  output1 := make(chanstring)  output2 := make(chanstring)var wg sync.WaitGroup// 启动 server1 和 server2  wg.Add(2) // 等待两个 Goroutine 完成go server1(output1, &wg)go server2(output2, &wg)// 确保按顺序输出 server1, server2, server3  s1 := <-output1  s2 := <-output2  fmt.Println(s1)  fmt.Println(s2)  fmt.Println("server3")  fmt.Println("--------------") }// 完成5组任务 fmt.Println("5组执行完成")}

输出：

    server1server2server3--------------server1server2server3--------------server1server2server3--------------server1server2server3--------------server1server2server3--------------5组执行完成

### 一个生产者Goroutine，多个消费者Goroutine（每条消息，一次消费）

此处生产者生产的每个消息，只会有一个消费者消费，并发消费。

    package mainimport ("fmt""sync""time")func producer(ch chan int, wg *sync.WaitGroup) {defer wg.Done()for i := 1; i <= 5; i++ {  fmt.Printf("Produced: %d\n", i)  ch <- i // 向通道发送数据  time.Sleep(time.Second) }close(ch) // 生产者完成后关闭通道}func consumer(id int, ch chan int, wg *sync.WaitGroup) {defer wg.Done()for task := range ch { // 从通道读取任务直到通道关闭  fmt.Printf("Consumer %d processing task: %d\n", id, task)  time.Sleep(2 * time.Second) // 模拟消费任务的延时 }}func main() {var wg sync.WaitGroup tasks := make(chanint, 10) // 定义缓冲区大小为10的任务通道// 启动多个消费者for i := 1; i <= 3; i++ {  wg.Add(1)go consumer(i, tasks, &wg) }// 启动生产者 wg.Add(1)go producer(tasks, &wg)// 等待所有消费者完成工作 wg.Wait() fmt.Println("All tasks completed.")}

输出：

    Produced: 1Consumer 2 processing task: 1Produced: 2Consumer 1 processing task: 2Produced: 3Consumer 3 processing task: 3Produced: 4Consumer 2 processing task: 4Produced: 5Consumer 1 processing task: 5All tasks completed.

### 一个生产者Goroutine，多个消费者Goroutine（每条消息每个消费者都会消费）

此处生产者生产的每个消息，每个消费者都会消费。 方案：

1.  我们应该设计一个 **多播机制**（广播模式），即每个任务都会被多个消费者消费。最简单的方式是使用 **复制通道**（通过多个 goroutine 消费同一个任务通道）。
    
2.  可以通过 **使用多个通道**，每个消费者都从这些通道中接收任务，或者使用 **`sync.WaitGroup`** 等方式来确保每个消费者都能够完成任务处理。
    

    package mainimport ("fmt""sync""time")func producer(channels []chan int, wg *sync.WaitGroup) {defer wg.Done() // 确保 producer 完成时通知 WaitGroup// 生产 5 个任务for i := 1; i <= 5; i++ {  fmt.Printf("Produced: %d\n", i)// 向每个通道发送任务for _, ch := range channels {   ch <- i  }  time.Sleep(time.Second) }// 所有任务发送完毕后，关闭每个通道for _, ch := range channels {close(ch) }}func consumer(id int, ch chan int, wg *sync.WaitGroup) {defer wg.Done() // 确保 consumer 完成时通知 WaitGroup// 从通道中接收任务并处理for task := range ch {  fmt.Printf("Consumer %d processing task: %d\n", id, task)  time.Sleep(2 * time.Second) // 模拟任务处理延迟 }}func main() {var wg sync.WaitGroup numConsumers := 3 channels := make([]chanint, numConsumers)// 创建多个消费者通道for i := 0; i < numConsumers; i++ {  channels[i] = make(chanint, 10) }// 启动多个消费者for i := 1; i <= numConsumers; i++ {  wg.Add(1)go consumer(i, channels[i-1], &wg) }// 启动生产者 wg.Add(1)go producer(channels, &wg)// 等待所有消费者和生产者完成工作 wg.Wait() fmt.Println("All tasks completed.")}

输出：

    Produced: 1Consumer 1 processing task: 1Consumer 2 processing task: 1Consumer 3 processing task: 1Produced: 2Produced: 3Consumer 1 processing task: 2Consumer 2 processing task: 2Consumer 3 processing task: 2Produced: 4Produced: 5Consumer 2 processing task: 3Consumer 1 processing task: 3Consumer 3 processing task: 3Consumer 1 processing task: 4Consumer 2 processing task: 4Consumer 3 processing task: 4Consumer 3 processing task: 5Consumer 2 processing task: 5Consumer 1 processing task: 5All tasks completed.

热门文章回顾

欢迎订阅我们的Cookbook知识合集，目前《**MySQL数据库**》和《Redis**数据库**》已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQl7ZWgibZwFCfq5LKkol8ld1XOU3jIiccf0u9aMI2xMLMTA1opQZgGxLDicbVZbtfsbDxEGcDN5npQ/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3863027493087100937&scene=173&sessionid=1740445291&enterid=1740445292&from_msgid=2247484754&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2bHib5IibxYuiaylKicCUqaicIgibvsrZzYyM4zfALY1DNDfx4wrHIEoGk6wA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3872358459978956805&scene=173&sessionid=1740535581&enterid=1740535582&from_msgid=2247484881&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

  

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言