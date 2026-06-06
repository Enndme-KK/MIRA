     消息队列之RabbitMQ（上） \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

消息队列之RabbitMQ（上）
================

原创 李歘歘 编程Cookbook 2025-06-04 10:13 山西

> 原文地址: [https://mp.weixin.qq.com/s/7sE\_4FkWvUrn9n\_yIzmvwA](https://mp.weixin.qq.com/s/7sE_4FkWvUrn9n_yIzmvwA)

> 大家好，这里是编程Cookbook。之前系统的介绍了消息队列（MQ）的基本内容，本文将系统性地介绍 其具体实现——RabbitMQ 的核心概念、工作原理及高级特性等。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkks19eJiacibPicPyIQoRsG7xsnLPBeM3IN4WTa7ZPp9QWCOMq8aukM4ucsBbJOnxKCKPDEq8XbEOLg/640?wx_fmt=png&from=appmsg)

* * *

**目录**

*   一、基础概念类
    

*   RabbitMQ 应用场景
    
*   RabbitMQ 基本架构和核心组件
    
*   RabbitMQ 中的消费者和生产者
    
*   Broker（代理服务器）核心组件
    
*   RabbitMQ的虚拟主机（Virtual Host，简称 vhost）
    
*   RabbitMQ 的五种模式
    

*   二、工作原理类
    

*   RabbitMQ 常见的路由策略
    
*   RabbitMQ 的流控机制（Flow Control）
    
*   死信队列
    
*   延迟队列
    
*   重试队列
    
*   优先级队列
    
*   镜像队列（Mirrored Queue）
    
*   RabbitMQ消费位点（Offset）实现——消息确认机制
    
*   幂等性
    

  

* * *

一、基础概念类
-------

### RabbitMQ 应用场景

RabbitMQ 是一个开源的消息代理软件，实现了高级消息队列协议（AMQP），用于在分布式系统中传递消息。它支持多种消息协议，并提供了可靠的消息传递、灵活的路由、集群和高可用性等功能。主要应用场景如下：

1.  **异步处理**：
    

*   **任务队列**：将耗时任务放入队列，由后台工作进程异步处理，提升系统响应速度。
    
*   **事件驱动架构**：通过消息传递解耦系统组件，增强可扩展性和可维护性。
    

3.  **应用解耦**：
    

*   **微服务通信**：在微服务架构中，RabbitMQ 作为中间件，实现服务间的异步通信，降低耦合度。
    
*   **模块解耦**：将不同模块通过消息队列连接，减少直接依赖，简化系统设计。
    

5.  **流量削峰**：
    

*   **突发流量处理**：在高流量场景下，RabbitMQ 作为缓冲区，平滑处理请求，避免系统过载。
    
*   **负载均衡**：通过队列分配任务，平衡系统负载，提升稳定性。
    

7.  **日志处理（用kafka更好）**：
    

*   **日志收集**：将日志消息发送到 RabbitMQ，由消费者统一处理，适用于分布式系统的日志管理。
    
*   **实时分析**：结合流处理框架，实时处理和分析日志数据。
    

9.  **消息广播**：
    

*   **发布/订阅模式**：支持消息广播，适用于新闻推送、通知等需要一对多分发的场景。
    
*   **多播**：将消息发送到多个消费者，适用于需要并行处理的场景。
    

11.  **跨平台通信**：
     

*   **异构系统集成**：RabbitMQ 支持多种协议，便于不同平台和语言的应用集成。
    
*   **跨数据中心通信**：通过 Federation 和 Shovel 插件，实现跨数据中心的消息传递。
    

### RabbitMQ 基本架构和核心组件

#### 1\. 生产者（Producer）

*   **定义**：生产者是消息的发送方，负责**创建消息并将其发送到 RabbitMQ 的 Broker 中**。
    
*   **工作流程**：生产者首先会创建一个消息对象，该对象包含消息的内容和一些属性（如消息的优先级、过期时间等）。然后，生产者通过连接到 Broker 的某个交换器（Exchange），将消息发送出去。
    

#### 2\. 消费者（Consumer）

*   **定义**：消费者是消息的接收方，负责从 RabbitMQ 的 Broker 中获取消息并进行处理。
    
*   **工作流程**：消费者会与 Broker 建立连接，并订阅一个或多个队列（Queue）。当队列中有新消息到达时，Broker 会将消息推送给订阅该队列的消费者，或者消费者主动从队列中拉取消息。
    

#### 3\. 代理服务器（Broker）

*   **定义**：Broker 是 RabbitMQ 的核心，它是一个**中间代理**，负责**接收、存储和转发消息**。可以将其看作是一个消息队列服务器的实例。包含如下**内部组件**：
    
*   **交换器（Exchange）**
    

*   **定义**：交换器是**消息路由的核心组件**，它接收生产者发送的消息，并根据**预设的路由规则和消息的`路由键`将消息路由到一个或多个队列中**。
    
*   **类型**：RabbitMQ 提供了多种类型的交换器，如**直连交换器（Direct Exchange）**、**主题交换器（Topic Exchange）**、**扇形交换器（Fanout Exchange）**和**头交换器（Headers Exchange）**，不同类型的交换器采用**不同的路由算法**。
    

*   **队列（Queue）**
    

*   **定义**：队列是**消息的存储缓冲区**，用于**存储从交换器路由过来的消息**。一个队列可以有多个消费者订阅。
    
*   **特性**：队列具有**持久化**和**非持久化**之分，持久化队列可以在 Broker 重启后保留消息，而非持久化队列在 Broker 重启后消息会丢失。
    

*   **绑定（Binding）**
    

*   **定义**：绑定是**交换器和队列之间的关联关系**，它**定义了交换器如何将消息路由到队列**。绑定通常会**指定一个绑定键**（Binding Key），**交换器根据绑定键和消息的路由键（Routing Key）来决定将消息路由到哪些队列**。
    

#### 4\. 虚拟主机（Virtual Host）

