# MySQL 专项训练 
## 第 1 题
在 MySQL 中，创建数据库 `testdb` 并指定字符集为 `utf8mb4`，正确语句是（）
A. CREATE DATABASE testdb;
B. CREATE DATABASE testdb CHARACTER SET utf8mb4;
C. ALTER DATABASE testdb CHARSET utf8mb4;
D. MAKE DATABASE testdb DEFAULT CHARSET utf8mb4;

**答案：B**
**解析**：创建数据库使用 `CREATE DATABASE`，指定字符集用 `CHARACTER SET utf8mb4`；A 未指定字符集，C 是修改数据库，D 语法错误。

---

## 第 2 题
下列哪种数据类型最适合存储年龄（0~120）以节省空间（）
A. INT
B. TINYINT
C. SMALLINT
D. BIGINT

**答案：B**
**解析**：`TINYINT` 范围 -128~127，足够存年龄且占用 1 字节；INT 占 4 字节，空间浪费。

---

## 第 3 题
MySQL 中设置主键自增长的关键字是（）
A. AUTO_INCREMENT
B. IDENTITY
C. SERIAL
D. INCREMENT

**答案：A**
**解析**：MySQL 自增用 `AUTO_INCREMENT`；IDENTITY 是 SQL Server，SERIAL 是 PostgreSQL。

---

## 第 4 题
向表中插入一条数据，正确的语句是（）
A. INSERT INTO student VALUES(1,'张三',20);
B. INSERT student VALUES(1,'张三',20);
C. ADD INTO student(1,'张三',20);
D. UPDATE student SET id=1,name='张三';

**答案：A**
**解析**：插入语法 `INSERT INTO 表名 VALUES(值列表)`；B 缺少 INTO，C 语法错误，D 是更新语句。

---

## 第 5 题
为已有表 `student` 新增 `phone VARCHAR(11)` 字段，正确语句是（）
A. ALTER TABLE student ADD phone VARCHAR(11);
B. MODIFY TABLE student ADD phone VARCHAR(11);
C. UPDATE TABLE student ADD phone VARCHAR(11);
D. ALTER student ADD COLUMN phone;

**答案：A**
**解析**：修改表结构用 `ALTER TABLE`，新增字段用 `ADD`；B、C、D 语法均错误。

---

## 第 6 题
删除 `student` 表中年龄小于 18 的记录，正确语句是（）
A. DELETE FROM student WHERE age < 18;
B. DROP FROM student WHERE age < 18;
C. TRUNCATE student WHERE age < 18;
D. REMOVE student WHERE age < 18;

**答案：A**
**解析**：删除行用 `DELETE`；`DROP` 删表/库，`TRUNCATE` 清空全表，无 WHERE 条件。

---

## 第 7 题
更新 `id=5` 的学生姓名为“张三”，正确语句是（）
A. UPDATE student SET name='张三' WHERE id=5;
B. MODIFY student name='张三' WHERE id=5;
C. UPDATE student name='张三' WHERE id=5;
D. ALTER student SET name='张三' WHERE id=5;

**答案：A**
**解析**：更新语法 `UPDATE 表名 SET 字段=值 WHERE 条件`；B、C、D 语法错误。

---

## 第 8 题
清空表数据但保留表结构，应使用（）
A. DELETE FROM student;
B. TRUNCATE TABLE student;
C. DROP TABLE student;
D. CLEAR student;

**答案：B**
**解析**：`TRUNCATE` 清空全表且不可回滚、效率高；`DELETE` 可加条件，`DROP` 直接删表。

---

## 第 9 题
查询 `student` 表所有学生姓名和年龄，正确语句是（）
A. SELECT name,age FROM student;
B. SELECT * FROM student;
C. FIND name,age IN student;
D. GET name,age FROM student;

**答案：A**
**解析**：查询指定字段用 `SELECT 字段1,字段2 FROM 表`；B 查询所有字段，C、D 语法错误。

---

## 第 10 题
查询年龄在 18~22 之间的学生，正确条件是（）
A. age BETWEEN 18 AND 22
B. age >18 AND age <22
C. age IN(18,22)
D. age >=18 OR age <=22

**答案：A**
**解析**：`BETWEEN...AND` 包含边界；B 不含 18/22，C 只查两个值，D 逻辑错误。

---

## 第 11 题
查询姓名包含“明”字的学生，应使用（）
A. name LIKE '%明%'
B. name = '明'
C. name IN('明')
D. name == '%明%'

**答案：A**
**解析**：模糊查询用 `LIKE`，`%` 匹配任意字符；B 精确匹配，C 列表匹配，D 语法错误。

