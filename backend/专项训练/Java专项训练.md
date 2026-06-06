# Java 专项训练 40 道单选题（含答案+解析）
## 第 1 题
下列关于 Java 语言的特点，描述错误的是（）
A. 跨平台性
B. 面向对象
C. 指针操作
D. 自动垃圾回收

**答案：C**
**解析**：Java 无指针概念，通过引用操作对象，具备跨平台、面向对象、自动GC特性。

---

## 第 2 题
Java 程序的入口方法是（）
A. `public static void main()`
B. `public void main()`
C. `static void main()`
D. `public static void main(String[] args)`

**答案：D**
**解析**：Java 程序固定入口：`public static void main(String[] args)`。

---

## 第 3 题
下列属于 Java 基本数据类型的是（）
A. String
B. Integer
C. boolean
D. Object

**答案：C**
**解析**：8大基本类型：byte/short/int/long/float/double/char/boolean；其余为引用类型。

---

## 第 4 题
`int` 类型在 Java 中占用字节数是（）
A. 1
B. 2
C. 4
D. 8

**答案：C**
**解析**：int 固定占4字节（32位），取值范围：-2^31 ~ 2^31-1。

---

## 第 5 题
下列变量命名符合 Java 规范的是（）
A. 123abc
B. $name
C. class
D. _age123

**答案：D**
**解析**：变量不能以数字开头、不能是关键字，可以下划线/字母/$开头。

---

## 第 6 题
在 Java 中，`==` 对于引用类型的作用是（）
A. 比较值内容
B. 比较内存地址
C. 比较类型
D. 比较长度

**答案：B**
**解析**：`==` 比较基本类型是值，比较引用类型是**对象内存地址**。

---

## 第 7 题
判断字符串内容相等应使用（）
A. ==
B. equals()
C. compare()
D. isEqual()

**答案：B**
**解析**：字符串内容比较必须用 `equals()`，`==` 比较地址。

---

## 第 8 题
下列语句能正确创建数组的是（）
A. `int arr[] = new int[5];`
B. `int arr[5] = new int[];`
C. `int arr = new int[5];`
D. `arr[] = new int[5];`

**答案：A**
**解析**：Java 数组定义格式：`类型[] 变量名 = new 类型[长度]`。

---

## 第 9 题
循环结构中，`break` 关键字的作用是（）
A. 跳过本次循环
B. 终止当前循环
C. 继续下一次循环
D. 结束程序

**答案：B**
**解析**：break 跳出循环/switch；continue 跳过本次循环。

---

## 第 10 题
`switch` 语句不支持的数据类型是（）
A. int
B. char
C. String
D. long

**答案：D**
**解析**：switch 支持：byte/short/int/char/String/枚举，不支持 long/float/double。

---

## 第 11 题
Java 中方法的重载要求是（）
A. 方法名相同，参数列表不同
B. 方法名相同，返回值不同
C. 方法名不同，参数相同
D. 方法名不同，返回值不同

**答案：A**
**解析**：重载：同一类中，方法名相同，参数个数/类型/顺序不同。

---

## 第 12 题
下列关于构造方法说法正确的是（）
A. 必须有返回值
B. 方法名与类名完全一致
C. 可以用 static 修饰
D. 手动调用执行

**答案：B**
**解析**：构造方法无返回值、名与类名相同，创建对象时自动调用。

---

## 第 13 题
`private` 修饰的成员访问范围是（）
A. 同一个类
B. 同一个包
C. 子类
D. 任意位置

**答案：A**
**解析**：private 仅本类可见；public 全局；protected 子类+包；default 包。

---

## 第 14 题
Java 继承使用的关键字是（）
A. implement
B. extends
C. import
D. static

**答案：B**
**解析**：类继承用 `extends`；接口实现用 `implements`。

---

## 第 15 题
Java 支持的继承关系是（）
A. 单继承
B. 多继承
C. 单+多继承
D. 无继承

**答案：A**
**解析**：Java 类**单继承**，可实现多个接口。

---

## 第 16 题
方法重写（Override）发生在（）
A. 同类中
B. 父子类中
C. 不同包无关类
D. 接口中

**答案：B**
**解析**：重写：子类重写父类方法，方法签名完全一致。

---

## 第 17 题
`final` 修饰类的作用是（）
A. 类不能被实例化
B. 类不能被继承
C. 类不能被修改
D. 类为抽象类

**答案：B**
**解析**：final 类：不可继承；final 方法：不可重写；final 变量：常量。

---

## 第 18 题
抽象类使用的关键字是（）
A. abstract
B. interface
C. final
D. static

**答案：A**
**解析**：抽象类：`abstract class`；抽象方法无方法体。

---

## 第 19 题
接口中方法默认修饰符是（）
A. public abstract
B. private
C. protected
D. static

**答案：A**
**解析**：JDK8前接口方法默认为 `public abstract`。

---

## 第 20 题
下列关于接口说法正确的是（）
A. 可以实例化
B. 可以有构造方法
C. 可以多实现
D. 可以有普通方法