*   **定义**：虚拟主机是 RabbitMQ 中的一个逻辑概念，它为不同的用户或应用程序提供了独立的命名空间和资源隔离。**每个虚拟主机**都有自己**独立的交换器、队列和绑定**，不同**虚拟主机之间相互隔离，互不影响**。
    
*   **作用**：虚拟主机可以提高系统的安全性和可管理性，允许不同的用户或应用程序在同一个 Broker 上使用独立的消息队列环境。
    

#### 5\. 连接（Connection）

*   **定义**：连接是客户端（生产者或消费者）与 Broker 之间的 TCP 连接，用于**在客户端和 Broker 之间传输数据**。
    
*   **工作流程**：客户端在与 Broker 进行通信之前，需要先建立一个连接。连接建立后，客户端可以通过该连接创建一个或多个通道（Channel）。
    

#### 6\. 通道（Channel）

*   **定义**：通道是**建立在连接之上的轻量级连接**，它是**客户端与 Broker 之间进行通信的逻辑链路**。**一个连接可以包含多个通道**。
    
*   **作用**：使用通道的主要目的是**减少 TCP 连接的开销**，因为创建和销毁 TCP 连接的成本较高，而**通道的创建和销毁成本相对较低**。客户端可以**通过通道来执行各种操作，如创建交换器、队列、发送和接收消息等**。
    

RabbitMQ 的这些核心组件相互协作，形成了一个高效、可靠的消息传递系统，能够满足不同场景下的消息通信需求。

### RabbitMQ 中的消费者和生产者

#### 1\. 生产者（Producer）

*   **定义**：生产者是**消息的发送方**，负责**创建消息并将其发送到 RabbitMQ 的`交换机（Exchange）`**。
    
*   **工作流程**：
    

1.  生产者将消息发送到交换机。
    
2.  交换机会根据预定义的规则（如路由键、绑定关系等）将消息路由到一个或多个队列。
    
3.  如果消息无法被路由到任何队列（例如没有匹配的绑定规则），消息可能会被丢弃或返回给生产者（取决于配置）。
    

*   **特点**：
    

*   生产者不需要知道消息最终会被哪个消费者处理。
    
*   生产者**只与交换机交互**，不直接与队列通信。
    
*   支持多种消息模式，如点对点、发布/订阅等。
    

* * *

#### 2\. 消费者（Consumer）

*   **定义**：消费者是**消息的接收方**，负责**从`队列`中获取消息并进行处理**。
    
*   **工作流程**：
    

1.  消费者订阅一个或多个队列。
    
2.  当队列中有消息时，RabbitMQ 会将消息推送给消费者（或消费者主动拉取消息）。
    
3.  消费者处理完消息后，可以向 RabbitMQ 发送确认（ACK），表示消息已成功处理。如果处理失败，消费者可以选择拒绝消息（NACK）或重新入队。
    

*   **特点**：
    

*   消费者**只与队列交互**，不直接与生产者或交换机通信。
    
*   多个消费者可以同时订阅同一个队列，RabbitMQ 会**以轮询的方式将消息分发给消费者**（默认行为）。
    
*   消费者**可以手动或自动确认消息，确保消息的可靠传递**。
    

* * *

#### 3\. 生产者和消费者的关系

*   **解耦**：生产者和消费者之间**没有直接依赖，它们通过 RabbitMQ 的`交换机`和`队列`进行通信**。
    
*   **异步通信**：生产者发送消息后无需等待消费者处理，消费者可以在消息到达队列后异步处理。
    
*   **灵活性**：生产者和消费者`可以独立扩展或修改`，不会影响对方。
    

* * *

### Broker（代理服务器）核心组件

Broker 是一个完整的消息代理服务实例，是整个消息系统运行的基础，它提供了消息存储、路由和转发等核心功能。而 Exchange、Queue 和 Binding 是 Broker 内部实现这些功能的重要组件，它们共同构成了 Broker 的消息处理架构。

#### Exchange 交换器的类型及其路由规则（Direct、Topic、Fanout、Headers）

RabbitMQ 中，消息路由是通过 Exchange（交换器）和 Binding（绑定）来实现的。交换机是消息进入 RabbitMQ 的第一站，负责接收生产者发送的消息，并根据特定的规则将消息路由到一个或多个队列，常见的路由策略包括：

*   **Direct Exchange**：根据路由键（Routing Key）精确匹配队列。
    
*   **Fanout Exchange**：将消息广播到所有绑定的队列。
    
*   **Topic Exchange**：根据路由键的模式匹配队列。
    
*   **Headers Exchange**：根据消息头属性匹配队列。
    

详细介绍如下：

交换器类型

匹配规则

示例

适合场景

直连交换器（Direct Exchange）

根据消息的路由键和绑定键进行`精确匹配`，当二者完全相同时，消息会被路由到与之绑定的队列

生产者发送路由键为 “order.paid” 的消息到直连交换器，若有队列通过绑定键 “order.paid” 与该交换器绑定，此消息会被路由到该队列

**用户通知系统**

：如电商系统中，根据**不同用户操作**（支付成功、订单发货等）精准推送通知。

主题交换器（Topic Exchange）

使用`模糊匹配`，路由键和绑定键可包含特殊字符。“\*” 匹配一个单词，“#” 匹配零个或多个单词

若队列绑定键是 “order.#”，路由键为 “order.paid”、“order.canceled” 的消息会被路由到该队列；若绑定键是 “\*.paid”，只有以 “.paid” 结尾且前面只有一个单词的路由键对应的消息会被路由到该队列

1. **新闻资讯系统**：根据不同的新闻主题（如 “sports.#” 匹配所有体育新闻）将新闻推送给不同的订阅者。  
2. **电商营销系统**：根据商品类别和营销活动类型（如 “clothes.discount.#” 处理服装类折扣活动消息）进行消息分发。

扇形交换器（Fanout Exchange）

