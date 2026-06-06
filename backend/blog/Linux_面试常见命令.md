     Linux 面试常见命令 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

Linux 面试常见命令
============

原创 李歘歘 编程Cookbook 2025-06-27 10:05 山西

> 原文地址: [https://mp.weixin.qq.com/s/HcyYXLLW5YnSKB6-edXExw](https://mp.weixin.qq.com/s/HcyYXLLW5YnSKB6-edXExw)

> 大家好，这里是**编程Cookbook**。本文详细介绍日常工作或者面试中经常遇到的Linux常见命令，包括其介绍和使用方式。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmreF5QWBUFCbNIJg126W0IfN75CS84obPrwWj8yzsP44Sl4NcBS37mCaPNL4QhpLuXSyRDZjuFtg/640?wx_fmt=png&from=appmsg)

* * *

**目录**

*   命令
    

*   总结
    
*   \`cat\` 命令
    
*   \`tail\` 命令
    
*   \`head\` 命令
    
*   \`find\` 命令
    
*   \`which\` 命令
    
*   \`grep\` 命令
    
*   \`cp\` 命令
    
*   \`mv\` 命令
    
*   \`rm\` 命令
    
*   \`touch\` 命令
    
*   \`vim\` 命令
    
*   \`wc\` 命令
    
*   \`cd\` 命令
    
*   \`ls\` 命令
    
*   \`mkdir\` 命令
    
*   \`pwd\` 命令
    
*   \`ifconfig\` 命令
    
*   \`ping\` 命令
    
*   \`kill\` 命令
    
*   \`top\` 命令
    
*   \`whoami\` 命令
    
*   \`sudo -iu\` 命令
    
*   \`scp\` 命令
    
*   \`ssh\` 命令
    
*   \`tar\` 命令
    
*   \`apt\` 命令
    
*   \`yum\` 命令
    
*   \`rpm\` 命令
    

命令
--

### 总结

命令

分类

作用简述

`cat`

文件查看

查看文件内容，常用于快速查看文本文件或合并文件。

`tail`

文件查看

查看文件的最后几行，常用于日志监控。

`head`

文件查看

查看文件的前几行。

`find`

文件搜索

在目录下递归查找符合条件的文件。

`which`

系统工具

显示可执行文件的完整路径。

`grep`

内容搜索

在文本中按模式匹配搜索，支持正则表达式。

`cp`

文件管理

复制文件或目录。

`mv`

文件管理

移动或重命名文件。

`rm`

文件管理

删除文件或目录。

`touch`

文件管理

创建空文件或更新文件的时间戳。

`vim`

文本编辑

功能强大的文本编辑器，支持多种模式。

`wc`

文件统计

统计文本的行数、单词数和字节数。

`cd`

目录操作

切换工作目录。

`ls`

目录操作

列出目录内容。

`mkdir`

目录操作

创建新目录。

`pwd`

目录操作

显示当前目录的完整路径。

`ifconfig`

网络工具

查看和配置网络接口（旧版命令）。

`ping`

网络工具

检测网络连通性。

`kill`

进程管理

终止进程。

`top`

进程管理

实时显示系统运行状态和进程资源占用。

`whoami`

系统信息

显示当前用户。

`sudo -iu`

权限管理

以其他用户身份打开一个 shell 环境。

`scp`

网络传输

安全复制文件到远程主机或从远程主机复制。

`ssh`

网络连接

安全远程登录主机。

`tar`

文件打包

打包和解包 `.tar` 文件，常配合压缩使用。

`apt`

软件管理

Debian 系统下的软件包管理工具。

`yum`

软件管理

RedHat 系统下的软件包管理工具。

`rpm`

软件管理

管理 `.rpm` 包（RedHat 系）。

### `cat` 命令

`cat`（concatenate）命令用于连接文件并将其内容打印到标准输出设备（通常是终端屏幕）上。

#### 使用格式

    cat [OPTION] [FILE...]

#### 常见选项

*   `-n` 或 `--number`：为所有输出的行编号，从 1 开始。
    
*   `-b` 或 `--number-nonblank`：为非空白行编号，空白行不编号。
    
*   `-s` 或 `--squeeze-blank`：如果遇到连续的两行或更多的空白行，则将其替换为一行空白行。
    
*   `-v` 或 `--show-nonprinting`：显示非打印字符，使用 `^` 和 `M-` 符号，除非是 LFD（换行符）和 TAB（制表符）。
    
*   `-E` 或 `--show-ends`：在每行结束处显示 `$`。
    
*   `-T` 或 `--show-tabs`：将 TAB 字符显示为 `^I`。
    
*   `-A` 或 `--show-all`：等效于 `-vET`。
    
*   `-e`：等效于 `-vE` 选项。
    
*   `-t`：等效于 `-vT` 选项。
    

#### 常用用法

1.  **一次显示整个文件**：
    
        cat filename
    
2.  **从键盘创建一个文件**：
    
        cat > filename
    
    该命令将允许用户从键盘输入内容并保存到文件中。按 `Ctrl+C` 结束输入。注意，如果文件已存在，内容将被覆盖。
    
3.  **将多个文件合并为一个文件**：
    
        cat file1 file2 > file
    
    该命令将 `file1` 和 `file2` 的内容合并，并保存到新文件 `file` 中。
    
4.  **显示文件内容并为非空行编号**：
    
        cat -b file1
    
5.  **显示文件内容并为所有行编号**：
    
        cat -n file2
    
6.  **反向列示文件内容**：
    
        tac filename
    
    `tac` 命令是 `cat` 命令的反向操作，按行反向输出文件内容。
    

* * *

### `tail` 命令

`tail` 命令用于显示文件的最后部分，常用于查看日志文件的最新内容，尤其配合 `-f` 参数来查看实时更新的文件。

#### 使用格式

    tail [OPTION] [FILE...]

#### 常见选项

*   `-f`：持续输出文件内容，常用于查看动态增长的日志文件。
    
*   `-n <NUM>`：显示文件的最后 `<NUM>` 行内容。
    
*   `-n +<NUM>`：显示从第 `<NUM>` 行到文件末尾的内容。
    

#### 常用用法

1.  **查看最新的请求日志**（持续显示）：
    
        tail -f ping.log
    
2.  **查看文件的最后 2 行**：
    
        tail -n 2 filename
    
3.  **查看文件从第 2 行到文件尾的内容**：
    
        tail -n +2 filename
    

* * *

### `head` 命令

`head` 命令用于显示文件的开头部分，默认显示文件的前 10 行内容。

#### 使用格式

    head [OPTION] [FILE...]

#### 常见选项

*   `-q`：不显示文件名。
    
*   `-v`：显示文件名。
    
*   `-c <NUM>`：显示文件的前 `<NUM>` 字节。
    
*   `-n <NUM>`：显示文件的前 `<NUM>` 行。
    

#### 常用用法

1.  **显示文件的前 20 行**：
    
        head -n 20 filename
    
2.  **显示文件的前 20 字节**：
    
        head -c 20 log2014.log
    
3.  **显示文件除了最后 10 行外的内容**：
    
        head -n -10 t.log
    

* * *

### `find` 命令

`find` 命令用于在文件系统中查找文件并执行特定的操作，如打印结果或执行命令。

#### 使用格式

    find [PATH] [OPTIONS] [EXPRESSION]

#### 常见选项

*   `-name <PATTERN>`：按文件名查找。
    
*   `-perm <MODE>`：按文件权限查找。
    
*   `-user <USER>`：按文件属主查找。
    
*   `-group <GROUP>`：按文件所属的组查找。
    
*   `-type <TYPE>`：按文件类型查找（如 `f` 普通文件，`d` 目录，`l` 符号链接）。
    
*   `-exec <COMMAND> {}`：对查找到的每个文件执行指定的命令。
    

#### 常用用法

1.  **查找 48 小时内修改过的文件**：
    
        find -atime -2
    
2.  **查找当前目录下所有 `.log` 结尾的文件**：
    
        find ./ -name '*.log'
    
3.  **查找 `/opt` 目录下权限为 777 的文件**：
    
        find /opt -perm 777
    
4.  **查找大于 1KB 的文件**：
    
        find -size +1000k
    
5.  **查找大小为 1000 字符的文件**：
    
        find -size +1000c
    

* * *

### `which` 命令

`which` 命令用于在 `PATH` 环境变量指定的目录中查找可执行文件的路径。它可以帮助你了解某个命令或者程序的安装位置。

#### 使用格式

    which [OPTION] PROGRAM_NAME...

#### 常见选项

*   `-n`：指定文件名长度，返回第一个长度大于或等于指定长度的文件。
    

#### 常用用法

1.  **查找 `go` 安装的绝对路径**：
    
        which go
    
    输出将显示 `go` 的绝对路径，例如：
    
        /usr/local/go/bin/go
    
2.  **查找命令 `git`**
    
        which git
    
    输出将显示 `git` 的绝对路径，例如：
    
        /usr/bin/git
    
    如果没有安装 `git`，则返回值为 1，且没有输出。
    

* * *

### `grep` 命令

`grep` 是一个强大的**文本搜索命令**，用于在文件中**查找符合条件的字符串**，支持正则表达式，可以非常高效地从大量文本中筛选信息。`grep` 代表 "Global Regular Expression Print"，即全局正则表达式打印。

#### 使用格式

    grep [OPTION] PATTERN [FILE...]

*   `PATTERN`：指定要查找的模式或正则表达式。
    
*   `[FILE...]`：指定要搜索的文件，多个文件之间空格分隔。如果不指定文件，`grep` 将从标准输入中读取。
    

#### 常见选项

*   `-A n`：显示匹配行后面的 `n` 行（`--after-context`）。
    
*   `-B n`：显示匹配行前面的 `n` 行（`--before-context`）。
    
*   `-C n`：显示匹配行前后 `n` 行（`--context`）。
    
*   `-c`：只输出符合模式的行数，而不是具体内容（`--count`）。
    
*   `-i`：忽略大小写（`--ignore-case`）。
    
*   `-l`：只列出符合模式的文件名（`--files-with-matches`）。
    
*   `-f`：从指定文件中读取要匹配的模式（`--file`）。
    
*   `-n`：显示匹配内容所在行的行号（`--line-number`）。
    
*   `-R` 或 `-r`：递归查找目录中的文件（`--recursive`）。
    

#### 正则表达式规则

*   `^`：匹配行的开始。例如：`^grep` 匹配所有以 `grep` 开头的行。
    
*   `$`：匹配行的结束。例如：`grep$` 匹配所有以 `grep` 结尾的行。
    
*   `.`：匹配任何一个字符（除换行符外）。例如：`gr.p` 匹配 `gr` 后跟一个任意字符，再跟 `p`。
    
*   `*`：匹配零个或多个前面的字符。例如：`*grep` 匹配任何以零个或多个空格后紧跟 `grep` 的行。
    
*   `.*`：匹配任意字符（除换行符外）零次或多次。例如：`gr.*p` 匹配 `gr` 和 `p` 之间有任何字符的行。
    
*   `[]`：匹配指定范围内的字符。例如：`[Gg]rep` 匹配 `Grep` 或 `grep`。
    
*   `[^]`：匹配不在指定范围内的字符。例如：`[^A-FH-Z]rep` 匹配任何不以 `A` 到 `F` 或 `H` 到 `Z`的字母开头，且后跟 `rep` 的行。
    
*   `\(..\)`：用于标记匹配字符。例如：`\(\(love\))`，将 `love` 标记为一个匹配组。
    
*   `\<` 和 `\>`：分别匹配单词的开始和结束。例如：`\bgrep\b` 只匹配 `grep` 作为完整单词的行。
    
*   `x\{m\}`：匹配字符 `x` 重复 `m` 次。例如：`0\{5\}` 匹配包含 5 个 `0` 的行。
    
*   `x\{m,n\}`：匹配字符 `x` 至少 `m` 次，最多 `n` 次。例如：`o\{5,10\}` 匹配包含 5 到 10 个 `o`的行。
    

#### 常用示例

1.  **查找包含 `go` 的进程**  
    通过管道将 `ps -ef` 的输出传递给 `grep`，查找进程中包含 `go` 的行：
    
        ps -ef | grep go
    
2.  **查找文件中出现的某个关键词**  
    查找文件 `filename` 中包含 `lcc` 的行：
    
        grep "lcc" filename
    
3.  **统计文件中某个关键词出现的行数**  
    输出文件 `filename` 中包含 `lcc` 的行数：
    
        grep -c "lcc" filename
    
4.  **显示关键词所在行的内容和行号**  
    输出文件 `filename` 中包含 `lcc` 的行及其行号：
    
        grep -n "lcc" filename
    
5.  **查找并显示匹配的行内容**  
    使用 `cat` 输出文件内容，并通过管道将其传递给 `grep` 查找关键词：
    
        cat filename | grep "lcc"
    
6.  **显示匹配行前后 3 行的内容**  
    查找文件 `filename` 中包含 `lcc` 的行，并显示匹配行前后 3 行：
    
        grep -C 3 "lcc" filename
    
7.  **忽略大小写查找关键词**  
    查找文件 `filename` 中不区分大小写的 `lcc`：
    
        grep -i "lcc" filename
    
8.  **递归查找目录中的文件**  
    在当前目录及其子目录中查找所有包含 `lcc` 的文件：
    
        grep -r "lcc" .
    
9.  **从文件中读取关键词进行搜索**  
    使用文件 `keywords.txt` 中的关键词进行搜索：
    
        grep -f keywords.txt filename
    

* * *

### `cp` 命令

`cp` 命令用于复制文件或目录，可以将一个源文件或多个源文件复制到指定目标。

#### 使用格式

    cp [OPTION] SOURCE DEST

#### 常见选项

*   `-a`：保留文件属性并复制目录内容。
    
*   `-f`：强制覆盖目标文件，不提示。
    
*   `-i`：覆盖目标文件前提示确认。
    
*   `-p`：保留文件的修改时间和权限。
    
*   `-r`：复制目录及其内容。
    
*   `-l`：创建硬链接，而不是复制文件。
    

#### 常用用法

1.  **复制文件并保持文件时间，如果文件已存在，则提示确认**：
    
        cp -ai filename1 filename2
    
2.  **复制目录下的所有文件到新目录**：
    
        cp -r test/ newtest
    

* * *

### `mv` 命令

`mv` 命令用于移动文件或重命名文件。当目标为目录时，`mv` 会将文件或目录移动到目标目录；当目标为文件时，`mv` 会重命名文件。

#### 使用格式

    mv [OPTION] SOURCE DEST

#### 常见选项

*   `-b`：在覆盖目标文件之前创建备份。
    
*   `-i`：在覆盖文件前询问用户是否确认覆盖。
    
*   `-f`：强制覆盖文件，不询问。
    
*   `-n`：不覆盖已存在的文件。
    
*   `-u`：只有当源文件比目标文件新或者目标文件不存在时才执行移动操作。
    

#### 常用用法

1.  **将 `filename1` 重命名为 `filename2`**：
    
        mv filename1 filename2
    
2.  **将 `filename1` 和 `filename2` 移动到上一级目录中的 `test` 目录**：
    
        mv filename1 filename2 ../test/
    
3.  **将 `file1` 改名为 `file2`，如果 `file2` 已经存在，则询问是否覆盖**：
    
        mv -i file1 file2
    
4.  **将当前目录下的所有文件移动到上一级目录**：
    
        mv * ../
    

* * *

### `rm` 命令

`rm` 命令用于删除文件或目录。使用 `-r` 选项时，可以删除目录及其内容；使用 `-f` 时，强制删除，不会提示确认。

#### 使用格式

    rm [OPTION] NAME

#### 常见选项

*   `-i`：删除前逐一询问确认。
    
*   `-f`：强制删除，不询问确认。
    
*   `-r`：递归删除目录及其内容。
    

#### 常用用法

1.  **删除所有 `.filename` 文件，删除前逐一询问确认**：
    
        rm -i *.filename
    
2.  **删除 `test` 目录及其中的所有文件，无需确认**：
    
        rm -rf test
    
3.  **删除所有以 `-f` 开头的文件**：
    
        rm f*
    

这些命令在文件管理、重命名、删除等操作中非常常用，可以有效地进行文件处理。

* * *

### `touch` 命令

`touch` 命令用于修改文件或目录的时间属性，包括**访问时间（atime）**和**修改时间（mtime）**。如果指定的文件不存在，`touch` 将创建一个新的空文件。

#### 使用格式

    touch [OPTION] [FILE...]

#### 常见选项

*   `-a`：修改文件的访问时间（atime）。
    
*   `-m`：修改文件的修改时间（mtime）。
    
*   `-c`：如果文件不存在，则不会创建新文件（与 `--no-create` 相同）。
    
*   `-f`：此选项为保留选项，与其他 UNIX 系统兼容。
    
*   `-r <FILE>`：使用参考文件 `<FILE>` 的时间属性。
    
*   `-d <DATE>`：使用指定的日期和时间来设置文件时间，日期格式可以多种多样。
    
*   `-t <TIME>`：设定文件的时间记录，格式与 `date` 命令类似。
    
*   `--no-create`：如果文件不存在，不会创建新文件。
    
*   `--help`：显示帮助信息。
    
*   `--version`：显示版本信息。
    

#### 常用用法

1.  **修改文件的时间属性为当前系统时间**：
    
        touch testfile
    
2.  **新建一个空文件**：
    
        touch filename
    
    如果 `filename` 不存在，将创建一个空白文件。
    

* * *

### `vim` 命令

`vim` 是一种强大的文本编辑器，基于 `vi` 编辑器发展而来，支持代码补全、编译及错误跳转等功能，广泛用于编程。

#### 编辑模式

*   **命令模式（Command mode）**：在此模式下，用户可以执行操作命令，如删除、复制、粘贴、保存文件等。
    
*   **输入模式（Insert mode）**：在此模式下，用户可以直接输入文本。
    
*   **底线命令模式（Last line mode）**：在此模式下，用户可以输入文件保存、退出等命令。
    

#### 切换模式

*   **i、o、a**：切换到输入模式，以便输入文本。
    
*   **ESC**：从输入模式返回到命令模式。
    
*   **:（冒号）**：进入底线命令模式。
    

#### 常用命令

*   **`:q`**：退出 Vim。
    
*   **`:wq`**：保存文件并退出。
    
*   **`:wq!`**：强制保存文件并退出。
    
*   **`:q!`**：强制退出 Vim，不保存文件。
    

#### 常用操作

1.  **打开文件并跳到第 10 行**：
    
        vim +10 filename
    
2.  **进入文件后跳到第 10 行**：
    
        vim filename
    
    然后在文件内输入 `:10` 跳转至第 10 行。
    

* * *

### `wc` 命令

`wc`（word count）命令是一个简单而强大的工具，能够快速**获取文件的行数、字数、字符数或字节数**。通过与其他命令结合使用，`wc` 也可以帮助你对命令输出进行统计分析。

#### 使用格式

    wc [OPTION] [FILE...]

#### 常见选项

*   `-c`：统计字节数（`--bytes`）。
    
*   `-l`：统计行数（`--lines`）。
    
*   `-m`：统计字符数（`--chars`），与 `-c` 不同，`-m` 按字符而非字节计算。
    
*   `-w`：统计单词数（`--words`）。一个单词由空白字符、换行符或其他分隔符分隔。
    

#### 常用示例

1.  **查找文件的行数、单词数、字节数**  
    统计 `text.txt` 文件的行数、单词数和字节数：
    
        wc text.txt
    
    示例输出：
    
        7 8 70 test.txt
    
    其中：
    

*   `7` 表示行数
    
*   `8` 表示单词数
    
*   `70` 表示字节数
    

3.  **统计输出结果的行数**  
    使用 `cat` 显示文件内容，并通过管道将其传递给 `wc`，统计输出结果的行数：
    
        cat test.txt | wc -l
    
    输出：
    
        7
    
    表示文件中有 7 行。
    
4.  **统计文件的字符数**  
    统计 `text.txt` 文件的字符数：
    
        wc -m text.txt
    
5.  **统计文件中的单词数**  
    统计 `text.txt` 文件的单词数：
    
        wc -w text.txt
    

* * *

### `cd` 命令

`cd`（change directory）命令用于改变当前工作目录。它允许你在文件系统中导航到不同的目录。

#### 使用格式

    cd [目录名]

#### 常见用法

1.  **进入根目录**
    
        cd /
    
    进入文件系统的根目录。
    
2.  **进入用户的 home 目录**
    
        cd ~
    
    `~` 表示当前用户的主目录，通常是 `/home/用户名`。
    
3.  **进入上一次工作路径**
    
        cd -
    
    返回到上一个工作路径。
    
4.  **跳到当前目录的上两层**
    
        cd ../..
    
    使用 `..` 代表上级目录，两个 `..` 跳过两层目录。
    

* * *

### `ls` 命令

`ls`（list）命令用于列出目录内容，包括文件和子目录。它是最常用的查看目录内容的命令。

#### 使用格式

    ls [OPTION] [目录名]

#### 常见选项

*   `-a`：列出所有文件，包括以 `.` 开头的隐藏文件。
    
*   `-A`：列出所有文件，除了 `.` 和 `..`。
    
*   `-r`：反向排序（按逆序排列）。
    
*   `-t`：按修改时间排序文件。
    
*   `-S`：按文件大小排序。
    
*   `-h`：以易读的格式显示文件大小（例如：K、M、G 等）。
    
*   `-l`：显示文件的详细信息，包括权限、所有者、文件大小、修改时间等。
    

#### 常用示例

1.  **列出当前目录的所有文件，包括隐藏文件**
    
        ls -a
    
2.  **以详细信息显示当前目录的文件**
    
        ls -l
    
3.  **按文件大小排序列出当前目录的文件**
    
        ls -S
    
4.  **按文件修改时间排序列出当前目录的文件**
    
        ls -t
    

* * *

### `mkdir` 命令

`mkdir`（make directory）命令用于创建新的目录。

#### 使用格式

    mkdir [OPTION] dirName

#### 常见选项

*   `-m`：指定创建目录时的权限。
    
*   `-p`：如果路径中的父目录不存在，创建所有必要的目录。
    

#### 常用示例

1.  **在当前工作目录下创建名为 `t` 的目录**
    
        mkdir t
    
2.  **在 `tmp` 目录下创建路径为 `test/t1/t` 的目录，如果父目录不存在则自动创建**
    
        mkdir -p /tmp/test/t1/t
    

* * *

### `pwd` 命令

`pwd`（print working directory）命令用于显示当前工作目录的绝对路径。

#### 使用格式

    pwd

#### 常见用法

1.  **查看当前工作目录的路径**
    
        pwd
    
    此命令将输出你当前所在的目录路径。
    

* * *

### `ifconfig` 命令

`ifconfig`（interface configuration）命令用于查看和配置网络接口。它可以显示网络接口的状态、IP 地址、MAC 地址等信息。

#### 使用格式

    ifconfig [OPTION] [INTERFACE]

#### 常见用法

1.  **显示所有网络接口的信息**
    
        ifconfig -a
    
    显示系统中所有网络接口的详细信息。
    
2.  **查看特定网络接口（如 `eth0`）的信息**
    
        ifconfig eth0
    
3.  **启用或禁用网络接口**
    

*   启用接口：
    
        ifconfig eth0 up
    
*   禁用接口：
    
        ifconfig eth0 down
    

* * *

### `ping` 命令

`ping` 命令用于测试网络连接，检查目标主机是否可达。它使用 ICMP 协议发送请求并等待回应。

#### 使用格式

    ping [OPTIONS] DESTINATION

#### 常见用法

1.  **测试与目标主机（如 `www.baidu.com`）的连接**
    
        ping www.baidu.com
    
    此命令将发送数据包到 `www.baidu.com`，并显示响应时间。
    
2.  **指定发送的请求次数**
    
        ping -c 4 www.baidu.com
    
    发送 4 个请求包后停止。
    
3.  **测试本地回环地址（127.0.0.1）的连接**
    
        ping 127.0.0.1
    
    用于检查本机的网络栈是否正常。
    

* * *

### `kill` 命令

`kill` 命令用于发送信号到指定进程，通常用于**终止进程**。默认情况下，`kill` 会发送 SIGTERM（信号 15），请求进程正常退出。如果进程无法响应，可以使用 SIGKILL（信号 9）强制终止进程。

#### 使用格式

    kill [OPTION] PID

#### 常见选项

*   `-l`：列出所有信号的名称。
    
*   `-a`：不限制命令名和进程号的对应关系。
    
*   `-p`：只打印进程号，不发送任何信号。
    
*   `-s`：指定发送的信号类型。
    
*   `-u`：指定用户，发送信号给指定用户的进程。
    

#### 常见用法

1.  **列出所有信号名称**
    
        kill -l
    
    这个命令会显示所有可用的信号及其编号。
    
2.  **查找端口占用情况** 在终止进程前，可以使用 `lsof` 命令查找端口的占用情况：
    
        lsof -i:8998
    
    这会列出占用 8998 端口的进程。![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmreF5QWBUFCbNIJg126W0IcIRQdLibgiaBWfJcVAEBc0XyiaLFz06ZJyYLEIVpSibGrgVLrkXBX0AE1g/640?wx_fmt=png&from=appmsg)
    
3.  **强制终止进程** 如果进程无法正常退出，可以使用 `kill -9` 强制终止：
    
        kill -9 pid
    
    其中 `pid` 是进程 ID。
    

* * *

### `top` 命令

`top` 命令实时显示系统的进程、内存和 CPU 使用情况。

#### 使用格式

    top [OPTION]

#### 常见选项

*   `-c`：显示完整的进程命令行。
    
*   `-s`：保密模式（隐藏用户名等信息）。
    
*   `-p`：只显示指定进程。
    
*   `-n`：指定更新的次数。
    

#### 常用用法

1.  **显示完整命令行**：
    
        top -c
    
2.  **显示指定进程**（例如进程号为 `1234`）：
    
        top -p 1234
    
3.  **指定显示更新次数**（显示 5 次）：
    
        top -n 5
    
4.  **保密模式**：
    
        top -s
    

* * *

### `whoami` 命令

`whoami` 命令用于显示当前执行命令的用户的用户名。

#### 使用格式

    whoami

#### 常见用法

1.  **查看当前用户的用户名**：
    
        whoami
    

* * *

### `sudo -iu` 命令

`sudo -iu` 命令用于切换到指定用户并启动一个交互式 shell。

#### 使用格式

    sudo -iu username

#### 常见用法

1.  **切换到指定用户并启动一个交互式 shell**：
    
        sudo -iu username
    

* * *

### `scp` 命令

`scp`（secure copy）命令用于在本地和远程 Linux 系统之间安全地复制文件或目录。

#### 使用格式

    scp [OPTION] source_file user@remote_ip:/remote/directory

#### 常见选项

*   `-r`：递归复制目录。
    
*   `-P`：指定远程服务器的端口。
    
*   `-i`：指定用于身份验证的 SSH 密钥文件。
    
*   `-l`：限制带宽。
    
*   `-C`：启用压缩。
    
*   `-v`：显示详细的传输过程。
    

#### 常用用法

1.  **上传文件到远程服务器**：
    
        scp local_file user@remote_ip:/remote/directory
    
2.  **下载文件从远程服务器到本地**：
    
        scp user@remote_ip:/remote/file /local/directory
    
3.  **递归复制目录**：
    
        scp -r local_directory user@remote_ip:/remote/directory
    
4.  **限制带宽为 1000 Kbit/s**：
    
        scp -l 1000 local_file user@remote_ip:/remote/directory
    
5.  **使用自定义端口（例如端口 2222）**：
    
        scp -P 2222 local_file user@remote_ip:/remote/directory
    

* * *

### `ssh` 命令

`ssh`（Secure Shell）用于安全地远程登录到远程计算机或执行远程命令。

#### 使用格式

    ssh [OPTION] [USER@]HOST [COMMAND]

#### 常见选项

*   `-p`：指定连接的端口。
    
*   `-i`：使用指定的私钥文件进行身份验证。
    
*   `-X`：启用 X11 转发（用于图形界面应用）。
    
*   `-T`：禁用伪终端分配（用于执行命令而不是交互式会话）。
    
*   `-v`：详细模式，输出调试信息。
    

#### 常用用法

1.  **通过 SSH 登录远程主机**：
    
        ssh username@hostname
    
2.  **通过 SSH 登录指定端口**：
    
        ssh -p 2222 username@hostname
    
3.  **使用私钥文件进行 SSH 登录**：
    
        ssh -i /path/to/private_key username@hostname
    
4.  **执行远程命令而不进入交互式会话**：
    
        ssh username@hostname "ls -l"
    

* * *

### `tar` 命令

`tar` 命令用于打包和压缩文件。

#### 使用格式

    tar [OPTION] [FILE]

#### 常见选项

*   `-c`：创建一个新的归档文件。
    
*   `-x`：解压归档文件。
    
*   `-f`：指定归档文件名。
    
*   `-v`：在操作时显示详细信息（verbose）。
    
*   `-z`：通过 `gzip` 压缩归档文件。
    
*   `-j`：通过 `bzip2` 压缩归档文件。
    
*   `-J`：通过 `xz` 压缩归档文件。
    
*   `-C`：解压时指定目录。
    

#### 常用用法

1.  **创建一个 tar 归档文件**：
    
        tar -cvf archive.tar file1 file2
    
2.  **创建一个 tar.gz 归档文件**：
    
        tar -czvf archive.tar.gz file1 file2
    
3.  **解压 tar 归档文件**：
    
        tar -xvf archive.tar
    
4.  **解压 tar.gz 归档文件**：
    
        tar -xzvf archive.tar.gz
    
5.  **将 tar 文件解压到指定目录**：
    
        tar -xzvf archive.tar.gz -C /path/to/directory
    

* * *

### `apt` 命令

`apt` 命令是用于 Debian 及其衍生发行版（如 Ubuntu）上管理包的软件包管理工具。

#### 使用格式

    apt [OPTION] [COMMAND]

#### 常见选项

*   `update`：更新本地的包索引。
    
*   `upgrade`：升级已安装的包。
    
*   `install`：安装新的包。
    
*   `remove`：删除已安装的包。
    
*   `search`：搜索可用的软件包。
    
*   `show`：显示软件包的详细信息。
    

#### 常用用法

1.  **更新软件包索引**：
    
        sudo apt update
    
2.  **升级所有可升级的包**：
    
        sudo apt upgrade
    
3.  **安装新的软件包**：
    
        sudo apt install package_name
    
4.  **删除软件包**：
    
        sudo apt remove package_name
    
5.  **搜索软件包**：
    
        apt search package_name
    

* * *

### `yum` 命令

`yum`（Yellowdog Updater, Modified）是用于 Red Hat 系列发行版（如 CentOS、RHEL）上的包管理工具。

#### 使用格式

    yum [OPTION] [COMMAND]

#### 常见选项

*   `install`：安装软件包。
    
*   `remove`：卸载软件包。
    
*   `update`：更新已安装的软件包。
    
*   `search`：搜索软件包。
    
*   `info`：显示软件包的详细信息。
    
*   `list`：列出所有可用或已安装的软件包。
    

#### 常用用法

1.  **安装新的软件包**：
    
        sudo yum install package_name
    
2.  **卸载软件包**：
    
        sudo yum remove package_name
    
3.  **更新所有可用的软件包**：
    
        sudo yum update
    
4.  **搜索软件包**：
    
        yum search package_name
    
5.  **查看软件包的详细信息**：
    
        yum info package_name
    

* * *

### `rpm` 命令

`rpm`（Red Hat Package Manager）命令用于管理 `.rpm` 软件包，支持安装、卸载、查询和升级软件包。

#### 使用格式

    rpm [OPTION] PACKAGE_NAME

#### 常见选项

*   `-i`：安装软件包。
    
*   `-e`：删除软件包。
    
*   `-q`：查询软件包信息。
    
*   `-v`：显示详细输出。
    
*   `-h`：显示安装进度。
    
*   `--nodeps`：跳过依赖检查。
    
*   `-qa`：列出所有已安装的包。
    
*   `-qi`：查看已安装软件包的详细信息。
    

#### 常用用法

1.  **查看已安装的所有软件包**：
    
        rpm -qa
    
2.  **查看与 `jdk` 相关的已安装软件包**：
    
        rpm -qa | grep jdk
    
3.  **删除软件包**（跳过依赖检查）：
    
        rpm -e --nodeps package_name
    
4.  **安装软件包**：
    
        rpm -ivh package_name.rpm
    
5.  **查询已安装软件包的详细信息**：
    
        rpm -qi package_name
    

  

  

热门合集回顾

欢迎订阅我们的Cookbook知识合集，目前《**MySQL数据库**》、《Redis**数据库**》和 《**Go语言**》等已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQl7ZWgibZwFCfq5LKkol8ld1XOU3jIiccf0u9aMI2xMLMTA1opQZgGxLDicbVZbtfsbDxEGcDN5npQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3863027493087100937&scene=173&sessionid=1740445291&enterid=1740445292&from_msgid=2247484754&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2bHib5IibxYuiaylKicCUqaicIgibvsrZzYyM4zfALY1DNDfx4wrHIEoGk6wA/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3872358459978956805&scene=173&sessionid=1740535581&enterid=1740535582&from_msgid=2247484881&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkwZaozibeePjvAFiaLhkXNPzRNcZGQAaoKeE0t2ay78nG7GTYOzYicdNwaTqrqbtVE87thE9z1armew/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3874583087514271749&scene=173&subscene=&sessionid=svr_f2d6b3390fc&enterid=1740710012&from_msgid=2247485127&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmJrNdnZf2icvLsDk3V223j9QCt0dY3FX1XEEdtZVyVq1hyBREAXF5XhOeXS1BbxV0yAVCfPKiaMYwA/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3878204015292858377&scene=126#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmJrNdnZf2icvLsDk3V223j9aVriboJlWGW8o32nBlHPRnLtf58ZoYRXD05G5I4TiclRrJLnxyJE9g0A/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3877512012947144711&scene=126#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZcjzIdDwqQNYnFw7cqW9ef5aMiav3BJgGG4uOCV08r0HGho8ib9TjiaiaibQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247485348&idx=1&sn=6f7de0df609ad0691e1ce455496d54da&scene=21#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZ0qadWkMmy4ZfZDkQF1TtVmLqnaJ261iblulm1urVt4qGFC8HQ9USxLQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3972105647054798849&subscene=0&scenenote=https%3A%2F%2Fmp.weixin.qq.com%2Fs%3F__biz%3DMzA4Mzc2ODc2Ng%3D%3D%26mid%3D2247485421%26idx%3D1%26sn%3D267c15faff0411888333239cd291bdf7%26chksm%3D9ee0f862243f8e9eedbacfc5eb579c2a6e395ba5d12718333edfcd6d715274662f43964a2511%26scene%3D0%26xtrack%3D1%26key%3Ddaf9bdc5abc4e8d031669e4b31ad03bd0a7f85f6d20be04bf15348ab596d84fbdbb706c98a946ad38ff311172496c5ae0d0531a127036b1a8f512e4810b3098bc64e63dda6dd815bc64b90ee3a0833576126ce9daed7338358e30de14e7969144807abc03f0e99d6ee0954e2c3ad502bab1c97d39fcdbd1ad1df7980f44bd44c%26ascene%3D15%26uin%3DMTI3Nzg3ODg3MQ%253D%253D%26devicetype%3DiMac%2BMac14%252C9%2BOSX%2BOSX%2B13.2.1%2Bbuild\(22D68\)%26version%3D13080215%26nettype%3DWIFI%26lang%3Dzh_CN%26session_us%3Dgh_c0ff303a35ed%26countrycode%3DBS%26fontScale%3D100%26exportkey%3Dn_ChQIAhIQt1dM2ihFkEuCCMQ%252FjktHxhKQAgIE97dBBAEAAAAAAHIWMWwxOt8AAAAOpnltbLcz9gKNyK89dVj0dRkMjH9qU6WPPx%252Bb4DJK5it%252FUJHUyCfrLVw%252Bns6nxwkXSMrAK%252FhSRI5sePAkn%252FGPf%252Bf9KQvdqCH3tdI2jEGojvCG9M02%252Bk2XkA8DQAYI%252B2aXTBegDXEU1SBJSZohAQ4JZUjGhV3bv2harb09%252BUc4RRvgmX4agT7VU76p2UExOgzE2ffbxrnZX9wzzypczcgt48sGlXt83jwbP8SXkR3nGzU3rZwDIVxmYs1M9FUD7Un8Ivb898JEEuxvqClmwGpjLFjmy4s3Dt22wVY8r2MTDXCiWwc80oOmQuSsABMIAEN%252BXVu8UiC6XW6s%26acctmode%3D0%26pass_ticket%3DSMWcH0UcP3qj3%252BPtVz3tmk4JrwibxgZW6QJtllCatjtgDzt2erRTWK1vVRlY1Q2F%26wx_header%3D0%26fasttmpl_type%3D0%26fasttmpl_fullversion%3D7724756-zh_CN-zip%26fasttmpl_flag%3D1&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_jpg/BcFGiaibWRapnGojfkiaZ2TYia6h8N8d0WF3mKYBEmJDLLWqXV6VY88OlGOricaNd430In5LXibSmGsM3L5s8knJG4UQ/640?wx_fmt=jpeg&from=appmsg&watermark=1&tp=wxpic&wxfrom=5&wx_lazy=1)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=4026982702766342159&scene=126#wechat_redirect)

  

交流群

  

![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRaplyFHkECRJia53jeJzvw3iaI1PzYaf8I4x6PV6ekINKz1mjLqrZe4xw0GNVXcPyYxTQx1Uypbc4lQ3w/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)

  

  

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言