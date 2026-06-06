     MySQL数据库——多版本并发控制MVCC \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

MySQL数据库——多版本并发控制MVCC
=====================

原创 李歘歘 编程Cookbook 2025-03-10 10:03 山西

> 原文地址: [https://mp.weixin.qq.com/s/cy5k2K5Tr6zVk8bGwlPcOQ](https://mp.weixin.qq.com/s/cy5k2K5Tr6zVk8bGwlPcOQ)

> 大家好，这里是**编程Cookbook**。本文详细介绍MySQL的并发控制：多版本并发控制MVCC。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x24BOiboPEJnt62JYvlDFWknkRGVPGK74ktCtTtDicopTkyMIM2DCc2ia8w/640?wx_fmt=png&from=appmsg)

* * *

目录

*   背景介绍
    

*   数据库并发控制——锁机制
    
*   数据库并发控制——MVCC 的引入
    
*   MVCC 和锁机制的对比
    

*   MySQL 的多版本并发控制 (MVCC)
    

*   快照读和当前读
    
*   快照读和当前读的对比
    
*   隐藏的系统列
    
*   Undo Log（回滚日志）
    
*   Read View（读视图）
    
*   可见性算法（Visibility Algorithm）
    
*   MVCC 支持的事务隔离级别
    
*   整体工作流程
    
*   总结
    
*   MVCC 的优点
    
*   MVCC 的局限性
    
*   示例：MVCC 的快照读
    

* * *

背景介绍
----

许多人认为 **MVCC（Multi-Version Concurrency Control，多版本并发控制）** 是一种乐观锁的实现方式，我们先来了解一下什么是乐观锁和悲观锁。

### 数据库并发控制——锁机制

在数据库系统中，**并发控制**是保证多个事务在并发执行时数据一致性的核心技术。传统的并发控制方法是使用 **锁**，它是一种直接而有效的解决方案。

*   **锁的分类**：
    

*   **DQL**（Data Query Language，数据查询语言）：查询数据（如 `SELECT`）时使用 **读锁**。
    
*   **DML**（Data Manipulation Language，数据操作语言）：对数据进行增、删、改操作（如 `INSERT`、`DELETE`、`UPDATE`）时使用 **写锁**。
    
*   **DDL**（Data Definition Language，数据库定义语言）：定义和修改表结构（如 `CREATE TABLE`、`DROP TABLE`）时，通常会使用 **元数据锁**。
    

#### 悲观锁和乐观锁

##### 悲观锁

*   **概念**： 悲观锁**假定会发生并发冲突**，因此在对资源进行操作之前，会先加锁，确保其他事务无法同时访问该资源。
    
*   **特点**：
    

*   需要加锁，锁定资源后，其他线程对该资源的操作会被阻塞。
    
*   开销较大，可能导致性能下降。
    

*   **应用场景**：
    

*   适用于**并发冲突频繁**的场景。
    

*   **例子**： 数据库中的 **行级锁** 或 Java 中的 `synchronized` 关键字。
    

##### 乐观锁

*   **概念**： 乐观锁**假定不会发生并发冲突**，因此不加锁，而是在**更新数据时，通过比较版本号或条件检查来保证操作的正确性**。
    
*   **特点**：
    

*   不加锁，操作更轻量级。
    
*   需要在操作完成后检查是否发生冲突。
    

*   **应用场景**：
    

*   适用于**并发冲突较少**的场景。
    

*   **实现方式**：
    

*   **版本号机制**：每次修改数据时，更新版本号。更新操作成功的前提是版本号没有变化。
    
*   **CAS（Compare And Swap）**：通过原子性比较和更新操作实现乐观锁。
    

* * *

### 数据库并发控制——MVCC 的引入

许多人认为 **MVCC（Multi-Version Concurrency Control，多版本并发控制）** 是一种乐观锁的实现方式，但 MVCC 的核心在于通过 **版本控制和可见性算法** 来实现数据库的并发控制。InnoDB 的 MVCC 通过隐藏字段、Undo Log 和 Read View 协同工作，实现了高效的多版本并发控制：

1.  **隐藏字段**：
    

*   提供版本控制信息，判断事务的可见性。
    

3.  **Undo Log**：
    

*   保存数据的历史版本，支持**事务回滚和快照读**。
    