`忽略路由键，将接收到的消息广播到所有与之绑定的队列中`

，只要队列与交换器有绑定关系，无论路由键是什么，消息都会被发送到这些队列

生产者向扇形交换器发送消息，不管路由键是什么，所有绑定到该交换器的队列都会收到该消息

1. **配置更新**：当系统配置更新时，将更新消息广播到所有相关服务的队列，让各服务及时更新配置。  
2. **系统通知**：向所有在线用户或服务发送系统维护、升级等通知。

头交换器（Headers Exchange）

不依赖路由键，`根据消息的头部属性（Headers）和绑定的头部参数进行匹配`，可通过 “x - match” 参数指定匹配方式，“all” 表示所有头部属性都要匹配，“any” 表示只要有一个头部属性匹配即可

若绑定的头部参数设置为 “type: email” 且 “x - match: all”，只有消息头部属性中同时包含 “type: email” 的消息才会被路由到该队列

1. **多条件筛选消息**：在一个复杂的业务系统中，根据消息的多个元数据（如消息来源、消息版本等）筛选消息到不同队列，如电商系统：根据商品属性筛选订单。  
2. **异构系统集成**：当集成不同技术栈的系统时，可利用消息头部的自定义属性进行消息路由。

#### 队列（Queue）

**基本概念**

队列是消息的暂存区域，在Broker内部扮演着存储消息的角色。生产者将消息发送到交换器（Exchange），交换器依据既定的路由规则把消息转发到对应的队列。消费者则从队列中获取消息并进行处理，遵循先进先出（FIFO）的原则，确保消息按顺序被消费。

**核心特性**

1.  **持久化与非持久化**
    

*   **持久化队列**：通过将队列和消息标记为持久化，即使Broker重启，队列和其中的消息也能得以保留。在创建队列时，将`durable`参数设为`true`即可声明为持久化队列。这种队列适用于对消息可靠性要求极高的场景，如金融交易记录等。
    
*   **非持久化队列**：与之相反，非持久化队列在Broker重启后会被删除，消息也随之丢失。由于无需进行磁盘写入操作，其性能相对较高，适用于对消息丢失不太敏感的场景，如实时统计数据等。
    

3.  **消息传递**
    

*   **推模式（Push Model）**：RabbitMQ 主动将消息推送给消费者。
    
*   **拉模式（Pull Model）**：消费者主动从队列中拉取消息。
    

*   RabbitMQ 支持两种消息传递模式：
    

6.  **独占队列**
    

*   队列可以声明为**独占队列**（Exclusive Queue），仅供一个消费者使用。当消费者断开连接时，队列会被自动删除。
    

8.  **自动删除**
    

*   队列可以设置为**自动删除**（Auto-delete），当最后一个消费者断开连接时，队列会被自动删除。
    

10.  **消息过期（TTL）**
     

*   队列可以设置消息的存活时间（TTL, Time-To-Live），超过 TTL 的消息会被自动丢弃或转移到死信队列。
    

12.  **镜像队列**
     

*   集群中一个队列有多个镜像副本，含主从镜像，消息复制到所有镜像，主镜像故障时从从镜像选新主镜像。
    

14.  **惰性队列**
     

*   消息尽量存磁盘，消费时才加载到内存，减少内存使用。
    

16.  **死信队列**
     

*   消息因被拒、过期、队列满等条件进入，用于集中处理异常消息。
    

18.  **优先级队列**
     

*   队列可以支持**优先级消息**，优先级高的消息会被优先消费。
    

> RabbitMQ本身无重试队列，但可结合死信队列和消息TTL模拟实现，步骤如下：
> 
> 1.  **配置基础组件**：创建业务队列并指定死信交换器（DLX），当消息在业务队列满足特定条件（如被拒、过期）时，会发往DLX。同时创建死信队列绑定到DLX，以及重试队列。
>     
> 2.  **设置消息TTL**：通过设置消息存活时间，使进入死信队列且过期的消息，按DLX路由规则发往重试队列。
>     
> 3.  **消息重试处理**：消费者从重试队列消费消息，若消费失败，消息再次进入死信流程实现多次重试。
>     

**工作模式**

1.  **点对点模式** 在这种模式下，一个队列可以有多个消费者，但每条消息只会被一个消费者处理。多个消费者竞争获取队列中的消息，实现了负载均衡，提高了消息处理的效率。例如，多个工作节点从同一队列中获取任务进行处理，每个任务只会分配给一个节点。
    
2.  **发布 - 订阅模式** 多个消费者可以同时订阅一个队列，队列中的每条消息都会被所有订阅的消费者接收并处理。常用于需要将同一条消息通知给多个接收者的场景，如系统配置更新、实时新闻推送等。
    

**队列限制**

1.  **最大长度限制** 可以为队列**设置最大消息数量**，当队列中的消息达到这个上限时，新的消息将无法入队。这有助于控制队列的资源使用，避免因队列无限增长而导致内存耗尽。
    
2.  **最大消息大小限制** 还能对队列允许的最大消息大小进行设定，超过该大小的消息将被拒绝进入队列。
    

#### 绑定（Binding）

首先我们需要明白**绑定键和路由键的定义**：

*   **绑定键**：定义队列消息订阅规则，**建立队列与交换器关联**，实现消息按需求分发。
    
*   **路由键**：生产者设置，**标识消息特征，辅助交换器将消息准确路由**。
    

二者**关系如下：**

在 RabbitMQ 的 Broker 执行绑定操作时，一般会指定一个绑定键（Binding Key），交换器会依据这个绑定键和消息自带的路由键（Routing Key）来判断消息要被送往哪些队列。可以将绑定视为一个“路由指南”，为消息从交换器到队列的传输指明方向。

**绑定的构成要素**

*   **交换器（Exchange）**：作为消息的接收端，负责接收生产者发送的消息，并根据绑定规则将消息路由出去，包括四种类型的交换器。
    
