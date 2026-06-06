     MySQL数据库——索引介绍 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

MySQL数据库——索引介绍
==============

原创 李歘歘 编程Cookbook 2025-05-13 10:32 山西

> 原文地址: [https://mp.weixin.qq.com/s/OGk5aYivISPCv1yNmNuqtQ](https://mp.weixin.qq.com/s/OGk5aYivISPCv1yNmNuqtQ)

> 大家好，这里是**编程Cookbook**。本文详细介绍MySQL数据库中的索引，包括索引结构设计（B+树、哈希等）、用途（主键索引、唯一索引等）、聚集索引和非聚集索引，以及索引创建和使用的原则等。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQSKQahib2TDPxLdff0jJHVk7tWfjfEXbniaA7u5P8eAteufG9B2eMx6TZNr1Kk1MqSzMPcLosHRjg/640?wx_fmt=png&from=appmsg)

**目录**

*   按底层数据结构分类
    

*   1\. B+树 索引
    
*   2\. 哈希索引（Hash Index）
    
*   3\. 全文索引（Full-Text Index）
    
*   4\. 空间索引（Spatial Index）
    
*   Hash索引和B+树索引
    

*   按功能和用途分类
    

*   1\. 主键索引（Primary Key Index）
    
*   2\. 唯一索引（Unique Index）
    
*   3\. 普通索引（Normal Index）
    
*   4\. 全文索引（Full-Text Index）
    
*   5\. 覆盖索引（Covering Index）
    
*   6\. 组合索引（Composite Index）
    
*   总结
    

*   按存储方式划分的索引
    

*   1\. 聚簇索引 vs 非聚簇索引
    
*   2\. 聚簇索引（Clustered Index）
    
*   3\. 非聚簇索引（Non-Clustered Index）
    
*   为什么非聚簇索引的叶子节点存储主键值？
    

*   索引创建原则
    
*   索引失效
    

*   1\. 最左前缀匹配原则
    
*   2\. LIKE 通配符使用不当
    
*   3\. 索引列参与计算或函数操作
    
*   4\. 使用 OR 条件
    
*   5\. 字段类型不匹配
    
*   6\. 不支持的操作符
    
*   7\. 使用 IS NULL 或 IS NOT NULL
    
*   8\. 表关联字段编码不一致
    
*   9\. MySQL 优化器选择全表扫描
    
*   10\. 列对比导致索引失效
    

  

* * *

按底层数据结构分类
---------

MySQL 提供了四种主要的索引实现，每种索引类型有不同的应用场景和特点。以下是这四种索引类型：

**索引类型**

**适用场景**

**支持的操作**

**优缺点**

**存储引擎支持**

**B+树 索引**

常规查询（等值、范围、排序）

等值查询 (`=`)、范围查询 (`>`、`<`)、排序 (`ORDER BY`)、`like`、联合索引

**优点**

：高效适配大多数查询操作  
**缺点**：不适合哈希快速定位

**InnoDB**

 

和 **MyISAM** ，**Memory**（默认情况下是使用哈希索引）

**哈希索引**

等值查询

等值查询 (`=`)

**优点**

：查询速度极快  
**缺点**：不支持范围查询、排序

**Memory**

 

存储引擎

**全文索引**

文本内容的全文搜索

全文检索 (`MATCH...AGAINST`)

**优点**

：适合大文本检索，支持自然语言搜索  
**缺点**：不适合小数据量或频繁更新

**InnoDB**

 

和 **MyISAM**

**空间索引**

空间数据（GIS 数据，如地理信息）

空间查询（例如距离、相交、包含）

**优点**

：适合地理信息数据存储和查询  
**缺点**：支持有限，仅部分引擎支持

**MyISAM**

（InnoDB部分支持）

1.  **B+Tree 索引**：适用场景最广，是 **MySQL 中默认的索引类型**，适合绝大多数查询操作，如常规的 `WHERE` 和 `ORDER BY`。
    
