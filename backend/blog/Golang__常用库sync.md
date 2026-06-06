     Golang——常用库sync \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

Golang——常用库sync
===============

原创 李歘歘 编程Cookbook 2025-04-13 09:50 山西

> 原文地址: [https://mp.weixin.qq.com/s/bG0JM8\_mCcnK9TfaTkm9tg](https://mp.weixin.qq.com/s/bG0JM8_mCcnK9TfaTkm9tg)

> 大家好，这里是**编程Cookbook**。本文详细介绍Golang的常用库sync，提供了一系列工具来处理 **并发编程** 中的同步问题。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapnLrKD5vAj8tficweIiaCicqlUQWQBibzmtEMvJZeicvVXAj4FWVhLdm9wCVf17MIABI7OMFBEpeQhINFg/640?wx_fmt=png&from=appmsg)

* * *

**目录**

*   1\. \`sync.Mutex\` - 互斥锁
    
*   2\. \`sync.RWMutex\` - 读写锁
    
*   3\. \`sync.WaitGroup\` - 等待组
    
*   4\. \`sync.Once\` - 单次执行
    
*   5\. \`sync.Cond\` - 条件变量
    
*   6\. \`sync.Pool\` - 对象复用池
    
*   7\. sync.Map（并发安全的 Map）
    
*   8\. 原子操作（sync/atomic）
    
*   9\. 信号量（基于 channel 实现）
    
*   10\. 自旋锁（sync.Mutex 变体）
    
*   总结
    

* * *

`sync` 是 Go 标准库中的并发同步包，提供了一系列工具来处理 **并发编程** 中的同步问题。`sync`包主要用于管理多个 goroutine 之间的共享资源访问，确保程序的正确性和线程安全。

### 1. `sync.Mutex` \- 互斥锁

*   **作用**：用于保护共享资源，保证同一时刻只有一个 goroutine 能访问临界区代码，避免竞态条件（Race Condition）。
    
*   **两个方法**：
    

*   `Lock()`：获取锁，如果锁已经被其他 goroutine 获取，当前 goroutine 会阻塞。
    
*   `Unlock()`：释放锁。
    

**示例代码**：

    package mainimport ("fmt""sync")var counter intvar mutex sync.Mutexfunc worker(wg *sync.WaitGroup) {defer wg.Done()for i := 0; i < 1000; i++ {  mutex.Lock()   // 获取锁  counter++      // 临界区：访问共享变量  mutex.Unlock() // 释放锁 }}func main() {var wg sync.WaitGroupfor i := 0; i < 5; i++ {  wg.Add(1)go worker(&wg) } wg.Wait() fmt.Println("Counter:", counter) // 输出：Counter: 5000}

**说明**：

*   使用 `sync.Mutex` 锁定共享资源访问。
    
*   `counter` 在多个 goroutine 并发执行时是安全的，最终输出结果为 5000。
    

* * *

### 2. `sync.RWMutex` \- 读写锁

*   **作用**：区分读和写的操作：
    

*   多个 goroutine 可以同时读取（并发读）。
    
*   写操作会独占锁（互斥写），阻塞其他读和写操作。
    

*   **方法**：
    

*   `RLock()` / `RUnlock()`：获取/释放读锁。
    
*   `Lock()` / `Unlock()`：获取/释放写锁。
    

**示例代码**：

    package mainimport ("fmt""sync""time")var data intvar rwMutex sync.RWMutexfunc readData(id int, wg *sync.WaitGroup) {defer wg.Done() rwMutex.RLock() fmt.Printf("Reader %d: Read data %d\n", id, data) time.Sleep(time.Millisecond * 10) rwMutex.RUnlock()}func writeData(id int, wg *sync.WaitGroup) {defer wg.Done() rwMutex.Lock() data += 1 fmt.Printf("Writer %d: Wrote data %d\n", id, data) time.Sleep(time.Millisecond * 10) rwMutex.Unlock()}func main() {var wg sync.WaitGroupfor i := 1; i <= 3; i++ {  wg.Add(1)go writeData(i, &wg) // 写操作 }for i := 1; i <= 5; i++ {  wg.Add(1)go readData(i, &wg) // 读操作 } wg.Wait()}

**说明**：

*   读写锁允许多个读操作同时进行，但写操作是独占的，其他读写操作会被阻塞。
    

* * *

### 3. `sync.WaitGroup` \- 等待组

*   **作用**：用于等待一组 goroutine 完成。
    
*   **方法**：
    

*   `Add(n)`：增加等待的 goroutine 计数。
    
*   `Done()`：完成一个 goroutine 的计数。
    
*   `Wait()`：阻塞，直到计数为 0。
    

**示例代码**：

    package mainimport ("fmt""sync")func worker(id int, wg *sync.WaitGroup) {defer wg.Done() fmt.Printf("Worker %d is working\n", id)}func main() {var wg sync.WaitGroupfor i := 1; i <= 5; i++ {  wg.Add(1)go worker(i, &wg) } wg.Wait() fmt.Println("All workers finished")}

**说明**：

*   `wg.Add(1)` 表示增加一个等待的 goroutine。
    
*   `defer wg.Done()` 表示 goroutine 完成时减少计数。
    
*   `wg.Wait()` 阻塞主线程，直到所有计数为 0。
    

* * *

### 4. `sync.Once` \- 单次执行

*   **作用**：确保某个操作（如初始化）只执行一次，常用的 **close channel** 。
    
*   **方法**：
    

*   `Do(f func())`：只会执行一次 `f`，无论有多少个 goroutine 调用。
    

**示例代码**：

    package mainimport ("fmt""sync")var once sync.Oncefunc initialize() { fmt.Println("Initializing...")}func worker(id int, wg *sync.WaitGroup) {defer wg.Done() once.Do(initialize) // 确保 initialize 只执行一次 fmt.Printf("Worker %d is working\n", id)}func main() {var wg sync.WaitGroupfor i := 1; i <= 5; i++ {  wg.Add(1)go worker(i, &wg) } wg.Wait()}

**说明**：

*   `sync.Once` 确保 `initialize` 函数只执行一次，即使有多个 goroutine 调用它。
    

* * *

### 5. `sync.Cond` \- 条件变量

*   **作用**：在 goroutine 间通过条件变量进行信号通信。
    
*   **常用方法**：
    

*   `Wait()`：等待条件满足。
    
*   `Signal()`：唤醒一个等待的 goroutine。
    
*   `Broadcast()`：唤醒所有等待的 goroutine。
    

**示例代码**：

    package mainimport ("fmt""sync""time")var ready boolvar cond = sync.NewCond(&sync.Mutex{})func worker(id int, wg *sync.WaitGroup) {defer wg.Done() cond.L.Lock()for !ready {  cond.Wait() // 等待条件满足 } cond.L.Unlock() fmt.Printf("Worker %d is working\n", id)}func main() {var wg sync.WaitGroupfor i := 1; i <= 3; i++ {  wg.Add(1)go worker(i, &wg) } time.Sleep(time.Second) cond.L.Lock() ready = true cond.Broadcast() // 唤醒所有等待的 goroutine cond.L.Unlock() wg.Wait()}

**说明**：

*   `sync.Cond` 用于等待条件满足。
    
*   `Signal()` 唤醒一个等待 goroutine，`Broadcast()` 唤醒所有等待的 goroutine。
    

* * *

### 6. `sync.Pool` \- 对象复用池

*   **作用**：用于缓存临时对象，减少内存分配次数，提升性能。
    
*   **常用方法**：
    

*   `Get()`：获取对象。如果存储了多个对象，`Get` 获取哪个对象是 **不确定的**，没有特定的顺序。
    
*   `Put()`：放回对象。
    

**示例代码**：

    package mainimport ("fmt""sync")var pool = sync.Pool{ New: func() interface{} {return"new object" },}func main() { obj := pool.Get() fmt.Println(obj) // 输出：new object pool.Put("reused object") fmt.Println(pool.Get()) // 输出：reused object}

**说明**：

*   `sync.Pool` 可以复用对象，减少垃圾回收压力。
    
*   如果池中没有对象，会调用 `New` 创建新对象 `new object` 。
    

* * *

### 7\. sync.Map（并发安全的 Map）

**作用：**

*   `sync.Map` 是 Go 1.9 引入的并发安全的 Map，用于多协程环境下读写共享数据。
    
*   相比普通的 `map`，`sync.Map` 内部实现了同步机制，避免了竞态条件。
    

**特点：**

*   **性能优化**：适用于读取多、写入少的场景。
    
*   **并发安全**：支持多协程同时读写。
    
*   **与普通 map 区别**：不需要显式加锁，`sync.Map` 提供了专门的方法。
    

**方法：**

*   **`Store(key, value)`**：存储键值对。
    
*   **`Load(key)`**：获取对应的值。
    
*   **`Delete(key)`**：删除键值对。
    
*   **`Range(f func(key, value))`**：遍历 Map 中的所有键值对。
    
*   **`LoadOrStore(key, value)`**：如果键已存在，返回对应的值；不存在则存储新值。
    

**示例代码：**

    package mainimport ("fmt""sync")func main() {var m sync.Map// 存储值 m.Store("key1", "value1") m.Store("key2", "value2")// 加载值if val, ok := m.Load("key1"); ok {  fmt.Println("key1:", val) // 输出: key1: value1 }// 遍历所有键值对 m.Range(func(key, value interface{}) bool {  fmt.Println(key, ":", value)returntrue })// 删除键 m.Delete("key1")if _, ok := m.Load("key1"); !ok {  fmt.Println("key1 已删除") }}

**使用场景：**

*   并发访问共享的键值数据，且读多写少。
    
*   在高并发情况下替代标准 `map` 避免手动加锁。
    

* * *

### 8\. 原子操作（sync/atomic）

**作用：**

*   `sync/atomic` 提供了一组底层的原子操作，用于对整数、指针和其他变量进行原子级别的读写操作。
    
*   原子操作是并发安全的，避免了竞态条件，不需要加锁。
    

**常用方法：**

*   **`AddInt32` / `AddInt64`**：对整数执行加法操作。
    
*   **`LoadInt32` / `LoadInt64`**：读取整数的值。
    
*   **`StoreInt32` / `StoreInt64`**：设置整数的值。
    
*   **`CompareAndSwapInt32`**：比较并交换值，CAS 操作。
    
*   **`SwapInt32` / `SwapInt64`**：交换值。
    

**示例代码：**

    package mainimport ("fmt""sync""sync/atomic")func main() {var counter int32 = 0var wg sync.WaitGroupfor i := 0; i < 10; i++ {  wg.Add(1)gofunc() {   defer wg.Done()   for j := 0; j < 1000; j++ {    atomic.AddInt32(&counter, 1) // 原子加 1   }  }() } wg.Wait() fmt.Println("Counter:", counter) // 输出: Counter: 10000}

**使用场景：**

*   在高并发场景下实现简单的计数器或标志位。
    
*   用于替代互斥锁（`sync.Mutex`）以提升性能。
    

* * *

### 9\. 信号量（基于 channel 实现）

Go 并没有内置的信号量类型，但可以通过 **`channel`** 实现类似信号量的机制，限制并发协程的数量。

**示例代码：**

    package mainimport ("fmt""sync""time")func worker(id int, sem chan struct{}, wg *sync.WaitGroup) {defer wg.Done()// 获取信号量 sem <- struct{}{} fmt.Printf("Worker %d is working...\n", id) time.Sleep(time.Second)// 释放信号量 <-sem}func main() {var wg sync.WaitGroup sem := make(chanstruct{}, 3) // 信号量，最多允许 3 个并发协程for i := 1; i <= 10; i++ {  wg.Add(1)go worker(i, sem, &wg) } wg.Wait() fmt.Println("All workers finished")}

**说明：**

*   `sem` 是一个大小为 3 的 channel，用于控制同时运行的 goroutine 数量。
    
*   当信号量已满，新的协程会阻塞，直到有信号量被释放。
    

**使用场景：**

*   控制并发协程的最大数量，避免系统资源耗尽。
    

* * *

### 10\. 自旋锁（sync.Mutex 变体）

Go 官方标准库没有提供自旋锁（Spin Lock），但可以通过自定义实现。自旋锁会在获取锁时不断尝试，不释放 CPU 时间片，适用于**锁占用时间非常短**的场景。

**示例实现**：

    package mainimport ("fmt""runtime""sync""sync/atomic")type SpinLock struct { flag int32}func (sl *SpinLock) Lock() {for !atomic.CompareAndSwapInt32(&sl.flag, 0, 1) {  runtime.Gosched() // 让出 CPU }}func (sl *SpinLock) Unlock() { atomic.StoreInt32(&sl.flag, 0)}func main() {var lock SpinLockvar counter intvar wg sync.WaitGroupfor i := 0; i < 5; i++ {  wg.Add(1)gofunc() {   defer wg.Done()   lock.Lock()   counter++   lock.Unlock()  }() } wg.Wait() fmt.Println("Counter:", counter) // 输出：Counter: 5}

**说明**：

*   自旋锁会反复检查锁状态，适合锁时间极短的场景。
    
*   不释放 CPU 时间片可能导致资源浪费。
    

* * *

### 总结

`sync` 包提供了多种并发控制机制，主要包括：

1.  **锁**：`sync.Mutex` 和 `sync.RWMutex`。
    
2.  **等待组**：`sync.WaitGroup`。
    
3.  **单次执行**：`sync.Once`。
    
4.  **条件变量**：`sync.Cond`。
    
5.  **对象池**：`sync.Pool`。
    
6.  **并发安全的 Map**：`sync.Map`。
    
7.  **原子操作**：`sync/atomic`。
    
8.  **信号量**：基于 `channel` 实现。
    
9.  **自旋锁**：自定义实现，适合锁时间极短的场景。
    

  

热门文章回顾

欢迎订阅我们的Cookbook知识合集，目前《**MySQL数据库**》和《Redis**数据库**》已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQl7ZWgibZwFCfq5LKkol8ld1XOU3jIiccf0u9aMI2xMLMTA1opQZgGxLDicbVZbtfsbDxEGcDN5npQ/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3863027493087100937&scene=173&sessionid=1740445291&enterid=1740445292&from_msgid=2247484754&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2bHib5IibxYuiaylKicCUqaicIgibvsrZzYyM4zfALY1DNDfx4wrHIEoGk6wA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3872358459978956805&scene=173&sessionid=1740535581&enterid=1740535582&from_msgid=2247484881&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

  

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言