5.  **Read View**：
    

*   在事务启动时生成的元数据，用于确定哪些数据版本对事务可见。
    

### MVCC 和锁机制的对比

**特性**

**锁（悲观锁/乐观锁）**

**MVCC**

**加锁开销**

悲观锁需要加锁，开销较大；乐观锁无需加锁

不加锁，依赖多版本数据

**并发性能**

读写互斥，可能导致线程阻塞

读写分离，读操作不阻塞写

**实现方式**

直接加锁或通过版本号/CAS 判断

通过 Undo Log 和事务视图维护多版本

**适用场景**

并发冲突频繁的场景（悲观锁）

读多写少的场景，且冲突较少

**优缺点**

加锁开销大，读写冲突会阻塞

空间开销较大，但读性能更优

MySQL 的多版本并发控制 (MVCC)
---------------------

**多版本并发控制 (MVCC, Multi-Version Concurrency Control)** 是 MySQL 用于**实现事务隔离**的一种机制，主要应用于 **InnoDB 存储引擎**。通过 MVCC，MySQL 可以在高并发环境下实现 **读写并行**，同时减少锁的使用，提高性能。

### 快照读和当前读

*   **快照读（Snapshot Read）**：
    

*   读取的是**数据的快照版本（历史版本）**，即**事务开始时的数据状态，而不是最新的**。
    
*   常见的 **`SELECT`** 语句都是快照读，除非显式使用加锁查询。
    

*   **当前读（Current Read）**：
    

*   读取的是**最新版本的数据，并且会对读取的数据加锁以确保一致性**。
    
*   常见的当前读操作包括：
    

*   `SELECT ... FOR UPDATE`
    
*   `SELECT ... LOCK IN SHARE MODE`
    

*   `UPDATE`
    

*   `DELETE`
    

*   `INSERT`
    

### 快照读和当前读的对比

**操作类型**

**快照读（Snapshot Read）**

**当前读（Current Read）**

**使用场景**

普通 `SELECT` 查询

加锁查询（`SELECT ... FOR UPDATE`等）

**是否加锁**

不加锁

加锁

**数据版本**

读取快照版本，使用 Undo Log

读取当前版本，可能会阻塞

**是否支持 MVCC**

支持

支持，但需要额外的锁操作

* * *

### 隐藏的系统列

InnoDB 存储引擎会为每一行记录添加了以下 **三个隐藏的系统列**，用于实现 MVCC：

isDelete

DB\_TRX\_ID

DB\_ROLL\_PTR

RowID(可选)

id

name

password

**是否删除**

**事务 ID**

**回滚指针**

隐藏的自增 ID。如果表未指定主键，系统会自建

id

name

password

字段名

含义

**isDelete**

标记该记录是否被逻辑删除，删除标志不是单独的字段，而是存储在记录头信息中，用户不可见。

**DB\_TRX\_ID**

记录**每行数据最近一次修改（插入/更新）所对应的事务 ID**（Read View中的事务ID）。

**DB\_ROLL\_PTR**

回滚指针，指向该记录的 `undo log` 日志，**保存行的历史版本**。

* * *

### Undo Log（回滚日志）

Undo Log 是 InnoDB 存储引擎用于**实现事务回滚**、快照读（MVCC）的重要机制之一。它记录数据修改前的旧版本，并通过回滚指针（`DB_ROLL_PTR`）形成一条 Undo 日志链。

**功能**：

1.  **事务回滚**：当事务未提交或被回滚时，Undo Log 提供修改前的数据，用于恢复到原始状态，撤销未提交事务对数据库的影响。
    
2.  **多版本控制（MVCC）**：Undo Log 保存了数据的历史版本，通过回滚指针（`DB_ROLL_PTR`），其他事务可以通过 Undo Log 获取旧版本数据。
    

**Undo Log 的特性**：

*   **逻辑日志**：记录逻辑上的操作。例如：
    

*   删除一条记录时，Undo Log 会记录一个对应的“插入操作”。
    
*   更新一条记录时，Undo Log 会记录一个对应的“反向更新操作”。
    

*   **存储位置**：
    

*   Undo Log 存储在 **回滚段** 中。
    

*   **Undo Log 的分类**：
    