2.  **哈希索引**：只适用于 `MEMORY` 存储引擎，专注于等值查询，速度极快，但不支持范围查询。
    
3.  **全文索引**：用于文本搜索，主要支持全文检索操作，适合需要高效搜索大文本内容的场景。用于快速检索较长的文本。
    
4.  **空间索引**：适用于 GIS 空间数据，主要用于**地理信息相关的查询和存储**，支持 R-Tree 数据结构。
    

### 1\. B+树 索引

B+树 索引是 MySQL 默认的索引类型，适用于大多数存储引擎，特别是 InnoDB 和 MyISAM。

*   **特点**：
    

*   适用于 **等值查询**（`=`）、**范围查询**（`>`、`<`、`BETWEEN`）、**排序**（`ORDER BY`）等操作。
    
*   索引的数据以树的结构存储，B+树索引通过多层次的树结构来组织数据，使得数据查找、插入和删除的**时间复杂度为 O(log N)**。
    

*   **使用场景**：
    

*   常用于经常被用作查询条件的列，如主键、外键、以及经常参与筛选、排序和连接操作的列。
    

*   **存储引擎支持**：
    

*   默认存储引擎 InnoDB 和 MyISAM 都使用 B+树 索引。
    

### 2\. 哈希索引（Hash Index）

哈希索引主要用于 **Memory 存储引擎**，它通过哈希表来实现索引，数据的存储和查找速度非常快，尤其是等值查询。

*   **特点**：
    

*   **等值查询**（`=`）速度最快，但不支持范围查询（`>`、`<`、`BETWEEN` 等），这也是哈希索引的一个主要限制。
    
*   哈希索引的查询复杂度是 O(1)，但会消耗更多的内存。
    

*   **使用场景**：
    

*   适用于查询操作主要是等值查询，且**数据量较小或查询速度要求非常高**的情况。适合用于存储引擎如 **MEMORY**。
    

*   **存储引擎支持**：
    

*   仅支持 **MEMORY** 存储引擎。
    

### 3\. 全文索引（Full-Text Index）

全文索引用于 **TEXT** 类型字段（如 `CHAR`、`VARCHAR`、`TEXT` 等），主要用于快速检索较长的文本。适用于 **自然语言搜索**。

*   **特点**：
    

*   适用于需要全文搜索的字段，能够**对文本数据进行快速的查找和匹配**。
    
*   使用 `MATCH...AGAINST` 语法来执行查询，支持 **自然语言模式** 和 **布尔模式**，可以进行模糊搜索。
    
*   对于一些特定的词汇（如 `a`、`the` 等）会被忽略，这些词汇被称为 "停用词"。
    

*   **使用场景**：
    

*   适用于需要进行全文检索的场景，如新闻网站、搜索引擎、博客系统等。
    

*   **存储引擎支持**：
    

*   仅支持 **InnoDB** 和 **MyISAM** 存储引擎。
    

### 4\. 空间索引（Spatial Index）

空间索引主要用于 **地理信息相关GIS 数据类型**，如 `POINT`、`LINESTRING`、`POLYGON` 等，支持空间数据的快速查询。

*   **特点**：
    

*   空间索引基于 **R-Tree 索引**，用于优化对空间数据的查询，如查询某个区域内的地理位置数据。
    
*   支持一些特定的空间查询，如 **包含**、**相交**、**距离计算** 等。
    

*   **使用场景**：
    

*   适用于地理信息系统（GIS）相关的应用，如地图服务、位置数据、地理信息数据的存储和查询等。
    

*   **存储引擎支持**：
    

*   仅支持 **MyISAM** 存储引擎（InnoDB 8.0 及之后版本支持空间索引，但支持有限）。
    

### Hash索引和B+树索引

Hash索引和B+树区别是什么？在设计索引是怎么抉择的？

*   B+树可以进行BETWEEN范围查询，Hash索引不能。
    
*   B+树支持order by排序，Hash索引不支持。
    
