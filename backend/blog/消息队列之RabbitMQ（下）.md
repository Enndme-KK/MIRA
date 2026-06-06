     消息队列之RabbitMQ（下） \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

消息队列之RabbitMQ（下）
================

原创 李歘歘 编程Cookbook 2025-06-05 10:41

> 原文地址: [https://mp.weixin.qq.com/s/xFy0u6pz04Q2N49tmupgvg](https://mp.weixin.qq.com/s/xFy0u6pz04Q2N49tmupgvg)

> 大家好，这里是编程Cookbook。之前系统的介绍了消息队列（MQ）的基本内容，本文将系统性地介绍 其具体实现——RabbitMQ 的消息处理和各种配置内容。

![](https://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapkks19eJiacibPicPyIQoRsG7xx6PRsCyibdeDXgvDVf0E3VOqbHDTQtFrgLAUicU1IiaXydIKicC8JibZZJg/640?wx_fmt=png&from=appmsg)

* * *

**目录**   

*   三、消息处理类
    

*   消息确认机制
    
*   RabbitMQ 解决消息重复问题
    
*   RabbitMQ 解决消息丢失问题
    
*   RabbitMQ 确保消息有序
    
*   RabbitMQ 批量消息的实现
    
*   RabbitMQ 的消费模式
    
*   推模式
    
*   拉模式
    
*   RabbitMQ的消息堆积
    
*   处理未被消费者确认的消息
    
*   RabbitMQ 中的 prefetch 参数
    

*   四、配置管理类
    

*   RabbitMQ 的日志存储结构
    
*   RabbitMQ 的消息重试机制
    
*   RabbitMQ中的延迟消息
    
*   RabbitMQ中的持久化
    
*   RabbitMQ必要参数
    
*   RabbitMQ中消息高可用的实现
    
*   RabbitMQ集群模式
    

  

* * *

三、消息处理类
-------

### 消息确认机制

#### 原理

在 RabbitMQ 中，并没有像 Kafka 和 RocketMQ 那样显式的消费位点（Offset）概念。Kafka 和 RocketMQ 的 Offset 用于记录消费者消费到的位置，以便在消费者重启或故障恢复时能够从正确的位置继续消费。而 RabbitMQ 主要通过**消息确认机制**来管理消息的消费进度。

RabbitMQ的消息确认机制主要分为生产者消息确认机制和消费者消息确认机制，它们对于保证消息的可靠传输和处理起着关键作用。下面分别对这两种确认机制进行详细介绍：

#### 生产者消息确认机制

生产者消息确认机制用于确保消息成功发送到RabbitMQ服务器，主要有两种模式：

##### 1\. 事务模式（AMQP 事务）

*   **原理**：基于AMQP协议的事务机制，通过`txSelect`、`txCommit`和`txRollback`三个方法来控制事务。`txSelect`将当前信道设置为事务模式，开启一个事务；`txCommit`提交事务，将在事务期间发送的所有消息真正投递到队列中；`txRollback`回滚事务，撤销在事务期间发送的所有消息。
    
*   **缺点**：会严重影响性能，因为每次事务操作都需要与RabbitMQ服务器进行多次交互，大大降低消息的发送速率。
    

##### 2\. Confirm 模式

*   **原理**：生产者将信道设置为Confirm模式，当消息被发送到RabbitMQ服务器后，服务器会返回一个确认消息给生产者。生产者可以根据这个确认消息来判断消息是否成功发送，如果消息没有成功发送，生产者可以进行重试等操作。Confirm模式有三种实现方式：
    

*   **普通Confirm模式**：每发送一条消息后，调用`waitForConfirms()`方法等待服务器确认，这是同步等待，只有收到确认后才能继续发送下一条消息。
    
*   **批量Confirm模式**：先发送一批消息，然后调用`waitForConfirms()`方法等待服务器对这一批消息的确认。
    
*   **异步Confirm模式**：通过添加`ConfirmCallback`回调函数，当服务器确认消息时会触发回调，不需要生产者同步等待。
    

*   **优点**：性能优于事务模式，尤其是异步Confirm模式，能显著提高消息发送效率。
    

#### 消费者消息确认机制

消费者消息确认机制用于确保消息被消费者正确处理，主要有两种模式：

##### 1\. 自动确认（Auto - Acknowledge）

*   **原理**：当消费者接收到消息后，RabbitMQ会立即认为该消息已经被成功消费，并将其从队列中删除。这种方式简单，但不可靠，因为如果消费者在处理消息时发生故障，消息将丢失。
    

##### 2\. 手动确认（Manual Acknowledge）

*   **原理**：消费者接收到消息后，需要显式地向RabbitMQ发送确认消息，RabbitMQ才会将该消息从队列中删除。如果消费者在处理消息时发生故障，没有发送确认消息，RabbitMQ会将该消息重新分发给其他消费者。手动确认有两种方式：
    

*   **`basicAck`**：用于确认消息已经被成功处理。
    
*   **`basicNack`**：用于拒绝消息，可以选择是否将消息重新放回队列。
    

通过合理使用生产者和消费者的消息确认机制，可以有效保证RabbitMQ中消息的可靠传输和处理。

### RabbitMQ 解决消息重复问题

RabbitMQ可以通过以下几种方式来保证消息不被重复消费：

#### 1\. 消息的幂等性

确保消息处理方法是幂等的，也就是说，处理相同的消息多次不会导致不同的结果。例如，在数据库操作中，如果是插入操作，可先检查数据是否已存在，存在则不进行插入；如果是更新操作，多次执行相同的更新操作不会改变最终结果。

#### 2\. 消息确认机制

消费者在处理完消息后，显式地向RabbitMQ发送一个确认（ack）。如果RabbitMQ没有收到这个确认，它会认为消息没有被处理，会重新投递该消息给其他消费者。

#### 3\. 消息持久化与日志记录

将已处理的消息记录在数据库或者Redis中。在处理新消息时，先检查该消息是否已经被处理过，避免重复处理。这种方式需要考虑存储的性能和可靠性。

#### 4\. 使用唯一消息ID

每个消息带上唯一的ID，当处理消息时，首先检查这个ID是否已经处理过，如果是则跳过处理。例如，可以使用UUID（通用唯一识别码）来作为消息ID，在消费者端维护一个已处理消息ID的集合或数据库表，处理消息前先查询判断。

#### 5\. 分布式锁

在处理消息时，使用分布式锁机制。例如，通过Redis的分布式锁来确保同一时刻只有一个消费者在处理特定消息。当消费者获取到消息后，尝试获取对应消息ID的分布式锁，若获取成功则处理消息，处理完成后释放锁；若获取失败，则说明有其他消费者正在处理该消息，此时可以等待一段时间后重新尝试获取锁或直接跳过该消息（取决于业务场景）。

通过以上方法，可以在RabbitMQ系统中有效地避免消息被重复消费，保证系统的可靠性和数据一致性。

* * *

### RabbitMQ 解决消息丢失问题

RabbitMQ解决消息丢失问题可以从生产者、Broker（消息中间件）和消费者这三个方面入手：

#### 生产者端保障机制

1.**消息与队列持久化**

*   **原理**：
    

*   **队列持久化**：在创建队列时，**将队列属性设置为持久化**（durable = true），这样即使RabbitMQ服务器重启，队列本身不会丢失。
    
*   **消息持久化**：在发布消息时，**将消息的delivery\_mode设置为2（持久化消息）**，这能确保消息内容在服务器重启等情况下也不会丢失。
    

2.**发布确认（Publisher Confirms）**

*   **原理**：
    

*   生产者开启发布确认模式后，发送消息会等待RabbitMQ服务器的确认响应，只有收到确认才表示消息已成功存储在服务器中。
    

#### Broker端保障机制

1.**消息与队列持久化**

*   同生产者端的消息持久化操作，确保队列和消息在磁盘上有持久存储，防止因服务器故障等导致数据丢失。
    

2.**镜像队列（Mirror Queues）**

*   **原理**：
    

*   RabbitMQ支持镜像队列，通过在多个节点上复制队列内容，当一个节点出现故障时，其他节点可以继续提供服务，保证消息不会丢失。
    

*   **配置示例（以集群配置为例）**：
    

*   在RabbitMQ集群配置文件中，可以设置镜像队列策略：
    
        rabbitmqctl set_policy ha - all "^" '{"ha - mode":"all"}'
    
    此设置会使所有队列在集群中的所有节点上都有镜像。
    

#### 消费者端保障机制

1.**消费者确认（Consumer Acknowledgements）**

*   **原理**：
    

*   消费者在处理完消息后，向RabbitMQ（Broker端）发送确认（ack）消息。RabbitMQ收到确认后，才会将消息从队列中删除。如果消费者没有发送确认（例如因崩溃等原因），RabbitMQ会将消息重新分发给其他消费者或在消费者重新连接后再次发送。
    

* * *

通过以上在生产者、Broker和消费者三端的保障机制，可以有效解决RabbitMQ中的消息丢失问题。

### RabbitMQ 确保消息有序

RabbitMQ 本身是一个分布式消息队列系统，默认情况下消息的处理是并发且无序的。要保证消息有序，核心思路是让消息按照发送的顺序依次被接收和处理，这就需要在生产者、队列和消费者三个层面进行控制。实现方法如下：

#### 单生产者单队列单消费者（全局有序）

最简单的确保消息有序的方式是使用单个生产者、单个队列和单个消费者。因为单线程处理不会出现并发问题，消息会按照发送的顺序依次被处理。

#### 分区有序

当需要处理大量消息时，单消费者可能会成为性能瓶颈，这时候就需要多消费者。此时可以采用分区有序的方式，将消息按照一定的规则（如业务 ID）进行分区，每个分区使用单消费者处理。

> 有一个生产者向一个队列发送消息，但有多个消费者来处理队列中的消息。

#### 避免消息重入和重试无序

在消费者处理消息时，要确保消息处理的原子性，避免因重试或异常导致消息处理顺序混乱。可以使用幂等性设计，即无论消息被处理多少次，最终结果都是一致的。

#### 注意事项

*   **性能问题**：单生产者单队列单消费者模式虽然能保证消息有序，但会严重限制系统的吞吐量。分区有序可以在一定程度上缓解这个问题。
    
*   **异常处理**：在消费者处理消息时，要确保异常处理的正确性，避免因异常导致消息处理中断或重复处理。
    
*   **消息持久化**：为了防止消息丢失，建议开启消息持久化功能，确保在 RabbitMQ 服务器重启后消息不会丢失。
    

### RabbitMQ 批量消息的实现

**定义**： 批量消息处理是指将多条消息作为一个批次进行处理，以提高吞吐量和减少网络开销。

**实现方式**： 

1.**批量发布**：

*   **客户端库支持**：一些 RabbitMQ 客户端库（如 Java 的 `RabbitTemplate`）支持批量发布消息。可以一次性发送多条消息到队列。
    
*   **手动批量处理**：在客户端手动收集多条消息，然后一次性发送。
    

> 手动批量处理需要开启事务（channel.tx\_select()），在事务内依次发布多条消息，最后提交事务（channel.tx\_commit()）。如果事务提交过程中出现问题，事务回滚（channel.tx\_rollback()），保证消息要么全部成功发送，要么都不发送。

2.**批量消费**：

*   **QoS（Quality of Service）**：通过设置 `basic.qos` 参数，控制消费者一次从队列中获取的消息数量。例如，设置 `prefetchCount` 为 10，表示消费者一次最多获取 10 条消息。
    
*   **批量确认**：消费者可以批量确认消息的处理结果，减少网络开销。例如，使用 `basic.ack` 的 `multiple` 参数，确认多条消息。
    

3.**插件支持**：

*   **插件**：RabbitMQ 提供了一些插件（如 `rabbitmq_message_timestamp`）来支持批量消息处理。这些插件可以帮助更好地管理和处理批量消息。
    

### RabbitMQ 的消费模式

RabbitMQ有两种主要的消费模式：推模式（Push Model）和拉模式（Pull Model），RabbitMQ 默认使用的消费模式是推模式。详细介绍如下：

### 推模式

*   **原理**：在推模式下，RabbitMQ服务器会主动将消息推送给消费者。当有消息到达与消费者绑定的队列时，RabbitMQ会根据消费者的订阅关系，将消息发送给对应的消费者。
    
*   **特点**
    

*   **实时性高**：消息一旦到达队列，能迅速被推送给消费者，消费者可以及时处理消息，适用于对消息处理实时性要求较高的场景。
    
*   **自动负载均衡**：RabbitMQ可以自动将消息均匀地推送给多个消费者，实现负载均衡，提高消息处理的效率。
    
*   **消费者无控制权**：消费者被动接收消息，无法自主控制获取消息的时机和频率，可能会导致消费者在某些情况下处理不过来，造成消息堆积或系统压力过大。
    

*   **使用场景**：常用于实时性要求高、消息处理能力能够与消息产生速度相匹配的场景，如实时数据处理、实时监控系统等。
    

### 拉模式

*   **原理**：拉模式下，消费者主动从RabbitMQ服务器获取消息。消费者通过向服务器发送请求，按照一定的频率去队列中拉取消息进行处理。
    
*   **特点**
    

*   **消费者自主控制**：消费者可以根据自身的处理能力和业务逻辑，灵活控制拉取消息的时机和数量，避免因消息处理不及时而导致的问题。
    
*   **适用于不同处理速度**：对于处理速度不稳定或处理能力有限的消费者，拉模式可以让其根据自身情况合理安排消息处理，不会因为大量消息的突然到来而崩溃。
    
*   **实时性相对较低**：由于消费者需要主动去拉取消息，存在一定的时间间隔，如果拉取频率不高，可能会导致消息处理延迟，实时性不如推模式。
    

*   **使用场景**：适用于消费者处理能力有限或处理速度不稳定，需要自主控制消息获取节奏的场景，如批量数据处理、资源受限的设备或系统等。
    

### RabbitMQ的消息堆积

在 RocketMQ 中，**消息堆积** 是指消息的**生产速度远大于消费速度**，导致消息在 Broker 中积压的现象。消息堆积可能会**导致系统性能下降、存储压力增加，甚至影响业务的正常运行**。以下是关于消息堆积的详细说明及其处理方法：

#### 1\. 消息堆积概念

*   **定义**：消息堆积是指消息的**生产速度远大于消费速度**，导致消息在 Broker 的队列中积压。
    
*   **原因**：
    

*   消费者处理能力不足（如消费逻辑复杂、消费者数量不足）。
    
*   生产者发送消息的速度过快。
    
*   网络或系统故障导致消费者无法正常消费消息。
    

*   **影响**：
    

*   存储压力增加：大量消息积压会占用大量磁盘空间。
    
*   消费延迟：消费者需要处理更多的消息，导致消费延迟增加。
    
*   系统性能下降：Broker 需要处理更多的消息存储和索引构建，可能导致性能下降。
    

#### 2\. 防止消息堆积的方法

1.  **增加消费者数量**
    

*   原理：通过增加处理消息的消费者数量，可以提升整体的消息处理能力。例如，在分布式系统中，当消息量增大时，增加更多的消费者实例来分担消息处理任务。
    
*   注意事项：增加消费者数量虽然能提高处理能力，但也要考虑消费者本身带来的资源消耗，如CPU、内存等。
    

3.  **优化处理逻辑**
    

*   原理：确保消费者的处理逻辑高效，避免阻塞操作。例如，优化数据库查询操作，减少不必要的复杂计算，提高处理消息的速度。
    
*   应用场景：在数据处理业务中，避免在消费者处理消息时进行耗时的同步操作，如长时间的网络等待或文件读取。
    

5.  **消息预取设置（Prefetch Count）**
    

*   原理：调整消费者的消息预取数量，控制每次在消费时能处理的消息数。通过限制预取数量，可以防止一次性分配过多消息导致消费者处理不过来。例如，设置合理的预取数量，如10，可以保证消费者充分处理消息但又不至于因消息过多而阻塞。
    
*   作用：合理的预取设置可以平衡消费者的负载，避免某个消费者因预取过多消息而导致处理缓慢。
    

7.  **消息过期时间（TTL）和死信队列**
    

*   原理：为队列中的消息设置过期时间，当消息在规定时间内未被消费，会自动过期。过期的消息可以被转移到死信队列进行后续处理。例如，在一些有时效性要求的消息场景中，设置消息的TTL，确保过期未处理的消息不会一直堆积在原队列中。
    
*   应用场景：在电商订单处理中，对于一定时间内未处理的订单取消消息，可以设置TTL和死信队列，以便后续对这些过期消息进行分析或重新处理。
    

9.  **监控和报警**
    

*   原理：使用RabbitMQ的监控功能或第三方工具，监控队列长度、消费者处理速度等指标。当消息堆积达到一定阈值时，及时发出报警通知运维人员。例如，通过Prometheus和Grafana监控RabbitMQ的消息队列情况，当队列长度超过设定值时触发报警。
    
*   作用：及时发现消息堆积问题，以便运维人员采取措施解决，防止问题进一步恶化。
    

11.  **使用集群与负载均衡**
     

*   原理：在大规模系统中，构建RabbitMQ集群，并通过负载均衡器将消息均匀分配到各个节点和消费者。例如，使用HAProxy或Kubernetes ingress控制器进行负载均衡，分散生产者和消费者的压力。
    
*   优势：提高系统的整体处理能力和容错能力，确保在高负载情况下系统的稳定运行。
    

### 处理未被消费者确认的消息

在RabbitMQ中，对于未被消费者确认的消息，主要有以下处理方式：

1.  **消息确认机制**：RabbitMQ支持消费者通过手动确认（ack）的方式告知RabbitMQ已成功处理消息。若消费者未确认消息，RabbitMQ会认为该消息尚未被成功处理。
    
2.  **消息重新入队**：当消费者在处理消息过程中发生异常、连接中断或未显式确认消息时，RabbitMQ可将该消息重新放回队列，以便重新投递。默认情况下，RabbitMQ会等待一段时间（取决于具体配置），若消息仍未被确认，就会重新将其放入队列头部，供其他消费者或原消费者再次获取处理。
    
3.  **设置死信队列（Dead - Letter Queue，DLQ）**：可以配置队列，将未被确认且达到一定条件（如消息过期、队列长度限制等）的消息发送到死信队列。这些消息进入死信队列后，可被专门的消费者处理，用于分析问题或进行特殊处理。例如，若消息多次未被成功确认，可进入死信队列，运维人员或开发人员可通过处理死信队列中的消息来定位问题。
    

### RabbitMQ 中的 prefetch 参数

#### 作用

在RabbitMQ中，prefetch参数主要用于**限制消息消费者（即消费者端）可以同时接收并未确认消息的数量**。简单来说，prefetch参数**帮助控制消息处理的流量**，使得消费者不会被淹没在大量并发的消息处理任务中。

例如，若将prefetch参数设置为1，那么消费者在未确认当前消息之前，只会接收一个消息。这有助于确保每个消息被处理成功后，才接收下一个消息，避免消息积压和资源耗尽。

#### 应用场景

1.  **负载均衡**
    

*   在负载均衡的情况下，消费者可以根据其处理能力进行动态调整。例如，某些消费者可能希望一次处理更多消息，而其他消费者则希望一次处理更少。
    

3.  **避免内存溢出**
    

*   大量未处理消息堆积在内存中可能导致内存溢出。通过设置较小的`prefetch`值可以防止这种情况，保证系统的稳定性。
    

5.  **优先级处理**
    

*   更高优先级的消息可以被及时处理，因为低优先级的消费者不会一次性占用太多的消息处理资源。
    

四、配置管理类
-------

### RabbitMQ 的日志存储结构

**定义**： RabbitMQ 使用日志文件来存储消息和元数据，确保消息的持久化和高可用性。

**存储结构**：

1.  **消息存储**：
    

*   **消息文件**：消息内容存储在 `.rdq` 文件中。每个消息文件包含多条消息，文件大小达到一定阈值后会创建新的文件。
    
*   **索引文件**：消息的索引信息存储在 `.idx` 文件中，用于快速查找消息。
    

3.  **队列存储**：
    

*   **队列元数据**：队列的元数据（如队列名称、绑定关系等）存储在 `rabbit@hostname.queues`文件中。
    
*   **消息索引**：队列中的消息索引存储在 `rabbit@hostname.msg_store_persistent` 和 `rabbit@hostname.msg_store_transient` 文件中。
    

5.  **日志文件**：
    

*   **事务日志**：事务日志（如 `rabbit@hostname.log`）记录所有的事务操作，确保数据的一致性和持久化。
    

### RabbitMQ 的消息重试机制

**定义**： 消息重试机制用于处理消息消费失败后的重试操作，确保消息最终被成功处理。

**实现方式**：

1.  **死信队列（DLX）**：
    

*   **死信交换器**：当消息被拒绝或超时时，会被路由到死信交换器（Dead Letter Exchange, DLX），进而进入死信队列。
    
*   **重试队列**：可以配置一个重试队列，将死信队列中的消息重新投递到原始队列，实现重试。
    

3.  **TTL（Time-To-Live）**：
    

*   **消息 TTL**：为消息设置 TTL，控制消息在队列中的存活时间。超时后，消息会被路由到 DLX。
    
*   **队列 TTL**：为队列设置 TTL，控制队列的存活时间。超时后，队列中的消息会被路由到 DLX。
    

5.  **手动重试**：
    

*   **手动确认**：消费者可以手动确认消息的处理结果，如果处理失败，可以选择重新入队或记录日志。
    

### RabbitMQ中的延迟消息

**定义**： 延迟消息是指消息在发送到队列后，不会立即被消费，而是等待指定的延迟时间后再被投递给消费者。

**实现方式**：

1.  **插件**：
    

*   **rabbitmq-delayed-message-exchange**：RabbitMQ 提供 `rabbitmq-delayed-message-exchange` 插件，允许在消息头中设置 `x-delay` 参数，指定延迟时间。
    

3.  **TTL + DLX**：
    

*   **TTL**：为消息设置 TTL，控制消息在队列中的存活时间。
    
*   **DLX**：当消息超时后，会被路由到 DLX，进而进入目标队列，实现延迟投递。
    

### RabbitMQ中的持久化

**定义**： 持久化是指将消息和队列的元数据存储在磁盘上，确保在 RabbitMQ 重启后数据不丢失。

**实现方式**：

1.  **消息持久化**：
    

*   **持久化标志**：在发布消息时，设置 `deliveryMode` 为 2，表示消息是持久化的。
    
*   **持久化存储**：持久化消息会被存储在磁盘上的 `.rdq` 文件中。
    

3.  **队列持久化**：
    

*   **持久化标志**：在声明队列时，设置 `durable` 为 `true`，表示队列是持久化的。
    
*   **持久化存储**：持久化队列的元数据会被存储在磁盘上的 `rabbit@hostname.queues` 文件中。
    

5.  **交换器持久化**：
    

*   **持久化标志**：在声明交换器时，设置 `durable` 为 `true`，表示交换器是持久化的。
    
*   **持久化存储**：持久化交换器的元数据会被存储在磁盘上的 `rabbit@hostname.exchanges` 文件中。
    

### RabbitMQ必要参数

1.  **队列名称（queue）**
    

*   这是最基本的参数，用于唯一标识一个队列。在RabbitMQ中，所有对队列的操作（如发布消息、消费消息等）都需要通过队列名称来指定队列。
    
*   例如：`channel.queueDeclare("my_queue",...);`中的`"my_queue"`就是队列名称。
    

3.  **持久化（durable）**
    

*   布尔值参数。
    
*   当设置为`true`时，表示队列是持久化的。持久化队列会在RabbitMQ服务器重启后依然存在。如果设置为`false`，则队列是非持久化的，服务器重启后队列将消失。
    
*   例如：`channel.queueDeclare("my_queue", true,...);`
    

5.  **排他性（exclusive）**
    

*   布尔值参数。
    
*   如果设置为`true`，该队列就是排他队列。排他队列只能被当前声明它的连接使用，并且当连接关闭时，队列会被自动删除。
    
*   例如：`channel.queueDeclare("my_queue", false, true,...);`
    

7.  **自动删除（auto - delete）**
    

*   布尔值参数。
    
*   当设置为`true`时，表示当最后一个消费者取消对该队列的订阅时，队列会被自动删除。
    
*   例如：`channel.queueDeclare("my_queue", false, false, true,...);`
    

9.  **其他参数（arguments）**
    

*   这是一个`Map`类型的参数，用于设置一些高级特性。
    
*   例如，可以通过这个参数设置消息过期时间（TTL）、队列最大长度等。
    

### RabbitMQ中消息高可用的实现

**定义**： 高可用性是指通过冗余和故障转移机制，确保系统在部分节点故障时仍然能够正常运行。

**实现方式**：

1.  **镜像队列**：
    

*   **主从复制**：镜像队列有一个主节点（master）和多个从节点（slave）。所有写操作首先在主节点上执行，然后同步到从节点。
    
*   **故障转移**：当主节点故障时，其中一个从节点会被提升为新的主节点。
    

3.  **集群模式**：
    

*   **普通集群**：队列数据只存在于创建队列的节点上，其他节点只存储元数据。
    
*   **镜像集群**：队列数据在多个节点上复制，确保高可用性。
    

5.  **Quorum Queue**：
    

*   **Raft 协议**：Quorum Queue 基于 Raft 协议实现，确保数据在多个节点间一致。
    
*   **自动故障处理**：使用 Raft 协议自动处理节点故障和主节点选举，确保数据一致性和可用性。
    

7.  **持久化**：
    

*   **消息持久化**：确保消息在磁盘上持久化，防止数据丢失。
    
*   **队列和交换器持久化**：确保队列和交换器的元数据在磁盘上持久化，防止元数据丢失。
    

### RabbitMQ集群模式

RabbitMQ的高可用集群模式主要有普通集群模式和镜像集群模式，以下是它们的介绍及实现方式：

#### 普通集群模式

*   **原理**：在普通集群模式下，RabbitMQ集群中的节点会共享队列的元数据，如队列名称、属性等，但**消息实体只会存储在其中一个节点上**。当消费者从没有存储消息的节点获取消息时，该节点会从存储了消息的节点拉取消息。
    
*   **实现方式**
    

*   **节点配置**：在各个节点的配置文件中，指定集群中其他节点的主机名或IP地址，以及用于集群通信的端口等信息。例如，在`rabbitmq.config`文件中，可以通过`cluster_nodes`参数来配置集群节点列表。
    
*   **启动集群**：按照配置依次启动各个节点，节点启动后会自动尝试与其他节点建立连接，形成集群。
    

#### 镜像集群模式

*   **原理**：镜像集群模式会将**队列的消息和元数据在多个节点上进行完整复制**，每个镜像队列包含一个主节点和多个从节点。消息会被同时发送到主节点和所有从节点，当主节点出现故障时，会从从节点中选举出新的主节点，保证队列的可用性和数据的完整性。
    
*   **实现方式**
    

*   **配置镜像策略**：可以通过RabbitMQ管理界面、命令行工具或API来配置镜像队列策略。例如，使用`rabbitmqctl`命令设置镜像策略，指定要镜像的队列模式和目标节点。以下命令将匹配所有队列的镜像策略应用到集群中的所有节点：`rabbitmqctl set_policy ha-all "^" '{"ha-mode":"all"}'`。
    
*   **监控与管理**：配置完成后，需要对集群进行监控，确保镜像队列在各个节点上正常运行和数据同步。可以通过管理界面查看队列的镜像状态、节点健康状况等信息。
    

#### 普通集群模式 VS 镜像集群模式

RabbitMQ的镜像队列集群模式和普通集群模式主要有以下区别：

*   **数据存储**：镜像队列集群模式中消息和元数据在多个节点完整复制；普通集群模式仅元数据共享，消息只存于一个节点。
    
*   **高可用性**：镜像队列集群模式主节点故障可自动选举新主节点，不影响消息访问；普通集群模式存储消息的节点故障可能导致消息无法消费。
    
*   **性能特点**：镜像队列集群模式读操作可并行，但同步数据有性能开销；普通集群模式写性能相对略高，读操作可能有延迟。
    
*   **资源占用**：镜像队列集群模式对节点存储和网络带宽要求高；普通集群模式相对较低。
    
*   **数据一致性**：镜像队列集群模式能保证强一致性；普通集群模式可能出现数据暂时不一致。
    

  

  

  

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