*   **队列（Queue）**：是消息的最终目的地，用于存储从交换器路由过来的消息，等待消费者进行处理。
    
*   **绑定键（Binding Key）**：是绑定操作中的一个重要参数，不同类型的交换器根据绑定键和路由键的匹配情况来决定消息的路由，比如直连交换器采用精确匹配的方式，只有当消息的路由键和绑定键完全一致时，消息才会被路由到对应的队列。。
    

### RabbitMQ的虚拟主机（Virtual Host，简称 vhost）

在 RabbitMQ 中，**虚拟主机（Virtual Host，简称 vhost）** 是一个**逻辑上的消息隔离单元**，用于**将 RabbitMQ 的资源（如交换机、队列、绑定等）进行分组和隔离**，可以理解为一个`NameSpace`。**每个 vhost 相当于一个独立的小型 RabbitMQ 服务器**，拥有自己的权限、配置和资源。

#### 1\. 虚拟主机的定义

*   **虚拟主机** 是 RabbitMQ 中的一种逻辑分区机制，用于将交换机、队列、绑定等资源进行隔离。
    
*   每个 vhost 可以看作一个独立的环境，类似于文件系统中的目录结构。
    
*   默认情况下，RabbitMQ 有一个名为 `/` 的默认虚拟主机。
    

#### 2\. 虚拟主机的作用

**资源隔离**

*   不同 vhost 中的资源（交换机、队列、绑定等）是完全隔离的。
    
*   例如，vhost1 中的队列 `my_queue` 和 vhost2 中的队列 `my_queue` 是两个完全独立的队列。
    

**权限控制**

*   RabbitMQ 可以为每个 vhost 设置独立的用户权限。
    
*   用户只能访问其拥有权限的 vhost，无法访问其他 vhost 的资源。
    

**多租户支持**

*   通过 vhost，可以在同一个 RabbitMQ 实例中为多个租户提供服务，每个租户使用独立的 vhost，确保数据和安全性的隔离。
    

#### 3\. 虚拟主机的使用场景

**多租户环境**

*   在 SaaS 平台中，每个租户可以使用独立的 vhost，确保数据和安全性的隔离。
    

**环境隔离**

*   在开发、测试和生产环境中使用不同的 vhost，避免资源冲突。
    

**权限管理**

*   通过 vhost 和用户权限的结合，实现细粒度的访问控制。
    

#### 4\. 虚拟主机与 Broker 的关系

*   **Broker** 是 RabbitMQ 的服务实例，负责管理所有的 vhost。
    
*   每个 **vhost** 是 Broker 中的一个逻辑分区，拥有独立的资源和权限。
    
*   生产者和消费者在连接 RabbitMQ 时，需要指定目标 vhost。
    

### RabbitMQ 的五种模式

#### 1\. 简单模式（Simple）

**模式描述**

此模式里**仅有一个生产者、一个队列和一个消费者**。生产者直接把消息发送到指定队列，消费者从该队列接收消息，消息在两者间直线传递，没有复杂的路由或分发机制。

**应用场景**

*   **简单任务处理**：在一些小型系统里，当有简单的顺序任务需要执行时，可使用该模式。比如一个小型网站的邮件发送功能，生产者负责接收用户的邮件发送请求并将其封装成消息放入队列，消费者从队列取出消息并执行邮件发送操作。
    
*   **单节点数据处理**：在单机系统中，若有数据需要进行处理，生产者可以把待处理的数据作为消息发送到队列，消费者进行数据处理工作，像对一些简单的文本数据进行格式转换。
    

#### 2\. 工作队列模式（Work Queues）

**模式描述**

存在一个生产者、一个队列和**多个消费者**。多个消费者会竞争从队列中获取消息，**每个消息只会被一个消费者处理**。这种模式可以有效利用多个消费者的资源，实现任务的负载均衡，加快任务处理速度。

**应用场景**

*   **批量任务处理**：当有大量相似任务需要处理时，例如图像处理中的图片缩放任务。生产者将大量的图片缩放任务放入队列，多个消费者同时从队列获取任务并进行处理，从而提高整体处理效率。
    
*   **后台任务分发**：在 Web 应用中，一些耗时的后台任务（如文件上传后的处理、数据备份等）可以通过工作队列模式分发给多个工作进程处理，避免阻塞主线程，提升系统的响应速度。
    

#### 3\. 发布/订阅模式（Publish/Subscribe）

**模式描述**

包含一个生产者、**一个交换机（Exchange）、多个队列和多个消费者**。生产者将消息发送到交换机，交换机把**消息广播到绑定的所有队列**，每个绑定到该交换机的队列都会接收到消息，进而每个队列对应的消费者都能处理该消息。

**应用场景**

*   **系统日志广播**：在一个大型分布式系统中，各个组件可能都需要记录日志。生产者将日志消息发送到交换机，不同的队列可以根据需求订阅这些日志，如监控系统订阅错误日志进行实时监控，审计系统订阅所有日志进行审计分析。
    
*   **实时新闻推送**：新闻发布系统作为生产者，将新闻消息发送到交换机，不同的客户端（如手机端、网页端等）对应的消费者通过各自的队列订阅新闻，实现实时新闻的推送。
    

#### 4\. 路由模式（Routing）

**模式描述**

有一个生产者、**一个交换机（直连交换机，Direct Exchange）**、多个队列和多个消费者。生产者将消息发送到直连交换机，并指定一个路由键（routing key）。交换机根据路由键将消息路由到与之绑定且绑定键（binding key）匹配的队列，**只有绑定键与路由键匹配的队列才能接收到消息**。

**应用场景**

*   **错误日志分类处理**：在一个复杂的应用系统中，不同级别的错误需要不同的处理方式。生产者将错误日志消息发送到直连交换机，并根据错误级别设置路由键（如“error.critical”、“error.warning”）。不同的队列根据自身关注的错误级别设置绑定键进行绑定，对应的消费者就可以对不同级别的错误进行分类处理。
    