*   B+树使用like 进行模糊查询的时候，like后面（比如%开头）的话可以起到优化的作用，Hash索引根本无法进行模糊查询。
    
*   B+树支持 **InnoDB**、**MyISAM** 和 **Memory**，Hash索引仅支持**Memory**（默认情况）
    
*   B+树支持联合索引的最左侧原则，Hash索引不支持。
    
*   Hash索引在等值查询上比B+树效率更高。
    

按功能和用途分类
--------

### 1\. 主键索引（Primary Key Index）

*   **特点**：
    

*   主键索引是一种特殊的唯一索引。
    
*   **不允许重复**，**不允许为 NULL**。
    
*   一个表只能有一个主键索引。
    
*   在 InnoDB 中，主键索引是**聚集索引**（Clustered Index），数据会按照主键的顺序存储。
    

*   **作用**：唯一标识表中的每一行数据。
    
*   **创建方式**：
    
        CREATE TABLE table_name (    id INT PRIMARY KEY);
    

#### 1\. MyISAM 和 InnoDB 对主键的要求

*   **MyISAM**：
    

*   **可以不设置主键**。
    
*   如果不设置主键，MyISAM 依然可以正常工作。
    

*   **InnoDB**：
    

*   **必须设置主键**。如果没有显式定义主键，InnoDB 会根据以下规则选择主键索引：
    
*   **原因**：InnoDB 的表文件结构与聚簇索引（Clustered Index）密切相关。每张 InnoDB 表都必须有且仅有一个聚簇索引。
    
    > 在 InnoDB 中，主键索引就是聚簇索引。
    

1.  如果显式设置了主键，则该主键会被选为聚簇索引。
    
2.  如果没有主键，则会选择第一个**不包含 NULL 值的唯一索引**作为主键索引。
    
3.  如果没有符合条件的唯一索引，InnoDB 会创建一个**内置的 6 字节长的 ROWID** 作为隐含的聚簇索引。ROWID 随着记录的写入而递增。
    

#### 2\. 自增主键 vs 非自增主键

*   自增主键的优势：顺序插入，效率高，数据页分裂少。
    
*   非自增主键的缺点：插入效率低，产生数据碎片，增加维护开销。
    

**自增主键**

*   **特点**：
    

*   新记录顺序添加到索引节点的末尾，主键有序排列。
    
*   **写入效率高**：由于记录是按顺序插入的，不会产生大量数据移动。
    
*   当数据页写满时，系统会自动开辟一个新的页，数据页分裂较少。
    

**非自增主键**（如身份证号、学号等随机值）

*   **特点**：
    

*   主键值分布随机，每次插入新记录时，可能**需要将数据插入到索引页的中间位置，这个插入动作就需要移动数据**。
    
*   **性能问题**：
    

1.  为了插入新记录，MySQL 需要移动数据，以确保记录顺序存储。
    
2.  如果目标数据页被刷出缓存，MySQL 需要重新从磁盘加载目标页，增加了 I/O 开销。
    
3.  数据页分裂会导致存储碎片，索引结构不够紧凑。
    
4.  需要通过 `OPTIMIZE TABLE` 命令进行表重建，优化填充页面。
    

* * *

### 2\. 唯一索引（Unique Index）

*   **特点**：
    

*   索引列中的值必须是唯一的。
    
*   允许为 NULL 值（因为在 MySQL 中，NULL 值不参与唯一性比较）。
    
*   一个表可以有多个唯一索引。
    

*   **作用**：用于防止数据列中出现重复值，同时可以加速查询。
    
*   **创建方式**：
    
        CREATE UNIQUE INDEX idx_unique_name ON table_name(column_name);
    

* * *

### 3\. 普通索引（Normal Index）

*   **特点**：
    

*   最基本的索引类型，没有唯一性约束。
    
*   允许重复值和 NULL 值。
    

*   **作用**：加速查询，提高数据检索效率。
    
*   **创建方式**：
    
        CREATE INDEX idx_normal_name ON table_name(column_name);
    