1.  **Insert Undo Log**：
    
    记录事务插入数据时的日志。
    
    **特点**：事务提交后即可丢弃，因为没有其他事务需要访问它。
    
2.  **Update Undo Log**：
    
    记录事务更新或删除数据时的日志。
    
    **特点**：事务提交后，仍需保留以支持快照读，只有当没有比该日志更早的`Read View`存在时，才能删除。
    

*   **问题与优化**：
    

*   长事务可能导致 Undo Log 无法及时清理，因为较早的 `Read View` 仍然需要访问旧版本数据。这会导致存储空间占用过大，建议避免长时间未提交的事务。
    

* * *

### Read View（读视图）

Read View 是**事务在执行快照读（Snapshot Read）时生成的一种快照机制**，用于判断当前事务对哪些数据版本可见。

*   **功能**：
    

*   Read View 确保事务在快照读时能够看到一致性的数据。
    
*   通过可见性算法（Visibility Algorithm）判断某个数据版本是否对当前事务可见。
    

*   **Read View 的组成**：
    

1.  **`alive_trx_list`**：
    
    当前系统中活跃的事务 ID 列表，包含所有未提交事务的 ID。
    
2.  **`up_limit_id`**：
    
    alive\_trx\_list中的最小事务 ID。
    
3.  **`low_limit_id`**：
    
    系统当前分配的最大事务 ID 加 1。
    

* * *

### 可见性算法（Visibility Algorithm）

在生成 Read View 后，InnoDB 通过以下步骤判断**数据版本（`DB_TRX_ID`）是否对当前事务可见**， MVCC 的可重复读（Repeatable Read）隔离级别判断如下：

1.  **判断是否早于活跃事务的最小 ID**：
    

*   如果 `DB_TRX_ID < up_limit_id`，表明该版本在生成 Read View 前已提交，**对当前事务可见**。
    

3.  **判断是否晚于最新事务的最大 ID**：
    

*   如果 `DB_TRX_ID >= low_limit_id`，表明该版本在生成 Read View 后才生成，**对当前事务不可见**。
    

5.  **判断是否属于活跃事务**：
    

*   如果 `DB_TRX_ID` 在 `alive_trx_list` 中，说明生成 Read View 时该事务仍未提交，因此**该版本对当前事务不可见**。
    

7.  **通过回滚指针查找可见版本**：
    

*   如果数据版本不可见且 `ROLL_PTR` 不为空，则通过 `ROLL_PTR` 指向的 Undo Log 查找更早的版本，重复上述判断，直到找到可见的版本。
    

* * *

### MVCC 支持的事务隔离级别

**1\. 读未提交（Read Uncommitted）**

*   **Read View**：
    

*   **不使用** Read View。
    
*   读取数据时直接读取最新版本，无论数据是否由其他事务提交。
    

*   **可见性规则**：
    

*   所有事务的最新修改版本对当前事务**可见**。
    
*   即使其他事务未提交的数据，也可以被读取（会发生脏读）。
    

*   **特点**：
    

*   无需 Undo Log，也不使用 `alive_trx_list` 等 Read View 属性。
    

* * *

**2\. 读已提交（Read Committed）**

*   **Read View**：
    

*   **每次查询都会生成新的 Read View，因此每次查询的结果可能不同**。
    
*   Read View 只在当前查询的上下文中生效，不跨查询复用。
    

*   **可见性规则**：
    

1.  如果 `DB_TRX_ID` 小于 `up_limit_id`（即数据版本在当前查询的 Read View 生成之前已提交），则该版本对当前事务**可见**。
    
2.  如果 `DB_TRX_ID` 在活跃事务列表中，说明该版本由未提交事务生成，对当前事务**不可见**。
    

*   **特点**：
    

*   数据版本的可见性随着每次查询变化。
    
*   防止脏读，但可能发生不可重复读。
    

* * *

**3\. 可重复读（Repeatable Read）**

*   **Read View**：
    

*   **事务开始时生成一次 Read View，整个事务期间使用同一个快照，确保读取结果一致**。
    
*   该 Read View 的属性（`up_limit_id`、`low_limit_id` 和 `alive_trx_list`）在事务期间不会变化。
    

*   **可见性规则**：
    

1.  如果 `DB_TRX_ID < up_limit_id`，说明数据版本在事务开始前已提交，对当前事务**可见**。
    
