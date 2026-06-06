# Python 专项训练 40 道单选题
（题目+选项+答案+解析，Markdown 格式）

---

## 第 1 题
Python 中定义函数的关键字是（）
A. func
B. def
C. function
D. define

**答案：B**
**解析**：Python 使用 `def` 定义函数。

---

## 第 2 题
下列哪个不是 Python 基本数据类型（）
A. int
B. float
C. char
D. str

**答案：C**
**解析**：Python 没有单独 char 类型，单个字符也是字符串。

---

## 第 3 题
Python 中表示注释，正确的是（）
A. // 注释
B. /* 注释 */
C. # 注释
D. -- 注释

**答案：C**
**解析**：单行注释用 `#`，多行可用三引号。

---

## 第 4 题
Python 中，变量赋值语句正确的是（）
A. int a = 10
B. a := 10
C. a = 10
D. 10 = a

**答案：C**
**解析**：Python 变量无需声明类型，直接赋值。

---

## 第 5 题
以下哪个是 Python 合法的标识符（）
A. 123abc
B. class
C. _name123
D. abc-def

**答案：C**
**解析**：不能数字开头、不能是关键字、不能含特殊符号。

---

## 第 6 题
Python 中，比较相等使用（）
A. =
B. ==
C. ===
D. .equals()

**答案：B**
**解析**：`==` 判断值相等，`=` 是赋值。

---

## 第 7 题
Python 中，列表（list）的定义符号是（）
A. ()
B. []
C. {}
D. <>

**答案：B**
**解析**：列表 `[]`，元组 `()`，字典 `{}`。

---

## 第 8 题
Python 中，元组（tuple）的特点是（）
A. 可修改
B. 不可变
C. 键值对
D. 自动去重

**答案：B**
**解析**：元组一旦创建不可修改，是不可变类型。

---

## 第 9 题
Python 中，字典（dict）的结构是（）
A. 有序列表
B. 键值对
C. 不可变序列
D. 自动去重集合

**答案：B**
**解析**：字典以 key-value 形式存储。

---

## 第 10 题
Python 中，集合（set）的特点是（）
A. 有序可重复
B. 无序不重复
C. 有序不重复
D. 无序可重复

**答案：B**
**解析**：集合自动去重，无序。

---

## 第 11 题
Python 中，for 循环遍历列表的语法是（）
A. for i in list:
B. for (i=0;i<len;i++)
C. foreach item in list
D. for each list

**答案：A**
**解析**：Python 迭代直接用 `for x in iterable:`。

---

## 第 12 题
Python 中，多分支条件结构使用（）
A. switch case
B. if elseif else
C. if elif else
D. select case

**答案：C**
**解析**：Python 用 `if/elif/else`，无 switch。

---

## 第 13 题
Python 中，跳出整个循环的关键字是（）
A. break
B. continue
C. exit
D. pass

**答案：A**
**解析**：break 跳出循环；continue 跳过本次。

---

## 第 14 题
Python 中，什么语句什么都不做，用作占位（）
A. pass
B. None
C. skip
D. empty

**答案：A**
**解析**：`pass` 是空语句，保证语法完整。

---

## 第 15 题
Python 中，函数返回值用哪个关键字（）
A. return
B. yield
C. back
D. result

**答案：A**
**解析**：return 返回结果并结束函数。

---

## 第 16 题
Python 中，可变长度参数（位置参数）使用（）
A. *args
B. **kwargs
C. ...
D. param[]

**答案：A**
**解析**：`*args` 接收多个位置参数，元组形式。

---

## 第 17 题
Python 中，关键字参数使用（）
A. *args
B. **kwargs
C. &param
D. param{}

**答案：B**
**解析**：`**kwargs` 接收关键字参数，字典形式。

---

## 第 18 题
Python 中，打开文件的函数是（）
A. file()
B. open()
C. read()
D. load()

**答案：B**
**解析**：`open(path, mode)` 打开文件。

---

## 第 19 题
Python 中，列表追加元素的方法是（）
A. add()
B. push()
C. append()
D. insertLast()

**答案：C**
**解析**：`list.append(x)` 在末尾添加元素。

---

## 第 20 题
Python 中，异常捕获使用（）
A. try-except
B. try-catch
C. error-handle
D. if-else

**答案：A**
**解析**：Python 异常捕获结构 `try/except/finally`。

---