* * *

### 4\. 全文索引（Full-Text Index）

*   **特点**：
    

*   主要用于文本数据的分词和内容搜索。
    
*   支持对 `CHAR`、`VARCHAR` 和 `TEXT` 类型的列进行全文索引。
    
*   只能在 **MyISAM**、**InnoDB** 存储引擎上使用（5.6 版本后 InnoDB 开始支持）。
    

*   **作用**：用于关键字搜索、文本内容检索。
    
*   **常见语法**：
    
        CREATE FULLTEXT INDEX idx_fulltext_name ON table_name(column_name);
    
*   **使用示例**：
    
        SELECT * FROM table_nameWHERE MATCH(column_name) AGAINST ('关键字');
    

* * *

### 5\. 覆盖索引（Covering Index）

*   **特点**：
    

*   如果一个查询所需的列**都包含在一个索引中**，则该索引称为覆盖索引。
    
*   覆盖索引可以避免回表操作，**查询时直接从索引中获取数据**，从而提高性能。
    

*   **作用**：提高查询性能，减少 I/O 操作。
    
*   **示例**：
    
        CREATE INDEX idx_covering ON table_name(column1, column2);-- 查询时，column1 和 column2 都被索引覆盖，不需回表SELECT column1, column2 FROM table_name WHERE column1 = 'value';
    

* * *

### 6\. 组合索引（Composite Index）

*   **特点**：
    

*   将多个列组合起来创建一个索引。
    
*   适用于需要多个列进行条件筛选的查询，效率通常高于多个单列索引的合并。
    
*   组合索引遵循**最左前缀原则**：查询条件必须包含索引中最左侧的列，才能有效利用索引。
    

*   **作用**：加速多列条件的查询。
    
*   **示例**：
    
        CREATE INDEX idx_composite ON table_name(column1, column2, column3);
    
*   **最左前缀原则**：
    

*   `WHERE column1 = 'value'` → **有效**。
    
*   `WHERE column1 = 'value' AND column2 = 'value'` → **有效**。
    
*   `WHERE column2 = 'value'` → **无效**（不符合最左前缀原则）。
    

*   索引 `idx_composite(column1, column2, column3)` 的使用情况：
    

* * *

### 总结

*   **主键索引**：唯一标识一行数据，不允许 NULL 和重复。
    
*   **唯一索引**：确保数据唯一，允许 NULL，表中可以有多个唯一索引。
    
*   **普通索引**：基础索引类型，允许重复值和 NULL。
    
*   **全文索引**：适合文本内容搜索，通过分词技术实现。
    
*   **覆盖索引**：查询列被索引完全覆盖，避免回表，提高查询性能。
    
*   **组合索引**：多个列的组合索引，遵循最左前缀原则，适用于多条件查询。
    

这些索引类型各有特点，具体使用时需要根据查询需求和性能要求进行选择和优化。

按存储方式划分的索引
----------

在 MySQL 中，存储数据和索引的组织方式上存在根本性差异。可以分为**聚簇索引** 和 **非聚簇索引** 是两种重要的索引结构。

### 1\. 聚簇索引 vs 非聚簇索引

**特性**

**聚簇索引**

**非聚簇索引**

**数据存储**

数据和索引在一起存储（索引即数据，叶子节点存储数据行）。

数据和索引分离，叶子节点存储指针或主键值。

**数量**

每个表只能有一个聚簇索引。

每个表可以有多个非聚簇索引。

**查询性能**

基于主键查询和范围查询速度更快。

需要回表查询，性能较低。

**空间占用**

较小，因为只有一个聚簇索引。

每个非聚簇索引都会占用额外空间。

**数据更新和插入**

插入或更新可能导致数据移动，性能较低。

不影响数据的物理顺序，插入和更新性能较好。

**存储引擎支持**

InnoDB（默认支持）。

MyISAM、InnoDB 等。

