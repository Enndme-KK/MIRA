     MySQL数据库——常见慢查询优化方式 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

MySQL数据库——常见慢查询优化方式
===================

原创 李歘歘 编程Cookbook 2025-03-07 09:19 山西

> 原文地址: [https://mp.weixin.qq.com/s/ttbMdGtEoxvfqVg4NQBAgw](https://mp.weixin.qq.com/s/ttbMdGtEoxvfqVg4NQBAgw)

> 大家好，这里是**编程Cookbook**。本文详细介绍MySQL的慢查询相关概念，分析步骤及其优化方案等。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2Nva8V89Wt6uTM29ic6QIkLhfe1WtyicYEkow5lMm4jf5KBHQ3AxGJUFA/640?wx_fmt=png&from=appmsg)

* * *

**目录**

*   什么是慢查询日志？
    
*   慢查询日志的相关参数
    
*   如何启用慢查询日志？
    

*   方式一：修改配置文件
    
*   方式二：通过命令动态启用
    

*   分析慢查询日志
    

*   方式一：直接查看日志文件
    
*   方式二：使用\`EXPLAIN\`分析查询
    

*   常见的慢查询优化
    

*   1\. 数据类型优化
    
*   2\. 索引优化
    
*   3\. SQL 查询优化
    
*   4\. 分库分表
    

*   慢查询日志的适用场景
    
*   慢查询日志的优缺点
    
*   总结
    

* * *

什么是慢查询日志？
---------

慢查询日志是MySQL提供的一种日志记录机制，用于记录执行时间超过指定阈值（`long_query_time`）的SQL语句。通过慢查询日志，可以识别和优化性能较差的SQL查询，是数据库性能调优的重要工具。

*   **关键点**：
    

*   **默认阈值**：`long_query_time` 默认值为 **10秒**，表示运行时间超过10秒的SQL会被记录。
    
*   **默认状态**：MySQL **默认未开启**慢查询日志，需要手动启用。
    
*   **日志存储方式**：支持存储为文件或表。
    

慢查询日志的相关参数
----------

MySQL慢查询日志的核心参数及其含义如下：

1.  **启用和路径配置**：
    

*   `slow_query_log`：是否开启慢查询日志，`1` 表示开启，`0` 表示关闭。
    
*   `slow-query-log-file`：日志文件路径和名称（MySQL 5.6及以上版本）。
    
*   `log-slow-queries`：旧版（MySQL 5.6以下）的日志存储路径参数。
    

3.  **时间阈值**：
    

*   `long_query_time`：慢查询的时间阈值，单位是秒。运行时间超过该阈值的查询将被记录到慢查询日志中。
    

5.  **其他参数**：
    

*   `log_queries_not_using_indexes`：未使用索引的查询也会记录到慢查询日志中，帮助**识别潜在的索引问题（可选）**。
    
*   `log_output`：定义日志的存储方式：
    

*   'FILE'：将日志写入文件（默认）。
    

*   `'TABLE'`：将日志记录到`mysql.slow_log`表中。
    

*   `'FILE,TABLE'`：同时使用文件和表存储。
    

* * *

如何启用慢查询日志？
----------

### 方式一：修改配置文件

1.  打开 MySQL 配置文件（`my.cnf` 或 `my.ini`）。
    
2.  添加以下配置：
    
        slow_query_log = 1slow_query_log_file = /path/to/mysql-slow.loglong_query_time = 2log_queries_not_using_indexes = 1log_output = 'FILE'
    
3.  重启 MySQL 服务以生效。
    

### 方式二：通过命令动态启用

使用 MySQL 提供的全局变量来开启慢查询日志：

    SET GLOBAL slow_query_log = ON;SET GLOBAL long_query_time = 2;SET GLOBAL log_queries_not_using_indexes = 1;SET GLOBAL log_output = 'FILE';

> 注意：动态配置的参数在重启后失效，需将参数写入配置文件以持久化。

* * *

分析慢查询日志
-------

### 方式一：直接查看日志文件

慢查询日志文件以文本格式存储，可以使用 `cat`、`tail` 或日志分析工具查看。

### 方式二：使用`EXPLAIN`分析查询

`EXPLAIN` 命令用于模拟优化器的查询执行计划，帮助**分析SQL语句的性能**问题。  
例如：

    EXPLAIN SELECT * FROM res_user ORDER BY modifiedtime LIMIT 0,1000;

*   **EXPLAIN列说明**：
    

*   **`table`**：查询涉及的表。
    
*   **`type`**：访问类型，从高到低依次为：`const`、`eq_ref`、`ref`、`range`、`index`、`ALL`。
    
*   **`rows`**：预计扫描的行数。
    
*   **`key`**：使用的索引。
    
*   **`Extra`**：补充信息，比如是否使用了临时表或文件排序。
    

*   **`type` 的类型和效率**：
    

1.  **`ALL`**：全表扫描，效率最低。
    
2.  **`index`**：全索引扫描。
    
3.  **`range`**：索引范围扫描。
    
4.  **`ref`**：非唯一索引扫描或唯一索引前缀扫描。
    
5.  **`eq_ref`**：唯一索引扫描，效率较高。
    
6.  **`const/system`**：常量查询，效率最高。
    

* * *

常见的慢查询优化
--------

优化 MySQL 的慢查询是提升数据库性能的关键环节。以下是常见的慢查询优化方法，按步骤和具体技术进行详细介绍：

### 1\. 数据类型优化

*   使用占用空间更小的字段类型：
    

*   优先使用 `TINYINT`、`SMALLINT`，而非 `INT`。
    
*   固定长度的字符串使用 `CHAR`，而非 `VARCHAR`。
    
*   使用 `TIMESTAMP` 而非 `DATETIME`，减少存储空间：
    

*   TIMESTAMP占用 4 字节，而`DATETIME`占用 8 字节。`TIMESTAMP`的时间范围为 1970-2038，而`DATETIME`为 1000-9999，`TIMESTAMP`更节省空间并且在 UTC 时间格式下自动处理时区转换。
    

*   **精度要求较高时使用 `DECIMAL` 或 `BIGINT`**：
    

*   如果需要精确的数字存储，特别是涉及到小数的场景，使用`DECIMAL`类型而非`FLOAT`或`DOUBLE`。例如，对于要求两位小数的金额字段，可以将值乘以 100 保存为`BIGINT`。
    

### 2\. 索引优化

索引是优化慢查询最常见和高效的方法。以下是索引优化的几种方式：

*   **创建适合的索引**：
    

*   对`WHERE`子句中频繁使用的列建立索引。
    
*   对`GROUP BY`、`ORDER BY`和`JOIN`操作中涉及的列建立索引。
    
        CREATE INDEX idx_column_name ON table_name(column_name);
    

*   **联合索引**： 如果查询中涉及多个条件，可以创建联合索引。注意最左前缀原则。
    
        CREATE INDEX idx_multi_columns ON table_name(column1, column2);
    
*   **覆盖索引**： 通过索引覆盖查询的所有字段，减少回表操作。
    
        SELECT col1, col2 FROM table_name WHERE col1 = 1;
    
*   **避免冗余索引**： 合理设计索引，避免不必要的重复索引。例如 `(a, b)` 的索引已经可以覆盖 `a` 的查询，没必要再单独为 `a` 创建索引。
    

* * *

### 3\. SQL 查询优化

优化 SQL 查询语句本身是提高性能的重要手段。

*   **避免 `SELECT *`**： 只查询必要的字段，减少数据传输量。
    
        SELECT col1, col2 FROM table_name WHERE condition;
    
*   **避免子查询，改用 JOIN**： 子查询在某些情况下会导致性能下降，特别是嵌套子查询。
    
        -- 子查询SELECT * FROM table_name WHERE col1 IN (SELECT col1 FROM other_table);-- 改为 JOINSELECT t1.* FROM table_name t1 JOIN other_table t2 ON t1.col1 = t2.col1;
    
*   **合理使用 LIMIT**： 对分页查询，尽量使用 **`LIMIT + 游标（id > n）`**的方法，减少使用**`LIMIT + OFFSET`** 的方式，尤其是当 **偏移量（OFFSET）非常大时**。
    
    **`LIMIT + OFFSET` 的性能瓶颈**：
    

*   数据库需要从头开始扫描，跳过 `OFFSET` 指定的记录。
    
*   偏移量越大，查询耗时越长。
    
*   即使只返回少量数据，数据库仍**需加载并跳过大量无关记录**。 **示例：**
    
        -- 查询第 1000000 页，每页 10 条记录SELECT * FROM orders ORDER BY id DESC LIMIT 1000000, 10;
    

*   **数据库会先找到前 1000000 条记录，跳过它们，然后再返回第 1000000 条后的 10 条记录。**
    

*   **随着 OFFSET 增大，性能会急剧下降。**
    

*   **优化方案：使用`LIMIT + 游标（id > n）`**：
    

*   通过游标条件`id > n`，可以**直接定位到需要的记录，避免跳过大量无关记录**。
    
    **示例：**假设表`orders`中的主键是`id`，查询从第 1000000 条开始的 10 条记录：
    
        -- 优化后的查询SELECT * FROM orders WHEREid > 1000000ORDERBYidASCLIMIT10;
    

*   **通过`id > 1000000`确定游标位置，直接从符合条件的记录开始扫描。**
    

*   **查询性能与OFFSET 无关，扫描范围大大缩小。**
    

*   **避免函数操作**： 不要在 `WHERE` 子句中对列使用函数，会导致索引失效。
    
            SELECT * FROM table_name WHERE DATE(column_name) = '2023-01-01'; -- 慢    SELECT * FROM table_name WHERE column_name >= '2023-01-01' AND column_name < '2023-01-02'; -- 快
    
*   **减少 `OR` 的使用**： `OR` 通常会导致全表扫描，可以用 `UNION` 或 `IN` 代替。
    
        -- 原始查询：使用 OR，可能导致全表扫描SELECT * FROM table_name WHERE col1 = 1 OR col1 = 2;-- 优化方式 1：使用 IN，能够高效利用单列索引SELECT * FROM table_name WHERE col1 IN (1, 2);-- 优化方式 2：使用 UNION，将查询拆分成两个独立的部分(SELECT * FROM table_name WHERE col1 = 1)UNION(SELECT * FROM table_name WHERE col1 = 2);
    
*   **优化 `LIKE` 查询**： `LIKE` 查询如果以 `%` 开头会导致全表扫描，因为无法使用索引。可以优化为前缀匹配或使用全文索引。
    
    **示例：**
    
        -- 非优化：前缀为 %，无法使用索引SELECT * FROM table_name WHERE col1 LIKE '%keyword%';-- 优化：前缀匹配，能够使用索引SELECT * FROM table_name WHERE col1 LIKE 'keyword%';-- 使用全文索引（适用于大文本字段）ALTER TABLE table_name ADD FULLTEXT(col1);SELECT * FROM table_name WHERE MATCH(col1) AGAINST('keyword');
    

### 4\. 分库分表

分库分表是一种应对大规模数据存储和高并发访问的解决方案。

*   **何时分库分表**： 根据《阿里巴巴 Java 开发手册》的建议，单表行数超过 500 万行或单表容量超过 2GB 时，考虑分库分表。
    
*   **分库分表的好处**：
    

*   **提升查询效率**：通过拆分单表或数据库，将数据分散到多个存储节点上，减少单节点的存储和查询压力。
    
*   **提升并发性能**：多个节点可以同时处理查询或写入操作，分担压力。
    
*   **减少锁冲突**：分库分表后，每个表的并发操作减少，减少锁等待和冲突。
    

*   **分库分表的方式**：
    

1.  **垂直拆分**（按功能分库）： 按业务模块划分数据库，将不同的业务表存储在不同的库中。
    
        库1：用户数据（users, profiles）库2：订单数据（orders, order_items）库3：商品数据（products, categories）
    
2.  **水平拆分**（按数据分片分库分表）： 将单表数据按照一定规则（如用户 ID、订单 ID 等）拆分到多个表或库中。
    

*   范围分片：根据 ID 范围分配数据。
    
        orders_0: ID 1-10000orders_1: ID 10001-20000
    

*   **哈希分片**：对分片键取模，将数据分散到多个库或表中。
    
        -- 按订单 ID 取模分表SELECT * FROM orders_hash WHERE MOD(order_id, 4) = 0;
    

*   **分库分表的注意事项**：
    

*   尽量在当前架构下优化数据库性能，例如升级硬件、迁移历史数据。
    
*   分片键的选择要能有效分散数据，同时能支持大部分查询需求。
    
*   使用分布式中间件（如 ShardingSphere、MyCAT）来管理分库分表后的复杂性。
    

慢查询日志的适用场景
----------

1.  **数据库性能调优**
    

*   找出执行较慢的查询，优化索引设计或SQL语句。
    

3.  **排查系统瓶颈**
    

*   通过 `log_queries_not_using_indexes` 找出未使用索引的查询，优化数据访问路径。
    

5.  **数据模型优化**
    

*   分析慢查询日志，可以评估表设计、字段类型是否合理。
    

* * *

慢查询日志的优缺点
---------

*   **优点**：
    

*   帮助识别性能瓶颈。
    
*   提供查询优化的方向。
    
*   支持将日志存储为表，便于后续分析。
    

*   **缺点**：
    

*   开启后可能对性能产生一定影响，尤其是高并发场景。
    
*   日志文件可能过大，需要定期清理。
    

* * *

总结
--

慢查询日志是性能调优的重要工具，通过合理的日志配置和日志分析，可以有效发现并优化SQL查询性能问题。然而，在高并发环境下，应根据需求合理开启并定期清理日志，避免对数据库性能造成额外负担。

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言