*   **业务数据分流**：在电商系统中，订单数据可以根据不同的业务需求进行分流处理。生产者将订单消息发送到直连交换机，不同的队列可以根据订单类型（如“new\_order”、“cancel\_order”）设置绑定键进行绑定，对应的消费者对不同类型的订单进行相应处理。
    

#### 5\. 主题模式（Topics）

**模式描述** 包含一个生产者、**一个交换机（主题交换机，Topic Exchange）**、多个队列和多个消费者。生产者将消息发送到主题交换机，并指定一个路由键。路由键可以使用通配符（`*` 匹配一个单词，`#` 匹配零个或多个单词）。队列通过绑定键绑定到主题交换机，绑定键也可以使用通配符。**交换机根据路由键和绑定键的匹配规则将消息路由到相应的队列**。

**应用场景**

*   **物联网设备数据处理**：在物联网系统中，有大量不同类型的设备产生各种数据。生产者将设备数据消息发送到主题交换机，路由键可以设置为设备类型和数据类型（如“sensor.temperature”、“actuator.status”）。不同的队列可以根据需要使用通配符设置绑定键（如“sensor.#” 可以接收所有传感器相关的数据），对应的消费者对不同类型的设备数据进行处理。
    
*   **内容分类订阅**：在一个内容管理系统中，有多种类型的文章（如科技、体育、娱乐等）。生产者将文章消息发送到主题交换机，路由键设置为文章的分类。不同的用户可以通过设置不同的绑定键（如“tech.\*”、“sports.#”）来订阅感兴趣的文章，实现个性化的内容订阅服务。
    

二、工作原理类
-------

### RabbitMQ 常见的路由策略

在RabbitMQ中，消息路由是通过Exchange（交换器）和Binding（绑定）来实现的，具体过程如下：

*   **消息路由实现原理**
    

*   **生产者发送消息到Exchange**：生产者将消息发送到指定的Exchange，消息包含了路由键（routing key）等信息。Exchange不存储消息，只是根据路由规则将消息路由到相应的队列。
    
*   **Exchange根据规则路由到Queue**：Exchange根据自身的类型和绑定关系，以及消息的路由键等信息，决定将消息路由到哪些队列。如果匹配到了相应的队列，就将消息发送到这些队列中等待消费者消费。
    

*   **常见的路由策略**
    

*   **Direct（直连）路由策略**；
    
*   **Topic（主题）路由策略**；
    
*   **Fanout（扇出）路由策略**；
    
*   **Headers路由策略**。
    

### RabbitMQ 的流控机制（Flow Control）

#### 流控机制概述

RabbitMQ 的流控机制是**保障系统稳定运行**、**高效处理消息**的重要手段，**相当于降级**。当系统资源（如内存、磁盘）**面临压力**时，该机制会**对消息的流入和处理进行调控**，防止系统因过载而崩溃或出现性能问题。

#### 触发流控的因素

**内存方面**

*   **内存使用阈值**：RabbitMQ 可通过 `vm_memory_high_watermark` 参数设定内存使用的阈值，**默认值是节点总内存的 40%**。当节点的内存使用量达到或超过此阈值，就会触发内存流控。
    
*   **消息堆积**：若生产者发送消息的速度远超消费者处理消息的速度，大量消息会在内存中堆积，致使内存占用快速上升，进而触发流控。
    

**磁盘方面**

*   **磁盘空间阈值**：借助 `disk_free_limit` 参数能配置磁盘空间的阈值。当**磁盘可用空间降至该阈值以下**，磁盘流控就会启动。
    
*   **持久化消息写入**：对于持久化消息，RabbitMQ 会将其写入磁盘。若**大量持久化消息同时写入**，磁盘 I/O 压力增大，也可能触发磁盘流控。
    

#### 流控机制的具体表现

**信道流控（Channel Flow）**

*   当触发内存流控时，RabbitMQ 会向生产者发送 `channel flow` 帧。生产者接收到此帧后，当前信道的消息发送会被暂停。只有当 RabbitMQ 的内存使用量下降到安全范围，且向生产者发送 `channel flow active` 帧后，生产者才能继续通过该信道发送消息。
    

**连接阻塞（Connection Blocked）**

*   在更为严重的内存压力情况下，RabbitMQ 会发送 `connection blocked` 帧，此时整个连接上的消息发送都会被暂停。生产者需要等待 RabbitMQ 发送 `connection unblocked` 帧，才能恢复连接并继续发送消息。
    

**磁盘流控影响**

*   一旦触发磁盘流控，RabbitMQ 会暂停接收新的消息，无论是持久化消息还是非持久化消息。生产者会收到相应的反馈，提示无法继续发送消息，直至磁盘空间使用情况改善。
    

#### 流控机制的意义

**保障系统稳定性**

*   防止因内存耗尽导致的系统崩溃。在高并发场景下，若无流控机制，大量消息涌入会使内存占用急剧增加，最终可能导致系统无法正常运行。流控能及时限制消息流入，维持系统的稳定。
    
*   避免磁盘空间不足引发的数据丢失或写入错误。当磁盘空间紧张时，暂停消息接收可防止新消息无法写入磁盘，保护数据的完整性。
    

**提高资源利用率**

*   通过合理调控消息的流入速度，使系统资源（如内存、CPU、磁盘 I/O 等）得到更均衡的使用。避免某些资源因过度使用而成为系统瓶颈，提高整体的资源利用效率。
    

**保证消息处理质量**

*   流控机制有助于维持消息处理的及时性和准确性。当系统资源充足时，消息能快速被处理；而在资源紧张时，限制消息流入可避免消息积压，减少消息处理的延迟，保证消息处理的质量。
    

### 死信队列

在 RabbitMQ 里，死信队列（Dead - Letter Queue，DLQ）关联着**死信交换器**（Dead - Letter Exchange，DLX）。当**消息满足特定条件变成死信**（无法被正常消费的消息）后，会被**重新路由到与之绑定的死信队列**。这一机制**可将异常消息集中管理，便于后续排查与处理**。