*   **聚簇索引**：数据和索引一起存储，索引即数据，适合频繁主键查询和范围查询的场景，**InnoDB** 默认使用，在 InnoDB 中，主键索引就是聚簇索引。
    
*   **非聚簇索引**：索引和数据分开存储，灵活性更高，适合需要多个索引和频繁更新的场景。
    

### 2\. 聚簇索引（Clustered Index）

聚簇索引是指**数据和索引存储在同一个结构中**，索引的叶子节点保存的是实际的数据行。因此，表的行数据会按照主键（或聚簇索引的列）进行物理排序。

*   **InnoDB 引擎** 中，聚簇索引是表的默认存储方式，主键索引就是聚簇索引。
    
*   每张表**只能有一个主键/聚簇索引**，因为数据的物理存储顺序只能有一种，索引的叶子节点存储的是完整数据。
    

### 3\. 非聚簇索引（Non-Clustered Index）

非聚簇索引是指**索引和数据分开存储**，索引的叶子节点存储的是数据的**指针或主键值**，而不是实际的数据行。

*   非聚簇索引可以有多个，一个表可以创建多个非聚簇索引。
    
*   **MyISAM** 引擎中的所有索引都是非聚簇索引。
    
*   在 **InnoDB** 中，所有**非主键索引**都是**非聚簇索引**，也称为**辅助索引**或者**二级索引**。
    
*   非聚簇索引的叶子节点存储的是数据的指针（或主键值），通过指针找到对应的数据行，需要 "回表" 操作才能获取完整的数据。
    

### 为什么非聚簇索引的叶子节点存储主键值？

InnoDB 的索引分为两类：

1.  **聚簇索引**（Clustered Index）：主键索引，叶子节点存储的是**数据行本身**。
    
2.  **非聚簇索引**（Secondary Index）：非主键索引（也称：二级索引、非主键索引、辅助索引），叶子节点存储的是**主键值**。
    

**非聚簇索引的叶子节点存储主键值的主要原因是为了减少二级索引的维护开销**：

*   如果二级索引的叶子节点存储的是主键值，当发生行移动或数据页分裂时，**二级索引不需要更新**。
    
*   数据的真实位置发生变化，只需在聚簇索引（主键索引）中修改数据的物理位置即可。
    
*   由于一个表只能有一个聚簇索引，二级索引的维护开销更小，不需要重新构建索引。
    

**示例**：

*   假设有一个 InnoDB 表，包含主键索引和多个二级索引。
    
*   当你更新某个记录的物理位置（如数据页分裂导致数据移动）：
    

*   **聚簇索引**：记录数据位置的变化。
    
*   **二级索引**：由于叶子节点存储主键值（而非物理地址），所以不受影响，不需要重新构建二级索引。
    

索引创建原则
------

*   数据量少的不适合创建索引
    
*   频繁更新的字段不适合创建索引
    
*   频繁作为查询条件的字段才去创建索引
    
*   区分度低的字段不适合加索引（如性别）
    
*   优先考虑扩展索引，而不是新建索引，避免不必要的索引
    
*   删除不再使用或者很少使用的索引
    

**1\. 选择合适的字段创建索引：**

*   **不为 NULL 的字段**：索引字段的数据应该尽量不为 NULL，因为对于数据为 NULL 的字段，数据库较难优化。如果字段频繁被查询，但又避免不了为 NULL，建议使用 `0`、`1`、`true`、`false` 这样语义较为清晰的短值或短字符作为替代。
    
*   **被频繁查询的字段**：我们创建索引的字段应该是查询操作非常频繁的字段。
    
*   **被作为条件查询的字段**：被作为 `WHERE` 条件查询的字段，应该被考虑建立索引。
    
*   **频繁需要排序的字段**：索引已经排序，这样查询可以利用索引的排序，加快排序查询时间。
    
*   **被经常频繁用于连接的字段**：经常用于连接的字段可能是一些外键列，对于外键列并不一定要建立外键，只是说该列涉及到表与表的关系。对于频繁被连接查询的字段，可以考虑建立索引，提高多表连接查询的效率。
    