---

## 第 12 题
MySQL 中按年龄降序排序的关键字是（）
A. ORDER BY age ASC
B. ORDER BY age DESC
C. GROUP BY age DESC
D. SORT BY age DESC

**答案：B**
**解析**：排序用 `ORDER BY`，`DESC` 降序，`ASC` 升序；C 是分组，D 语法错误。

---

## 第 13 题
统计学生总人数，应使用聚合函数（）
A. COUNT(*)
B. SUM(*)
C. AVG(*)
D. MAX(*)

**答案：A**
**解析**：`COUNT(*)` 统计行数即总人数；SUM 求和，AVG 平均，MAX 最大值。

---

## 第 14 题
按性别统计人数，必须使用的子句是（）
A. GROUP BY gender
B. ORDER BY gender
C. HAVING gender
D. WHERE gender

**答案：A**
**解析**：分组统计必须用 `GROUP BY`；HAVING 用于分组后过滤，ORDER BY 排序。

---

## 第 15 题
查询学生表最大年龄，应使用函数（）
A. MAX(age)
B. MIN(age)
C. COUNT(age)
D. AVG(age)

**答案：A**
**解析**：`MAX()` 取最大值，`MIN()` 最小值，`AVG()` 平均值，`COUNT()` 计数。

---

## 第 16 题
查询手机号为空的学生，条件正确的是（）
A. phone IS NULL
B. phone = NULL
C. phone == NULL
D. phone = ''

**答案：A**
**解析**：判断 NULL 必须用 `IS NULL`/`IS NOT NULL`；`=NULL` 永远不成立。

---

## 第 17 题
查询不重复的年龄列表，应使用（）
A. SELECT DISTINCT age FROM student;
B. SELECT UNIQUE age FROM student;
C. SELECT age GROUP BY age;
D. SELECT age DISTINCT FROM student;

**答案：A**
**解析**：去重用 `DISTINCT`；UNIQUE 是约束，C 语法不规范，D 位置错误。

---

## 第 18 题
分组后过滤结果（如人数>5）应使用（）
A. WHERE
B. HAVING
C. ON
D. FILTER

**答案：B**
**解析**：`HAVING` 分组后过滤；`WHERE` 分组前过滤，`ON` 用于连接。

---

## 第 19 题
查找重复姓名并统计次数，正确语句是（）
A. SELECT name,COUNT(*) FROM student GROUP BY name HAVING COUNT(*)>1;
B. SELECT name,COUNT(*) FROM student WHERE COUNT(*)>1 GROUP BY name;
C. SELECT name FROM student GROUP BY name HAVING COUNT(*)>1;
D. SELECT name,SUM(*) FROM student GROUP BY name HAVING SUM(*)>1;

**答案：A**
**解析**：先按姓名分组，再用 HAVING 过滤数量>1 的组，同时显示统计数。

---

## 第 20 题
内连接 `JOIN` 的作用是（）
A. 返回两表匹配的记录
B. 返回左表所有记录
C. 返回右表所有记录
D. 返回两表所有记录

**答案：A**
**解析**：内连接只返回匹配行；左连接返回左表全部，全连接返回所有。

---

## 第 21 题
左连接 `LEFT JOIN` 中，左表无匹配数据时，右表字段显示（）
A. NULL
B. 0
C. 空字符串
D. 报错

**答案：A**
**解析**：左连接不匹配的右表字段值为 NULL。

---

## 第 22 题
子查询中 `IN` 用于（）
A. 判断字段是否在结果集内
B. 关联两表
C. 排序
D. 分组

**答案：A**
**解析**：`IN` 用于判断值是否在指定列表/子查询结果中。

---

## 第 23 题
MySQL 获取当前日期时间的函数是（）
A. NOW()
B. CURDATE()
C. CURTIME()
D. DATE()

**答案：A**
**解析**：`NOW()` 返回日期+时间；`CURDATE()` 只日期，`CURTIME()` 只时间。

---

## 第 24 题
将字符串转为大写的函数是（）
A. UPPER()
B. LOWER()
C. SUBSTRING()
D. LENGTH()

**答案：A**
**解析**：`UPPER()` 大写，`LOWER()` 小写，`SUBSTRING()` 截取，`LENGTH()` 长度。

---

## 第 25 题
截取字符串前 2 个字符，函数是（）
A. SUBSTRING(name,1,2)
B. SUBSTRING(name,2,1)
C. TRIM(name,2)
D. LEFT(name,1)