#### 消息成为死信的原因

*   **消息被拒绝**：消费者收到消息后，因格式错误、业务逻辑异常等原因，调用 `basic.reject` 或 `basic.nack` 方法拒绝消息，且设置 `requeue` 为 `false` 时，消息成为死信。例如，在处理订单消息时，若消息中的商品 ID 格式有误，消费者可拒绝该消息。
    
*   **消息过期**：创建队列或发送消息时可设置生存时间（TTL）。若消息在队列中停留时间超 TTL，就会变为死信。比如设置订单消息的 TTL 为 1 小时，若 1 小时内未被消费，消息将成为死信。
    
*   **队列达到最大长度**：为避免队列无限增长，可设置最大长度。当队列满时，新入队的消息会成为死信。
    

#### 使用场景

*   **消息重试**：消息消费失败进入死信队列后，经过处理（如等待一段时间、修改参数）重新发回业务队列重试，可避免立即重试可能导致的持续失败。
    
*   **异常监控分析**：集中收集异常消息，方便开发和运维人员监控系统，分析失败原因，如频繁出现某种类型的消息成为死信，可针对性排查问题。
    
*   **业务补偿**：对于重要业务消息消费失败，放入死信队列后，通过人工或自动化脚本进行业务补偿，保证业务数据一致性，如支付消息消费失败，后续可进行退款或重新发起支付操作。
    

#### 优缺点

**优点：**

*   **增强系统稳定性**：集中处理异常消息，避免其干扰正常业务流程，保证系统稳定运行。
    
*   **问题排查便利**：死信队列集中存储异常消息，便于快速定位和分析问题根源。
    
*   **业务可追溯性**：记录异常消息，为业务审计和数据统计提供依据。
    

**缺点：**

*   **增加系统复杂度**：配置和管理死信队列增加了系统的复杂性，需要额外的资源和精力。
    
*   **潜在数据积压**：若死信处理不及时，可能导致死信队列数据积压，影响系统性能。
    

### 延迟队列

#### 定义

延迟队列是一种特殊的队列，它允许**消息在指定的时间之后才被消费**。生产者将消息发送到延迟队列时，可以设置一个延迟时间，在这个时间到达之前，消息不会被投递到消费者端。

#### 底层实现

*   **TTL（Time-To-Live）和死信交换机（Dead Letter Exchange）**：这是 RabbitMQ 实现延迟队列最常用的方法。
    

*   TTL：可以为队列或消息设置生存时间。当消息在队列中存活的时间超过 TTL 时，该**消息将成为死信**。
    
*   死信交换机：当消息成为死信后，会被发送到预先配置好的死信交换机，然后**由死信交换机将消息路由到指定的队列**，**消费者从这个队列中消费消息**。通过这种方式，可以实现消息的延迟处理。
    

*   **插件实现**：RabbitMQ 也可以通过安装插件（如 `rabbitmq_delayed_message_exchange`）来实现延迟队列。该插件提供了一个专门的交换机类型，允许生产者直接指定消息的延迟时间，交换机在延迟时间到达后将消息路由到对应的队列。
    

#### 用途

*   **订单超时处理**：在电商系统中，用户下单后如果在一定时间内未支付，订单将自动取消。可以将订单信息发送到延迟队列，设置延迟时间为订单的支付超时时间，当延迟时间到达后，消费消息并检查订单的支付状态，如果未支付则取消订单。
    
*   **缓存刷新**：对于一些需要定期刷新的缓存数据，可以将刷新任务的消息发送到延迟队列，设置合适的延迟时间，在延迟时间到达后执行缓存刷新操作。
    

### 重试队列

#### 定义

重试队列是一种特殊的队列，用于处理消息处理失败的情况。当消费者处理消息失败时，消息不会被立即丢弃，而是被重新发送到重试队列中，经过一定次数的重试后，如果仍然处理失败，消息可能会被发送到死信队列。

#### 底层实现

通常结合死信队列（Dead Letter Queue，DLQ）来实现。当消息处理失败时，消费者可以通过设置消息的 `requeue` 属性为 `false`，将消息发送到死信交换机（Dead Letter Exchange，DLX），然后由死信交换机将消息路由到重试队列。可以通过设置消息的 `x-death` 头信息来记录重试次数，当重试次数达到上限时，将消息发送到死信队列。

#### 用途

*   **提高消息处理的可靠性**：通过重试机制，减少因临时故障（如网络抖动、数据库短暂不可用等）导致的消息处理失败，提高系统的整体可靠性。
    
*   **避免消息丢失**：在消息处理失败时，不会立即丢弃消息，而是进行重试，确保消息不会丢失。
    

### 优先级队列

#### 定义

RabbitMQ的优先级队列是一种特殊类型的消息队列，它允许**为队列中的消息设置优先级**。具有**较高优先级的消息会在具有较低优先级的消息之前被处理和消费**。通过这种方式，可以确保重要的消息能够得到优先处理，从而满足特定的业务需求。

#### 底层实现

*   **数据结构**：RabbitMQ 底层使用类似二叉堆（通常是最大堆）的数据结构来管理消息的优先级。最大堆是一种完全二叉树，每个节点的值都大于或等于其子节点的值。在这个结构中，根节点始终是优先级最高的元素。这样可以快速地找到优先级最高的消息，时间复杂度为。
    

*   **消息入队**：当生产者发送带有优先级的消息到队列时，消息会被插入到堆的合适位置。插入操作首先将消息添加到堆的末尾，然后通过“上浮”操作调整堆的结构，以确保堆的性质不变。这个过程会不断比较新插入的节点与其父节点的优先级，如果新节点的优先级更高，则交换它们的位置，直到满足堆的性质。
    