**2\. 被频繁更新的字段应该慎重建立索引。**

*   虽然索引能带来查询上的效率，但是**维护索引的成本**也是不小的。如果一个字段不被经常查询，反而被经常修改，那么就更不应该在这种字段上建立索引了。
    

**3\. 尽可能的考虑建立联合索引而不是单列索引。**

*   因为索引是需要占用磁盘空间的，可以简单理解为每个索引都对应着一颗 B+树。如果一个表的字段过多，索引过多，那么当这个表的数据达到一个体量后，索引占用的空间也是很多的，且修改索引时，耗费的时间也是较多的。如果是联合索引，多个字段在一个索引上，那么将会节约很大磁盘空间，且修改数据的操作效率也会提升。
    

**4\. 注意避免冗余索引。**

*   冗余索引指的是索引的功能相同，能够命中索引 `(a, b)` 就肯定能命中索引 `(a)` ，那么索引 `(a)` 就是冗余索引。如（`name, city`）和（`name`）这两个索引就是冗余索引，能够命中前者的查询肯定是能够命中后者的。在大多数情况下，都应该尽量扩展已有的索引而不是创建新索引。
    

**5\. 考虑在字符串类型的字段上使用前缀索引代替普通索引。**

*   前缀索引仅限于字符串类型，较普通索引会占用更小的空间，所以可以考虑使用前缀索引带替普通索引。
    

索引失效
----

索引会失效的主要原因包括：

1.  **未遵循最左前缀匹配原则**。
    
2.  **LIKE 模糊匹配使用 `%` 开头**。
    
3.  **索引列参与计算或函数操作**。
    
4.  **OR 条件中的列不同时使用索引**。
    
5.  **字段类型不匹配**（如字符串索引字段查询时未用引号括起来）。
    
6.  **使用不支持的操作符**（如 `!=`、`NOT IN`）。
    
7.  **使用 IS NULL 或 IS NOT NULL**。
    
8.  **表关联字段的编码格式不一致**。
    
9.  **MySQL 优化器评估全表扫描更快**。
    
10.  **列对比查询条件**导致索引失效。
     

### 1\. 最左前缀匹配原则

*   联合索引必须从最左列开始连续匹配，否则索引失效。
    
*   示例：
    

*   联合索引 `(a, b, c)`，查询 `WHERE b = 1` 或 `WHERE c = 1` 索引失效。
    
*   查询 `WHERE a = 1 AND c = 3`：这种其实严格意义上来说是属于索引截断，在 MySQL 5.5 中只对 `a` 有效，从 MySQL 5.6 开始可通过\*\*索引下推（Using index condition）\*\*优化对 `a` 和 `c` 利用索引。
    

### 2\. LIKE 通配符使用不当

*   使用 `LIKE` 时，以下情况可能导致索引失效：
    

*   `LIKE '%xx'` 或 `LIKE '%xx%'` 索引失效。
    
*   `LIKE 'xx%'` 索引有效，因为前缀有序。但需要注意字段的数据类型。例如，如果索引列为 CHAR 类型且查询值长度不匹配，也可能导致索引失效。
    

*   示例：
    
        EXPLAIN SELECT * FROM table_name WHERE a LIKE '%As'; -- 索引失效EXPLAIN SELECT * FROM table_name WHERE a LIKE 'As%'; -- 使用索引
    

### 3\. 索引列参与计算或函数操作

*   **计算**：对索引列进行计算操作（如 `+`、`-`、`*`、`/`）会导致索引失效。
    
        EXPLAIN SELECT * FROM t_user WHERE id + 1 = 10; -- 索引失效EXPLAIN SELECT * FROM t_user WHERE id = 10 - 1; -- 使用索引
    
*   **函数操作**：在查询条件中**对索引列使用函数**（如 `LENGTH(name)`），索引失效。
    