## 第 21 题
Python 中，模块导入关键字是（）
A. import
B. include
C. require
D. using

**答案：A**
**解析**：`import module` 或 `from ... import ...`。

---

## 第 22 题
Python 中，判断变量类型使用（）
A. typeof
B. type
C. instance
D. getType

**答案：B**
**解析**：`type(x)` 返回对象类型。

---

## 第 23 题
Python 中，判断是否是某个类的实例用（）
A. isinstance
B. type
C. class
D. instance

**答案：A**
**解析**：`isinstance(obj, cls)` 判断继承关系也成立。

---

## 第 24 题
Python 中，字符串格式化不支持的是（）
A. %
B. str.format()
C. f-string
D. ${}

**答案：D**
**解析**：Python 无 `${}` 格式，这是 JS 语法。

---

## 第 25 题
Python 中，切片 `s[1:4]` 表示（）
A. 下标 1、2、3
B. 下标 1、2、3、4
C. 下标 0、1、2、3
D. 下标 2、3、4

**答案：A**
**解析**：左闭右开，包含 start，不包含 end。

---

## 第 26 题
Python 中，`range(1,5)` 生成的序列是（）
A. 1,2,3,4
B. 1,2,3,4,5
C. 0,1,2,3
D. 0,1,2,3,4

**答案：A**
**解析**：range 同样左闭右开。

---

## 第 27 题
Python 中，类的定义关键字是（）
A. class
B. struct
C. object
D. type

**答案：A**
**解析**：`class 类名:` 定义类。

---

## 第 28 题
Python 类中，构造方法名为（）
A. new
B. init
C. __init__
D. __new__

**答案：C**
**解析**：`__init__(self)` 是初始化构造方法。

---

## 第 29 题
Python 类方法中，第一个参数通常是（）
A. this
B. self
C. cls
D. me

**答案：B**
**解析**：实例方法第一个参数必须是 `self`。

---

## 第 30 题
Python 中，实现继承的语法是（）
A. class A(B):
B. class A extends B:
C. class A : B
D. class A inherit B

**答案：A**
**解析**：括号内写父类名实现继承。

---

## 第 31 题
Python 中，列表推导式正确的是（）
A. [x for x in range(10)]
B. (x for x in range(10))
C. {x for x in range(10)}
D. [x in range(10) for x]

**答案：A**
**解析**：列表推导式用 `[]`，简洁生成列表。

---

## 第 32 题
Python 中，`None` 的含义是（）
A. 0
B. 空字符串
C. 空值/不存在
D. 错误

**答案：C**
**解析**：None 是空对象，不等于 0 或 ""。

---

## 第 33 题
Python 中，逻辑与运算符是（）
A. &&
B. and
C. &
D. AND

**答案：B**
**解析**：Python 逻辑运算：`and/or/not`。

---

## 第 34 题
Python 中，判断两个对象是否是同一个用（）
A. ==
B. is
C. equals
D. same

**答案：B**
**解析**：`is` 判断内存地址；`==` 判断值。

---

## 第 35 题
Python 中，删除变量使用（）
A. delete
B. remove
C. del
D. clear

**答案：C**
**解析**：`del 变量` 删除引用。

---

## 第 36 题
Python 中，生成器表达式使用（）
A. []
B. ()
C. {}
D. <>

**答案：B**
**解析**：`(x for x in ...)` 是生成器，节省内存。

---

## 第 37 题
Python 中，装饰器主要作用是（）
A. 修饰类
B. 动态增强函数功能
C. 修饰变量
D. 数据加密

**答案：B**
**解析**：装饰器不修改原函数，动态添加功能。

---

## 第 38 题
Python 中，以主程序运行的判断语句是（）
A. if __main__ == __name__:
B. if __name__ == '__main__':
C. if main():
D. if run():

**答案：B**
**解析**：`__name__ == '__main__'` 表示直接运行本文件。

---

## 第 39 题
Python 中，浅拷贝（copy）的特点是（）
A. 完全复制所有层级
B. 只复制顶层对象
C. 不复制
D. 递归复制

**答案：B**
**解析**：浅拷贝只拷贝一层，深层对象共享引用。

---

## 第 40 题
Python 全局解释器锁是（）
A. GIL
B. JIT
C. GC
D. VM

**答案：A**
**解析**：GIL 全局解释器锁，使 CPython 同一时刻单线程执行。

---