**答案：A**
**解析**：`SUBSTRING(字段,起始位置,长度)`，MySQL 起始从 1 开始。

---

## 第 26 题
计算两个日期相差天数用（）
A. DATEDIFF()
B. TIMEDIFF()
C. DATE_ADD()
D. DATE_SUB()

**答案：A**
**解析**：`DATEDIFF(大日期,小日期)` 返回天数差；TIMEDIFF 是时间差。

---

## 第 27 题
格式化日期为 `年-月-日 时:分` 的函数是（）
A. DATE_FORMAT()
B. FORMAT_DATE()
C. TO_CHAR()
D. CAST()

**答案：A**
**解析**：MySQL 日期格式化用 `DATE_FORMAT()`；TO_CHAR 是 Oracle。

---

## 第 28 题
处理 NULL 值，将 NULL 转为 0 用（）
A. IFNULL()
B. NULLIF()
C. ISNULL()
D. COALESCE()

**答案：A**
**解析**：`IFNULL(字段,0)` 字段为 NULL 则返回 0；ISNULL 是判断函数。

---

## 第 29 题
创建普通索引的语句是（）
A. CREATE INDEX idx_name ON student(name);
B. CREATE UNIQUE INDEX idx_name ON student(name);
C. CREATE PRIMARY INDEX idx_name ON student(name);
D. ALTER TABLE student ADD INDEX(name);

**答案：A**
**解析**：普通索引用 `CREATE INDEX`；B 是唯一索引，D 是修改表加索引。

---

## 第 30 题
唯一索引的作用是（）
A. 保证字段值不重复
B. 加速查询
C. 作为表唯一标识
D. 自动自增

**答案：A**
**解析**：唯一索引约束值唯一，允许一个 NULL；主键不允许 NULL。

---

## 第 31 题
关于视图，说法错误的是（）
A. 视图存储真实数据
B. 视图是虚拟表
C. 可简化查询
D. 可基于视图查询

**答案：A**
**解析**：视图不存数据，只存 SQL 语句；查询时动态执行原 SQL 获取数据。

---

## 第 32 题
MySQL 事务默认自动提交，关闭自动提交用（）
A. SET autocommit=0;
B. SET autocommit=1;
C. START TRANSACTION;
D. COMMIT;

**答案：A**
**解析**：`autocommit=0` 关闭自动提交；1 开启，START TRANSACTION 开启事务。

---

## 第 33 题
事务执行成功，永久保存数据用（）
A. COMMIT
B. ROLLBACK
C. SAVEPOINT
D. SET AUTOCOMMIT

**答案：A**
**解析**：`COMMIT` 提交事务；`ROLLBACK` 回滚，`SAVEPOINT` 保存点。

---

## 第 34 题
事务执行失败，撤销操作用（）
A. ROLLBACK
B. COMMIT
C. DROP
D. DELETE

**答案：A**
**解析**：回滚事务用 `ROLLBACK`，恢复到执行前状态。

---

## 第 35 题
MySQL 事务 ACID 中 C 代表（）
A. 一致性
B. 原子性
C. 隔离性
D. 持久性

**答案：A**
**解析**：A 原子性，C 一致性，I 隔离性，D 持久性。

---

## 第 36 题
下列哪种索引会自动创建（）
A. 主键索引
B. 普通索引
C. 唯一索引
D. 全文索引

**答案：A**
**解析**：定义主键时，MySQL 自动创建主键索引；其他需手动创建。

---

## 第 37 题
`DELETE` 和 `TRUNCATE` 区别正确的是（）
A. TRUNCATE 不可回滚
B. DELETE 不可加 WHERE
C. TRUNCATE 可删除单行
D. DELETE 效率更高

**答案：A**
**解析**：TRUNCATE 属于 DDL 不可回滚；DELETE 是 DML 可回滚、可加条件。

---

## 第 38 题
`GROUP BY` 通常配合什么函数使用（）
A. 聚合函数
B. 字符串函数
C. 日期函数
D. 加密函数

**答案：A**
**解析**：分组一般配合 COUNT、SUM、AVG、MAX、MIN 等聚合函数。

---

## 第 39 题
关联查询中 `ON` 子句的作用是（）
A. 指定连接条件
B. 过滤结果集
C. 分组
D. 排序

**答案：A**
**解析**：`JOIN...ON` 用于指定表之间的关联匹配条件。

---

## 第 40 题
下列不属于 MySQL 约束的是（）
A. INDEX
B. PRIMARY KEY
C. NOT NULL
D. UNIQUE

**答案：A**
**解析**：INDEX 是索引不是约束；主键、非空、唯一均为约束。