*   从 MySQL 8.0 开始，可以通过创建**函数索引**解决此问题：
    
        ALTER TABLE t_user ADD KEY idx_name_length ((LENGTH(name)));
    
    为函数`(LENGTH(name))`创建索引。
    

### 4\. 使用 OR 条件

*   如果 `WHERE` 子句中存在 `OR` 条件，且 `OR` 两侧的字段不同时使用索引，索引失效。
    

*   示例：
    
        EXPLAIN SELECT * FROM t_user WHERE id = 1 OR age = 18; -- 索引失效
    

*   如果 `OR` 两边的条件都能使用索引，且每个索引在不同的列上，MySQL 可以合并索引结果。
    

*   示例：
    
        SELECT * FROM t_user WHERE id = 1 OR name = 'Alice';
    
    如果 `id` 和 `name` 都有索引，可以通过 `EXPLAIN` 验证是否使用了索引。
    

### 5\. 字段类型不匹配

*   索引字段的类型与查询条件中的数据类型不一致，索引失效。
    

*   示例：索引字段为字符串类型（`VARCHAR`），查询条件中未用引号括起来。
    
        SELECT * FROM t_user WHERE id = 123; -- 索引失效（id 为字符串）SELECT * FROM t_user WHERE id = '123'; -- 使用索引
    

### 6\. 不支持的操作符

*   以下操作符可能导致索引失效：
    

*   `!=`、`<>`、`NOT IN`。
    
*   示例：
    
        SELECT * FROM t_user WHERE id != 10; -- 索引失效
    

### 7\. 使用 IS NULL 或 IS NOT NULL

*   查询条件中使用 `IS NULL` 或 `IS NOT NULL`，可能导致索引失效。
    
*   示例：
    
        SELECT * FROM t_user WHERE id IS NOT NULL; -- 索引可能失效
    
    **说明：**
    

*   `IS NULL` 和 `IS NOT NULL` 不一定总是导致索引失效。在某些版本的 MySQL 中，`IS NULL` 可以利用索引。
    
*   示例：
    
        SELECT * FROM t_user WHERE column IS NULL; -- 可能使用索引（取决于索引和版本）
    
*   是否失效取决于具体版本、存储引擎（如 InnoDB）以及查询优化器的行为。建议根据实际查询计划（`EXPLAIN`）进行验证。
    

### 8\. 表关联字段编码不一致

*   在左连接或右连接查询中，如果关联字段的编码格式不一致，索引失效。
    

### 9\. MySQL 优化器选择全表扫描

*   当 MySQL 估计全表扫描比使用索引更快时，会选择全表扫描，导致索引失效。
    
*   例如：
    

*   数据量少。
    
*   索引列的区分度低。
    

### 10\. 列对比导致索引失效

*   如果查询条件中用两个已建索引的列做比较，可能导致索引失效。
    
*   示例：
    
        SELECT * FROM table_name WHERE id = height; -- 索引失效
    

  

  

  

热门合集回顾