2.  如果 `DB_TRX_ID >= low_limit_id`，说明数据版本在事务开始后生成，对当前事务**不可见**。
    
3.  如果 `DB_TRX_ID` 在 `alive_trx_list` 中，说明数据版本由未提交的事务生成，对当前事务**不可见**。
    

*   **特点**：
    

*   读操作始终基于事务开始时生成的 Read View。
    
*   防止脏读和不可重复读，但可能发生幻读。
    

* * *

**4\. 串行化（Serializable）**

*   **Read View**：
    

*   **不使用** Read View。
    
*   通过加锁（如共享锁、排他锁）实现事务隔离。
    

*   **可见性规则**：
    

*   每次读取时都会加锁，确保当前读操作的可见性。
    
*   因为加锁阻塞了其他事务的修改或读取，因此不存在不可见的问题。
    

*   **特点**：
    

*   防止脏读、不可重复读和幻读。
    
*   并发性能较低，但数据一致性最高。
    

* * *

### 整体工作流程

1.  **事务修改数据时**：
    

*   写入 Undo Log，保存旧版本数据。
    
*   更新 `DB_TRX_ID` 和 `DB_ROLL_PTR`。
    

3.  **事务执行快照读时**：
    

*   若不可见，使用 `DB_ROLL_PTR` 查找历史版本。
    

*   生成 Read View，记录当前系统中活跃事务列表。
    
*   判断数据版本是否可见：
    

6.  **事务提交时**：
    

*   Insert Undo Log 可直接删除。
    
*   Update Undo Log 保留，用于支持其他事务的快照读。
    

8.  **事务回滚时**：
    

*   通过 Undo Log 恢复旧版本数据，撤销事务的影响。
    

* * *

### 总结

*   **MVCC 是 InnoDB 存储引擎中实现事务隔离和提高并发性能的关键机制**。
    
*   通过维护多个数据版本和 Undo Log，实现快照读和当前读，避免了大量加锁操作。
    
*   **Undo Log**：
    

*   是 MVCC 的基础，记录旧版本数据，支持事务回滚和快照读。
    
*   分类为 Insert Undo Log 和 Update Undo Log。
    

*   **Read View**：
    

*   确保快照读的隔离性，通过可见性算法判断数据版本是否可见。
    
*   隔离级别的不同会影响 Read View 的生成时机。
    

*   **两者配合**：
    

*   Undo Log 提供数据的历史版本，Read View 判断哪些版本对当前事务可见，共同实现事务的并发控制和一致性。
    

### MVCC 的优点

1.  **提高并发性能**：
    

*   快照读不需要加锁，避免了读写之间的冲突。
    

3.  **减少锁开销**：
    

*   大量读操作可以通过读取历史版本完成，无需加锁，提高效率。
    

5.  **支持事务隔离**：
    

*   MVCC 能够在不同的隔离级别下提供一致的数据读取。
    

* * *

### MVCC 的局限性

1.  **占用存储空间**：
    

*   Undo Log 的存在会增加存储开销，特别是长事务会导致 Undo Log 增长。
    

3.  **长事务的性能问题**：
    

*   长事务可能会导致 Undo Log 不能被及时清理，增加性能开销。
    

5.  **仅适用于读写混合场景**：
    

*   如果事务中大量是写操作，MVCC 的优势会减弱，因为写操作仍需加锁。
    

* * *

### 示例：MVCC 的快照读

**1\. 表结构**

    CREATE TABLE orders (    id INT AUTO_INCREMENT PRIMARY KEY,    status VARCHAR(20));

**2\. 插入数据**

    INSERT INTO orders (status) VALUES ('pending'), ('shipped'), ('delivered');

**3\. 启动事务并模拟并发查询** 事务 A：

    START TRANSACTION;SELECT * FROM orders; -- 快照读，读取事务开始时的版本UPDATE orders SET status = 'cancelled' WHERE id = 1; -- 当前读，修改最新版本

事务 B：

    START TRANSACTION;SELECT * FROM orders WHERE id = 1; -- 读取事务 A 修改前的快照版本

结果：

*   事务 A 在事务 B 提交之前，可以看到修改后的状态。
    
*   事务 B 在事务 A 提交之前，读取的是修改前的状态。
    

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言