*   **消息出队**：当消费者从队列中获取消息时，会取出堆的根节点，因为根节点是优先级最高的元素。取出根节点后，将堆的最后一个节点移动到根节点的位置，然后通过“下沉”操作调整堆的结构，以保证堆的性质仍然成立。
    

*   **存储机制**：消息及其优先级信息会被存储在队列的内部数据结构中。当消息入队时，会根据其优先级插入到合适的位置，以维护堆的性质。当消息出队时，会从堆顶取出优先级最高的消息。
    
*   **排序与调度**：基于优先级的排序是在消息入队和出队操作时进行的。入队时，新消息会与已有的消息进行比较，并根据优先级插入到正确的位置。出队时，总是选择优先级最高的消息出队。RabbitMQ的调度器会根据消息的优先级来决定下一个要处理的消息，确保高优先级消息先被处理。
    

#### 用途

*   **任务调度**：在任务处理系统中，不同的任务可能具有不同的紧急程度。可以**将高优先级任务放入优先级队列，确保它们能优先被执行**，比如重要的订单处理任务、紧急的系统监控任务等。
    
*   **消息处理**：在消息驱动的架构中，一些消息可能需要尽快被处理，例如实时的金融交易消息、重要的通知消息等。通过优先级队列，可以保证这些**重要消息能够优先被消费和处理**，避免因大量低优先级消息堆积而导致延迟。
    
*   **流量控制**：在网络通信或数据处理中，当面临大量请求或数据流量时，可以**根据业务需求为不同类型的请求或数据设置优先级**。**高优先级的流量可以优先通过，而低优先级的流量可能会被暂时延迟或排队**，从而实现流量的合理控制和管理。
    

### 镜像队列（Mirrored Queue）

**定义**： 镜像队列是 RabbitMQ 提供的一种高可用性机制，通过**在多个节点上复制队列数据**，确保即使某个节点故障，队列数据仍然可用。

**节点间如何同步数据**：

*   **主从复制**：**镜像队列有一个主节点（master）和多个从节点（slave）**。所有写操作（如消息发布）首先在主节点上执行，然后同步到从节点。
    
*   **同步机制**：RabbitMQ 使用内部协议确保主节点和从节点之间的数据一致性。当主节点故障时，其中一个从节点会被提升为新的主节点。
    

#### 镜像队列集群模式和普通集群模式区别

*   **普通集群模式**：
    

*   **数据分布**：队列数据（消息内容、消息元数据、队列状态信息等）只存在于创建队列的节点上，其他节点只存储元数据（如队列、交换器、绑定关系等信息）。
    
*   **高可用性**：如果某个节点故障，该节点上的队列数据将不可用。
    

*   **镜像队列集群模式**：
    

*   **数据复制**：队列数据在多个节点上复制，确保高可用性。
    
*   **高可用性**：即使某个节点故障，队列数据仍然可以从其他节点访问。
    

#### 镜像队列和 Quorum Queue 的区别

**Quorum Queue**：

*   **定义**：Quorum Queue 是 RabbitMQ 3.8.0 引入的一种**新型队列**，基于 Raft 协议实现，旨在**提供更高的数据一致性和可用性**。
    
*   **数据同步**：使用 Raft 协议确保数据在多个节点间一致。所有写操作需要大多数节点确认后才认为成功。
    
*   **高可用性**：通过 Raft 协议**自动处理节点故障和主节点选举**，确保数据一致性和可用性。
    

**区别**：

*   **一致性模型**：
    

*   **镜像队列**：最终一致性。主节点和从节点之间**可能存在短暂的延迟**。
    
*   **Quorum Queue**：**强一致性**。所有写操作需要大多数节点确认，确保数据一致性。
    

*   **故障处理**：
    

*   **镜像队列**：依赖 RabbitMQ 的内部机制处理主节点故障和从节点提升。
    
*   **Quorum Queue**：使用 Raft 协议**自动处理节点故障和主节点选举**，更加可靠和自动化。
    

*   **性能**：
    

*   **镜像队列**：在高负载情况下，同步延迟可能影响性能。
    
*   **Quorum Queue**：由于强一致性要求，写操作延迟可能较高，但**数据一致性更强**。
    

*   **适用场景**：
    

*   **镜像队列**：适用于需要高可用性但对一致性要求不非常严格的场景。
    
*   **Quorum Queue**：适用于需要强一致性和高可用性的场景，如金融交易等。
    

**总结：**

*   **镜像队列**：通过主从复制实现高可用性，适合需要高可用性但对**一致性要求不非常严格**的场景。
    
*   **Quorum Queue**：基于 Raft 协议实现**强一致性和高可用性**，适合需要强一致性和高可用性的场景。
    

### RabbitMQ消费位点（Offset）实现——消息确认机制

参考下一节：TODO

### 幂等性

**幂等性方法的定义**

*   **无副作用**：尽量减少副作用，比如写数据库时应该先做唯一性检查。
    
*   **原子性操作**：确保增加消息ID和处理消息的操作是原子的，以避免并发问题。
    

#### 使用唯一的消息标识

最主要的方法就是**使用唯一的消息标识**（例如消息ID或业务唯一标识）来防止消息重复处理。具体做法如下：

*   给每条消息分配一个唯一的Message ID。
    
*   在每条消息处理之前，检查Message ID是否已经被处理过。
    

*   如果没有被处理过，就处理这条消息，并记录这个ID。
    
*   如果已经被处理过，就跳过这条消息，以防止重复处理。
    

可以使用数据库、缓存（如 Redis）等存储已处理消息的 ID。

#### RabbitMQ的事务消息实现——AMQP 事务和Confirm 模式

RabbitMQ 没有像 RocketMQ 那样专门设计的、完整意义上的事务消息机制，但它提供了两种和事务相关的方式来保证消息的可靠性和一致性：

*   **AMQP事务机制**：通过在信道（Channel）上开启事务，使用`txSelect`、`txCommit`和`txRollback`方法来控制消息的提交和回滚。
    