欢迎订阅我们的Cookbook知识合集，目前《**MySQL数据库**》、《Redis**数据库**》和 《**Go语言**》已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQl7ZWgibZwFCfq5LKkol8ld1XOU3jIiccf0u9aMI2xMLMTA1opQZgGxLDicbVZbtfsbDxEGcDN5npQ/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3863027493087100937&scene=173&sessionid=1740445291&enterid=1740445292&from_msgid=2247484754&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2bHib5IibxYuiaylKicCUqaicIgibvsrZzYyM4zfALY1DNDfx4wrHIEoGk6wA/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3872358459978956805&scene=173&sessionid=1740535581&enterid=1740535582&from_msgid=2247484881&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkwZaozibeePjvAFiaLhkXNPzRNcZGQAaoKeE0t2ay78nG7GTYOzYicdNwaTqrqbtVE87thE9z1armew/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3874583087514271749&scene=173&subscene=&sessionid=svr_f2d6b3390fc&enterid=1740710012&from_msgid=2247485127&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmJrNdnZf2icvLsDk3V223j9QCt0dY3FX1XEEdtZVyVq1hyBREAXF5XhOeXS1BbxV0yAVCfPKiaMYwA/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3878204015292858377&scene=126#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmJrNdnZf2icvLsDk3V223j9aVriboJlWGW8o32nBlHPRnLtf58ZoYRXD05G5I4TiclRrJLnxyJE9g0A/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3877512012947144711&scene=126#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZcjzIdDwqQNYnFw7cqW9ef5aMiav3BJgGG4uOCV08r0HGho8ib9TjiaiaibQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247485348&idx=1&sn=6f7de0df609ad0691e1ce455496d54da&scene=21#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZ0qadWkMmy4ZfZDkQF1TtVmLqnaJ261iblulm1urVt4qGFC8HQ9USxLQ/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3972105647054798849&subscene=0&scenenote=https%3A%2F%2Fmp.weixin.qq.com%2Fs%3F__biz%3DMzA4Mzc2ODc2Ng%3D%3D%26mid%3D2247485421%26idx%3D1%26sn%3D267c15faff0411888333239cd291bdf7%26chksm%3D9ee0f862243f8e9eedbacfc5eb579c2a6e395ba5d12718333edfcd6d715274662f43964a2511%26scene%3D0%26xtrack%3D1%26key%3Ddaf9bdc5abc4e8d031669e4b31ad03bd0a7f85f6d20be04bf15348ab596d84fbdbb706c98a946ad38ff311172496c5ae0d0531a127036b1a8f512e4810b3098bc64e63dda6dd815bc64b90ee3a0833576126ce9daed7338358e30de14e7969144807abc03f0e99d6ee0954e2c3ad502bab1c97d39fcdbd1ad1df7980f44bd44c%26ascene%3D15%26uin%3DMTI3Nzg3ODg3MQ%253D%253D%26devicetype%3DiMac%2BMac14%252C9%2BOSX%2BOSX%2B13.2.1%2Bbuild\(22D68\)%26version%3D13080215%26nettype%3DWIFI%26lang%3Dzh_CN%26session_us%3Dgh_c0ff303a35ed%26countrycode%3DBS%26fontScale%3D100%26exportkey%3Dn_ChQIAhIQt1dM2ihFkEuCCMQ%252FjktHxhKQAgIE97dBBAEAAAAAAHIWMWwxOt8AAAAOpnltbLcz9gKNyK89dVj0dRkMjH9qU6WPPx%252Bb4DJK5it%252FUJHUyCfrLVw%252Bns6nxwkXSMrAK%252FhSRI5sePAkn%252FGPf%252Bf9KQvdqCH3tdI2jEGojvCG9M02%252Bk2XkA8DQAYI%252B2aXTBegDXEU1SBJSZohAQ4JZUjGhV3bv2harb09%252BUc4RRvgmX4agT7VU76p2UExOgzE2ffbxrnZX9wzzypczcgt48sGlXt83jwbP8SXkR3nGzU3rZwDIVxmYs1M9FUD7Un8Ivb898JEEuxvqClmwGpjLFjmy4s3Dt22wVY8r2MTDXCiWwc80oOmQuSsABMIAEN%252BXVu8UiC6XW6s%26acctmode%3D0%26pass_ticket%3DSMWcH0UcP3qj3%252BPtVz3tmk4JrwibxgZW6QJtllCatjtgDzt2erRTWK1vVRlY1Q2F%26wx_header%3D0%26fasttmpl_type%3D0%26fasttmpl_fullversion%3D7724756-zh_CN-zip%26fasttmpl_flag%3D1&nolastread=1#wechat_redirect)

  

交流群

  

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplyFHkECRJia53jeJzvw3iaI1PzYaf8I4x6PV6ekINKz1mjLqrZe4xw0GNVXcPyYxTQx1Uypbc4lQ3w/640?wx_fmt=png&from=appmsg)

  

  

  

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言