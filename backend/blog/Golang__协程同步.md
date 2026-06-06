     Golang——协程同步 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

Golang——协程同步
============

原创 李歘歘 编程Cookbook 2025-04-09 09:36 山西

> 原文地址: [https://mp.weixin.qq.com/s/UoQW-rN0-UNl\_yuzNdJwZQ](https://mp.weixin.qq.com/s/UoQW-rN0-UNl_yuzNdJwZQ)

> 大家好，这里是**编程Cookbook**。本文详细介绍Golang的协程同步的实现和应用场景。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapnLrKD5vAj8tficweIiaCicqlUPdQP6nNDaLX47LLibqUQgdVJDZJEdiaV7nSZdBVeAJopuVDzgQS462lA/640?wx_fmt=png&from=appmsg)

* * *

**目录**

*   协程同步是什么？
    
*   为什么需要协程同步？
    
*   常见的协程同步机制
    
*   典型的协程同步场景
    
*   对比：\`channel\` 和 \`sync.Mutex\`, \`sync.WaitGroup\`
    
*   互斥锁控制并发顺序
    

* * *

### 协程同步是什么？

协程同步（Goroutine synchronization）是指**在多个 Goroutine 并发执行时，通过某些机制来协调它们之间的执行顺序**、共享数据访问和资源管理，从而避免数据竞争（race condition）、死锁、资源冲突等问题。同步的目的是**确保在并发程序中，多个 Goroutine 可以正确地共享数据、按预期的顺序执行任务，并且避免因为并发操作导致的不可预测行为**。

### 为什么需要协程同步？

在 Go 语言中，**Goroutine** 是一种轻量级的线程，多个 Goroutine 可能并发执行并共享资源。在并发执行时，如果没有适当的同步机制，**多个 Goroutine 可能会同时访问共享资源，导致数据不一致、程序崩溃或其他并发问题**。因此，需要同步机制来确保：

1.  **共享资源的正确访问**：避免多个 Goroutine 同时修改同一资源（如变量、数据结构等），从而导致数据竞态。
    
2.  **执行顺序的控制**：确保 Goroutine 在特定顺序下执行，满足某些逻辑条件（如等待某些任务完成）。
    
3.  **任务完成的等待**：在某些场景下，需要等待多个并发任务完成后再继续后续操作。
    

### 常见的协程同步机制

#### 互斥锁（Mutex）

互斥锁（`sync.Mutex`）用于保护共享资源，**确保同一时刻只有一个 Goroutine 能访问临界区（共享资源）**。在锁的保护下，其他 Goroutine 必须等待，直到当前 Goroutine 完成对资源的操作并释放锁。

*   **优点**：
    

*   简单易用，适合保护临界区。
    
*   避免多个 Goroutine 同时读写共享资源时的数据竞态。
    

*   **缺点**：
    

*   锁的粒度较粗，不适合高并发场景。
    
*   可能会导致死锁，尤其是当锁的使用不当时。
    

#### 读写锁（RWMutex）

`sync.RWMutex` 是一种更细粒度的锁，它**允许多个 Goroutine 同时读取共享资源，但写操作时会阻止所有其他的读取和写入操作**。适用于读多写少的场景。

*   **优点**：
    

*   适合读多写少的场景，可以允许多个 Goroutine 同时读取共享数据。
    
*   减少了锁竞争，提高了并发性能。
    

*   **缺点**：
    

*   写操作仍然是独占的，不适用于频繁写操作的场景。
    

#### 等待组（WaitGroup）

`sync.WaitGroup` 用于**等待一组 Goroutine 完成任务**。它提供了 `Add`、`Done` 和 `Wait` 方法，用来协调多个 Goroutine 的执行顺序。

*   **优点**：
    

*   非常适合等待多个并发任务的完成。
    
*   通过 `Add` 增加等待的任务数，通过 `Done` 表示任务完成，`Wait` 阻塞当前 Goroutine 直到所有任务完成。
    

*   **缺点**：
    

*   只能用于同步“任务完成”，不能用于同步临界区的访问。
    

**WaitGroup源码如下：**

    // A WaitGroup waits for a collection of goroutines to finish.// The main goroutine calls Add to set the number of// goroutines to wait for. Then each of the goroutines// runs and calls Done when finished. At the same time,// Wait can be used to block until all goroutines have finished.// A WaitGroup must not be copied after first use.type WaitGroup struct {   noCopy noCopy   // 64-bit value: high 32 bits are counter, low 32 bits are waiter count.   // 64-bit atomic operations require 64-bit alignment, but 32-bit   // compilers do not ensure it. So we allocate 12 bytes and then use   // the aligned 8 bytes in them as state, and the other 4 as storage   // for the sema.   state1 [3]uint32}

*   一个WaitGroup等待多个goroutine执行完成，main的goroutine可以调用Add()方法设置需要等待的goroutine数量，之后每一个goroutine在运行结束时调用Done()，在这段时间内，我们可以使用Wait()阻塞main的goroutine直到所有的goroutine都执行完成。
    
*   WaitGroup不能进行复制操作【struct里面有noCopy类型，禁止做值拷贝，只能通过指针来传递】，在函数中使用 `WaitGroup` 时，需要传递它的指针，即 `*sync.WaitGroup`。
    

#### 通道（Channel）

`Channel` 是 Go 的核心特性之一，它不仅用于 Goroutine 间通信，还能**通过`阻塞机制`隐式地实现同步**。通过发送和接收操作，`Channel` 可以协调多个 Goroutine 的执行，确保它们按照特定顺序进行。

*   **优点**：
    

*   通过 Channel 传递数据本身就会进行同步，使用非常灵活。
    
*   可以避免使用显式的锁（如 `sync.Mutex`）来控制并发。
    

*   **缺点**：
    

*   不适合所有场景，特别是**需要复杂同步时，可能需要更多的设计**。
    
*   需要注意死锁和缓冲区的大小等问题。
    

#### 原子操作（Atomic Operations）

`sync/atomic` 包提供了一些**原子操作，用于在多个 Goroutine 之间同步访问单个变量**。这些操作不需要使用锁，**适用于简单的计数器、标志位等场景**。

*   **优点**：
    

*   对单一变量的原子操作非常高效。
    
*   适用于计数器、标志位等简单的同步操作。
    

*   **缺点**：
    

*   **只适用于单个变量，不适合复杂的数据结构**。
    
*   操作较为低级，可能需要更多的代码来管理并发逻辑。
    

### 典型的协程同步场景

#### 1\. 保护共享数据

当多个 Goroutine 需要读写共享数据时，可以使用 `Mutex` 或 `RWMutex` 来保护数据的访问。

    package mainimport (   "fmt"   "sync"   "time")func main() {   var mu sync.Mutex   var counter int   for i := 0; i < 1000; i++ {    gofunc() {     mu.Lock()     counter++     mu.Unlock()    }()   }   time.Sleep(time.Second * 3)   fmt.Println(counter)}

说明：`time.Sleep`可以使用WaitGroup进行替代。

#### 2\. 等待多个任务完成

使用 `WaitGroup` 来等待多个并发任务完成后再继续执行后续操作。

    package mainimport ("fmt""sync")func main() {var wg sync.WaitGroupfor i := 0; i < 5; i++ {  wg.Add(1)gofunc(i int) {   defer wg.Done()   fmt.Println(i)  }(i) } wg.Wait()}

#### 3\. 协调 Goroutine 执行顺序

使用 `Channel` 来确保 Goroutine 按照特定顺序执行。

    package mainimport ("fmt""time")func main() {// 创建多个无缓冲的 Channel，用来控制 Goroutine 的顺序 step1 := make(chanstruct{}) step2 := make(chanstruct{}) step3 := make(chanstruct{})// 定义第一个 Goroutinegofunc() {  fmt.Println("Goroutine 1: Start")  time.Sleep(1 * time.Second) // 模拟工作  fmt.Println("Goroutine 1: Done")// 通知 Goroutine 2 可以开始close(step1) }()// 定义第二个 Goroutinegofunc() {// 等待 Goroutine 1 完成  <-step1  fmt.Println("Goroutine 2: Start")  time.Sleep(1 * time.Second) // 模拟工作  fmt.Println("Goroutine 2: Done")// 通知 Goroutine 3 可以开始close(step2) }()// 定义第三个 Goroutinegofunc() {// 等待 Goroutine 2 完成  <-step2  fmt.Println("Goroutine 3: Start")  time.Sleep(1 * time.Second) // 模拟工作  fmt.Println("Goroutine 3: Done")// 通知主线程结束close(step3) }()// 等待 Goroutine 3 完成 <-step3 fmt.Println("All Goroutines Finished!")}

    package mainimport ("fmt""time")func main() {// 创建多个无缓冲的 Channel，用来控制 Goroutine 的顺序 step1 := make(chanstruct{}) step2 := make(chanstruct{}) step3 := make(chanstruct{})// 定义第一个 Goroutinegofunc() {  fmt.Println("Goroutine 1: Start")  time.Sleep(1 * time.Second) // 模拟工作  fmt.Println("Goroutine 1: Done")// 通知 Goroutine 2 可以开始  step1 <- struct{}{} }()// 定义第二个 Goroutinegofunc() {// 等待 Goroutine 1 完成  <-step1  fmt.Println("Goroutine 2: Start")  time.Sleep(1 * time.Second) // 模拟工作  fmt.Println("Goroutine 2: Done")// 通知 Goroutine 3 可以开始  step2 <- struct{}{} }()// 定义第三个 Goroutinegofunc() {// 等待 Goroutine 2 完成  <-step2  fmt.Println("Goroutine 3: Start")  time.Sleep(1 * time.Second) // 模拟工作  fmt.Println("Goroutine 3: Done")// 通知主线程结束  step3 <- struct{}{} }()// 等待 Goroutine 3 完成 <-step3 fmt.Println("All Goroutines Finished!")}

这两个代码的主要区别在于如何实现 Goroutine 之间的同步信号传递：一个使用 `close()` 关闭通道，另一个使用 `<-chan` 来发送信号。

1.  **使用 `close` 通道**：
    

*   `close(stepX)` 通知接收方，通道不再发送任何数据。这意味着接收方在收到数据后，可以认为没有更多的工作需要处理。
    
*   这种方式适用于需要明确表示“结束”或“没有更多数据”的场景。
    

3.  **使用 `<-stepX` 信号传递**：
    

*   `stepX <- struct{}{}` 用来传递一个信号，通常是通过发送一个空的结构体。接收方通过 `<-stepX` 等待信号，表示前一个 Goroutine 已经完成，可以继续执行。
    
*   这种方式更常见用于同步 Goroutine 之间的顺序执行，它不表示“结束”，只是简单的通知和同步（当然，从资源管理和代码规范的角度来看，使用完channel后，还需要close channel）。
    

> **总结：**
> 
> *   通常在**有缓冲的通道**或**多个接收者**的情况下，关闭通道的意义更大，因为接收者可能需要知道什么时候没有更多的数据，或者什么时候发送者不再发送数据。这种channel如果未关闭，可能导致它们在垃圾回收机制中未被及时回收。
>     
> *   在当前的场景下（**无缓冲通道**、每个通道仅用于同步信号），**没有关闭通道也不会影响程序的正确性**。Go 的垃圾回收机制会自动处理那些不再使用的对象和数据结构，包括通道。所以即使没有显式关闭通道，程序结束时，未关闭的通道也会被垃圾回收。
>     

当然，最好在使用 `<-chan` 来发送信号后强制关闭通道，如下：

    package mainimport ("fmt""time")func main() {// 创建多个无缓冲的 Channel，用来控制 Goroutine 的顺序 step1 := make(chanstruct{}) step2 := make(chanstruct{}) step3 := make(chanstruct{})// 定义第一个 Goroutinegofunc() {  fmt.Println("Goroutine 1: Start")  time.Sleep(1 * time.Second) // 模拟工作  fmt.Println("Goroutine 1: Done")// 通知 Goroutine 2 可以开始  step1 <- struct{}{}// 关闭 step1 通道，表示没有更多信号close(step1) }()// 定义第二个 Goroutinegofunc() {// 等待 Goroutine 1 完成  <-step1  fmt.Println("Goroutine 2: Start")  time.Sleep(1 * time.Second) // 模拟工作  fmt.Println("Goroutine 2: Done")// 通知 Goroutine 3 可以开始  step2 <- struct{}{}// 关闭 step2 通道，表示没有更多信号close(step2) }()// 定义第三个 Goroutinegofunc() {// 等待 Goroutine 2 完成  <-step2  fmt.Println("Goroutine 3: Start")  time.Sleep(1 * time.Second) // 模拟工作  fmt.Println("Goroutine 3: Done")// 通知主线程结束  step3 <- struct{}{}// 关闭 step3 通道，表示没有更多信号close(step3) }()// 等待 Goroutine 3 完成 <-step3 fmt.Println("All Goroutines Finished!")}

channel同步执行Goroutine请参考后续文章：《Golang——并发控制》

#### 4\. 原子操作

使用 `atomic` 来实现对单个变量的原子操作，如计数器的增加，但是是无序的。

    package mainimport ("fmt""sync""sync/atomic")func main() {var count int32var wg sync.WaitGroup// 创建10个 Goroutine 来增加计数器for i := 0; i < 10; i++ {  wg.Add(1)gofunc(i int) {   defer wg.Done()   // 使用 atomic 对 count 进行原子增加   atomic.AddInt32(&count, 1)   // 打印当前的数字   fmt.Println(i)  }(i) }// 等待所有 Goroutine 完成 wg.Wait()// 输出最终的 count 值 fmt.Println("Final count:", count)}

### 对比：`channel` 和 `sync.Mutex`, `sync.WaitGroup`

*   **`channel`**：更灵活，能够传递数据并同步**控制执行顺序**。通常用于需要**显式控制执行顺序的场景**，比如一个任务完成后通知另一个任务。
    
*   **`sync.Mutex` 和 `sync.RWMutex`**：主要用于**同步对共享资源的访问**，**无法直接控制 Goroutine 的执行顺序**。
    
*   **`sync.WaitGroup`**：用于**等待多个 Goroutine 完成**，可以**确保所有 Goroutine 都完成**后再执行下一步，但**它不控制 Goroutine 的执行顺序**。
    

使用channel可以控制执行顺序，当然也可只使用 `sync.Mutex` 或 `sync.RWMutex`，`sync.WaitGroup` 来控制 Goroutine 的执行顺序，只不过没有channel那么优雅，参考下节。

### 互斥锁控制并发顺序

如果单独使用 `sync.Mutex` 或 `sync.RWMutex` 和 `sync.WaitGroup` 来实现 Goroutine 顺序打印 0 到 9，需要巧妙地利用 `sync.Mutex` 或 `sync.RWMutex` 来确保 Goroutine 按顺序执行。

#### 使用互斥锁和`sync.WaitGroup`实现Goroutine 控制顺序

我们可以通过 `sync.Mutex` 来实现一个基本的锁机制，确保每次只有一个 Goroutine 在执行，并按顺序打印数字。

    package mainimport ("fmt""sync")func main() {var mu sync.Mutex//  var mu sync.RWMutexvar wg sync.WaitGroup counter := 0// 使用 Mutex 来控制顺序打印for i := 0; i < 10; i++ {  wg.Add(1)gofunc(i int) {   defer wg.Done()   // 控制顺序打印   mu.Lock()   // 这里使用 counter 来确保按顺序执行   for counter != i {    mu.Unlock()    mu.Lock()   }   // 打印当前数字   fmt.Println(i)   counter++   mu.Unlock()  }(i) } wg.Wait() // 等待所有 Goroutine 执行完毕}

#### 解释

*   我们使用 `sync.Mutex` 来保护共享变量 `counter`，确保每个 Goroutine 在它轮到执行时才会打印。
    
*   `counter` 用于跟踪已经执行的顺序，`mu.Lock()` 和 `mu.Unlock()` 确保只有一个 Goroutine 可以进入临界区。
    
*   `for counter != i` 的检查保证每个 Goroutine 在它的数字到达时才开始执行。 通过检查 `counter` 的值来判断是否轮到自己执行。
    
*   `sync.WaitGroup` 用于等待所有 Goroutine 执行完毕。
    

热门文章回顾

欢迎订阅我们的Cookbook知识合集，目前《**MySQL数据库**》和《Redis**数据库**》已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQl7ZWgibZwFCfq5LKkol8ld1XOU3jIiccf0u9aMI2xMLMTA1opQZgGxLDicbVZbtfsbDxEGcDN5npQ/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3863027493087100937&scene=173&sessionid=1740445291&enterid=1740445292&from_msgid=2247484754&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2bHib5IibxYuiaylKicCUqaicIgibvsrZzYyM4zfALY1DNDfx4wrHIEoGk6wA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3872358459978956805&scene=173&sessionid=1740535581&enterid=1740535582&from_msgid=2247484881&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言