*   **Confirm模式**：生产者将信道设置为Confirm模式，当消息成功到达RabbitMQ服务器时，服务器会发送一个确认消息给生产者。
    

**两种机制的比较**

*   **AMQP事务机制**：简单直接，能保证消息的原子性，但性能较低，因为每次发送消息都需要与RabbitMQ服务器进行多次交互。
    
*   **Confirm模式**：性能较高，生产者可以异步接收确认消息，适合高并发场景。但实现相对复杂，需要处理确认消息的回调。
    

  

  

  

热门合集回顾

欢迎订阅我们的Cookbook知识合集，目前《**MySQL数据库**》、《Redis**数据库**》和 《**Go语言**》已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkQl7ZWgibZwFCfq5LKkol8ld1XOU3jIiccf0u9aMI2xMLMTA1opQZgGxLDicbVZbtfsbDxEGcDN5npQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3863027493087100937&scene=173&sessionid=1740445291&enterid=1740445292&from_msgid=2247484754&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmvxMJCanZ3UVdPgkEn67x2bHib5IibxYuiaylKicCUqaicIgibvsrZzYyM4zfALY1DNDfx4wrHIEoGk6wA/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3872358459978956805&scene=173&sessionid=1740535581&enterid=1740535582&from_msgid=2247484881&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkwZaozibeePjvAFiaLhkXNPzRNcZGQAaoKeE0t2ay78nG7GTYOzYicdNwaTqrqbtVE87thE9z1armew/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3874583087514271749&scene=173&subscene=&sessionid=svr_f2d6b3390fc&enterid=1740710012&from_msgid=2247485127&from_itemidx=1&count=3&nolastread=1#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmJrNdnZf2icvLsDk3V223j9QCt0dY3FX1XEEdtZVyVq1hyBREAXF5XhOeXS1BbxV0yAVCfPKiaMYwA/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3878204015292858377&scene=126#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapmJrNdnZf2icvLsDk3V223j9aVriboJlWGW8o32nBlHPRnLtf58ZoYRXD05G5I4TiclRrJLnxyJE9g0A/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3877512012947144711&scene=126#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZcjzIdDwqQNYnFw7cqW9ef5aMiav3BJgGG4uOCV08r0HGho8ib9TjiaiaibQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/s?__biz=MzA4Mzc2ODc2Ng==&mid=2247485348&idx=1&sn=6f7de0df609ad0691e1ce455496d54da&scene=21#wechat_redirect)

  

[![图片](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkjvr7FyaOic0Ap4cQN6pmlZ0qadWkMmy4ZfZDkQF1TtVmLqnaJ261iblulm1urVt4qGFC8HQ9USxLQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzA4Mzc2ODc2Ng==&action=getalbum&album_id=3972105647054798849&subscene=0&scenenote=https%3A%2F%2Fmp.weixin.qq.com%2Fs%3F__biz%3DMzA4Mzc2ODc2Ng%3D%3D%26mid%3D2247485421%26idx%3D1%26sn%3D267c15faff0411888333239cd291bdf7%26chksm%3D9ee0f862243f8e9eedbacfc5eb579c2a6e395ba5d12718333edfcd6d715274662f43964a2511%26scene%3D0%26xtrack%3D1%26key%3Ddaf9bdc5abc4e8d031669e4b31ad03bd0a7f85f6d20be04bf15348ab596d84fbdbb706c98a946ad38ff311172496c5ae0d0531a127036b1a8f512e4810b3098bc64e63dda6dd815bc64b90ee3a0833576126ce9daed7338358e30de14e7969144807abc03f0e99d6ee0954e2c3ad502bab1c97d39fcdbd1ad1df7980f44bd44c%26ascene%3D15%26uin%3DMTI3Nzg3ODg3MQ%253D%253D%26devicetype%3DiMac%2BMac14%252C9%2BOSX%2BOSX%2B13.2.1%2Bbuild\(22D68\)%26version%3D13080215%26nettype%3DWIFI%26lang%3Dzh_CN%26session_us%3Dgh_c0ff303a35ed%26countrycode%3DBS%26fontScale%3D100%26exportkey%3Dn_ChQIAhIQt1dM2ihFkEuCCMQ%252FjktHxhKQAgIE97dBBAEAAAAAAHIWMWwxOt8AAAAOpnltbLcz9gKNyK89dVj0dRkMjH9qU6WPPx%252Bb4DJK5it%252FUJHUyCfrLVw%252Bns6nxwkXSMrAK%252FhSRI5sePAkn%252FGPf%252Bf9KQvdqCH3tdI2jEGojvCG9M02%252Bk2XkA8DQAYI%252B2aXTBegDXEU1SBJSZohAQ4JZUjGhV3bv2harb09%252BUc4RRvgmX4agT7VU76p2UExOgzE2ffbxrnZX9wzzypczcgt48sGlXt83jwbP8SXkR3nGzU3rZwDIVxmYs1M9FUD7Un8Ivb898JEEuxvqClmwGpjLFjmy4s3Dt22wVY8r2MTDXCiWwc80oOmQuSsABMIAEN%252BXVu8UiC6XW6s%26acctmode%3D0%26pass_ticket%3DSMWcH0UcP3qj3%252BPtVz3tmk4JrwibxgZW6QJtllCatjtgDzt2erRTWK1vVRlY1Q2F%26wx_header%3D0%26fasttmpl_type%3D0%26fasttmpl_fullversion%3D7724756-zh_CN-zip%26fasttmpl_flag%3D1&nolastread=1#wechat_redirect)

  

交流群

![图片](https://mmbiz.qpic.cn/mmbiz_jpg/BcFGiaibWRapkZYkwiaybMhyuZbHgSdicFbPtYDA4E6ngJlK6kc2HLicgstCpJuLa1sMm2Gpkib1pZdsSDyUicBLvWFoQ/640?wx_fmt=other&from=appmsg&watermark=1&wxfrom=5&wx_lazy=1&tp=wxpic)

  

  

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言