**答案：C**
**解析**：接口不能实例化，一个类可实现多个接口。

---

## 第 21 题
`ArrayList` 底层数据结构是（）
A. 数组
B. 链表
C. 哈希表
D. 树

**答案：A**
**解析**：ArrayList 底层是**动态数组**，查询快、增删慢。

---

## 第 22 题
`LinkedList` 底层数据结构是（）
A. 数组
B. 双向链表
C. 哈希表
D. 队列

**答案：B**
**解析**：LinkedList 底层双向链表，增删快、查询慢。

---

## 第 23 题
下列集合允许 key 为 null 的是（）
A. HashMap
B. Hashtable
C. TreeMap
D. ConcurrentHashMap

**答案：A**
**解析**：HashMap 允许 key/value 为 null；Hashtable 不允许。

---

## 第 24 题
Set 集合的特点是（）
A. 有序可重复
B. 无序不可重复
C. 有序不可重复
D. 无序可重复

**答案：B**
**解析**：Set 无序、元素不可重复，基于 hashCode+equals 去重。

---

## 第 25 题
增强 for 循环遍历集合的格式是（）
A. `for(Object obj : list)`
B. `for(int i=0;i<list.length;i++)`
C. `for(Object obj in list)`
D. `foreach(list)`

**答案：A**
**解析**：增强for：`for(元素类型 变量 : 集合/数组)`。

---

## 第 26 题
Java 异常的父类是（）
A. Throwable
B. Exception
C. Error
D. RuntimeException

**答案：A**
**解析**：所有异常/错误顶层父类：Throwable；Exception 异常，Error 错误。

---

## 第 27 题
下列属于运行时异常的是（）
A. IOException
B. NullPointerException
C. ClassNotFoundException
D. SQLException

**答案：B**
**解析**：NullPointerException 空指针，属于运行时异常（RuntimeException）。

---

## 第 28 题
捕获异常使用的关键字是（）
A. try-catch
B. throw
C. throws
D. finally

**答案：A**
**解析**：try 包裹代码，catch 捕获异常。

---

## 第 29 题
`finally` 代码块的执行特点是（）
A. 出现异常才执行
B. 无论是否异常都会执行
C. 不异常才执行
D. 永远不执行

**答案：B**
**解析**：finally 无论是否发生异常、是否 return，都会执行。

---

## 第 30 题
手动抛出异常使用（）
A. throw
B. throws
C. try
D. catch

**答案：A**
**解析**：throw 手动抛异常对象；throws 方法声明异常。

---

## 第 31 题
Java 中多线程实现方式不包括（）
A. 继承 Thread
B. 实现 Runnable
C. 实现 Callable
D. 继承 Object

**答案：D**
**解析**：多线程三种方式：Thread、Runnable、Callable。

---

## 第 32 题
启动线程使用的方法是（）
A. run()
B. start()
C. execute()
D. init()

**答案：B**
**解析**：start() 启动线程；run() 只是普通方法调用。

---

## 第 33 题
`synchronized` 关键字的作用是（）
A. 线程同步
B. 线程中断
C. 线程休眠
D. 线程销毁

**答案：A**
**解析**：synchronized 加锁，保证线程安全、同步执行。

---

## 第 34 题
`Thread.sleep(1000)` 作用是（）
A. 线程休眠1秒
B. 线程等待1秒
C. 线程运行1秒
D. 线程阻塞永久

**答案：A**
**解析**：sleep(毫秒)，休眠1000ms=1秒，不释放锁。

---

## 第 35 题
IO 流中，字节流的父类是（）
A. InputStream/OutputStream
B. Reader/Writer
C. File
D. String

**答案：A**
**解析**：字节流：InputStream/OutputStream；字符流：Reader/Writer。

---

## 第 36 题
处理中文不乱码，推荐使用（）
A. 字节流
B. 字符流
C. 二进制流
D. 文件流

**答案：B**
**解析**：字符流（Reader/Writer）专门处理文本，避免中文乱码。

---

## 第 37 题
`this` 关键字的含义是（）
A. 当前类对象
B. 父类对象
C. 全局对象
D. 静态对象

**答案：A**
**解析**：this 代表**当前对象**；super 代表父类对象。

---

## 第 38 题
`static` 修饰的成员属于（）
A. 对象
B. 类
C. 方法
D. 局部

**答案：B**
**解析**：static 属于类，所有对象共享，优先加载。

---

## 第 39 题
Java 中包（package）的作用是（）
A. 分类管理类
B. 修饰变量
C. 继承类
D. 实现接口

**答案：A**
**解析**：包用于类的分类管理、避免类名冲突。

---

## 第 40 题
下列关于 JVM、JRE、JDK 关系正确的是（）
A. JDK 包含 JRE，JRE 包含 JVM
B. JVM 包含 JRE，JRE 包含 JDK
C. JRE 包含 JDK，JDK 包含 JVM
D. 三者独立无关

**答案：A**
**解析**：JDK（开发）> JRE（运行）> JVM（虚拟机）。

---

