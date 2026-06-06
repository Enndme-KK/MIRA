     大模型Agent知识笔记 \* { margin: 0; padding: 0; outline: 0; } body { font-family: "PingFang SC", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; line-height: 1.6; } .\_\_page\_content\_\_ { max-width: 667px; margin: 0 auto; padding: 20px; text-size-adjust: 100%; color: rgba(0, 0, 0, 0.9); padding-bottom: 64px; } .title { user-select: text; font-size: 22px; line-height: 1.4; margin-bottom: 14px; font-weight: 500; } .\_\_meta\_\_ { color: rgba(0, 0, 0, 0.3); font-size: 15px; line-height: 20px; hyphens: auto; word-break: break-word; margin-bottom: 50px; } .\_\_meta\_\_ .nick\_name { color: #576B95; } .\_\_meta\_\_ .copyright { color: rgba(0, 0, 0, 0.3); background-color: rgba(0, 0, 0, 0.05); padding: 0 4px; margin: 0 10px 10px 0; } blockquote.source { padding: 10px; margin: 30px 0; border-left: 5px solid #ccc; color: #333; font-style: italic; word-wrap: break-word; } blockquote.source a { cursor: pointer; text-decoration: underline; } .item\_show\_type\_0 > section { margin-top: 0; margin-bottom: 24px; } a { color: #576B95; text-decoration: none; cursor: default; } .text\_content { margin-bottom: 50px; user-select: text; font-size: 17px; white-space: pre-wrap; word-wrap: break-word; line-height: 28px; hyphens: auto; } .picture\_content .picture\_item { margin-bottom: 30px; } .picture\_content .picture\_item .picture\_item\_label { text-align: center; } img { max-width: 100%; } .pay\_subscribe\_notice { margin: 30px 0; padding: 20px; background: #fffbe6; border: 1px solid #ffe58f; border-radius: 8px; } .pay\_subscribe\_badge { display: inline-block; padding: 4px 12px; background: #faad14; color: #fff; border-radius: 4px; font-size: 14px; font-weight: 500; margin-bottom: 12px; } .pay\_subscribe\_desc { font-size: 15px; line-height: 1.8; color: rgba(0, 0, 0, 0.7); margin-bottom: 12px; } .pay\_subscribe\_hint { font-size: 13px; color: rgba(0, 0, 0, 0.4); } .\_\_bottom-bar\_\_ { display: flex; justify-content: space-between; align-items: center; position: fixed; bottom: 0; left: 0; right: 0; height: 64px; padding: 8px 20px; background: white; box-sizing: border-box; border-top: 1px solid rgba(0, 0, 0, 0.2); } .\_\_bottom-bar\_\_ .left { display: flex; align-items: center; font-size: 15px; white-space: nowrap; } .\_\_bottom-bar\_\_ .right { display: flex; } .\_\_bottom-bar\_\_ .sns\_opr\_btn { display: flex; align-items: center; user-select: none; background: transparent; border: 0; color: rgba(0, 0, 0, 0.9); font-size: 14px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn:not(:last-child) { margin-right: 16px; } .\_\_bottom-bar\_\_ .sns\_opr\_btn > img { margin-right: 4px; }

大模型Agent知识笔记
============

原创 编程Cookbook 2025-03-20 09:53 山西

> 原文地址: [https://mp.weixin.qq.com/s/GQt-GVesM9rguMCnMwh4XA](https://mp.weixin.qq.com/s/GQt-GVesM9rguMCnMwh4XA)

> “
> 
> 大家好，这里是好评笔记（公众号「Goodnote」）。本文详细介绍大模型（LLMs）Agent 学习/面试过程中可能遇到的知识点。字数1w+，建议收藏起来慢慢看。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2zEkWCXNjqWnRZYqicQFvwQWnvTFKdonSBibHdQaGfTGXJ4MOOAyZvcZOKbff7tthMSwasTrVjj33vw/640?wx_fmt=png&from=appmsg)

  

* * *

> “
> 
> 欢迎关注我们的**公众号：Goodnote**。更多好评笔记，等待您的阅读。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2y4DI2vTVLbxibZePbBLQWBQmicWl4p25fep4psd98y1PQJkBrSnP9GQ1CqN9FTHmSnhv15IEmicqBlQ/640?wx_fmt=png&from=appmsg)

> “
> 
> **热门笔记合集：《机器学习笔记》和《深度学习笔记》现已发布，欢迎大家**扫码上面的二维码进入公众号订阅。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2y4DI2vTVLbxibZePbBLQWBQuDFRVrBTyLSHx8xdNSibKBTntIqcxc0FkWeaVd3P4CqKQR4CaWO1vjg/640?wx_fmt=png&from=appmsg)![](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2y4DI2vTVLbxibZePbBLQWBQ3ZNnl5ytbTZqSwnTAQtrfxIqkIxQ7AiaQe1Lk8AZdCYnywVQYL316cw/640?wx_fmt=png&from=appmsg)

* * *

目录

*   什么是大模型 Agent ？
    
*   Agent 的思维模式
    

*   拆解子目标和任务分解方法
    
*   反思和完善
    

*   大模型Agent 有哪些部分组成?
    

*   规划（Planning）
    
*   记忆（Memory）
    
*   工具（Tools）
    
*   行动（Action）
    

*   Agent的挑战
    
*   参考
    

什么是大模型 Agent ？
--------------

大模型 Agent，作为一种**人工智能体**，是具备环境感知能力、自主理解、决策制定及执行行动能力的智能实体。智能体是一种通用问题解决器，从软件工程的角度看来，智能体是一种**基于大语言模型的，具备规划思考能力、记忆能力、自主调用函数的能力，能自主完成给定任务的计算机程序**。

Agent 的思维模式
-----------

我们希望**智能体也拥有类似人类规划能力的思维模式**，因此可以通过 LLM 提示工程，为智能体赋予这样的思维模式。在智能体中，最重要的是让 LLM 具备着以下两个能力：

1.  拆解子目标和任务分解方法
    
2.  反思和完善。
    

### 拆解子目标和任务分解方法

通过大模型提示工程，比如：ReAct、CoT 推理模式，可赋予智能体类似思维模式，精准拆解复杂任务，分步解决。

#### COT

**原论文**：https://arxiv.org/pdf/2201.11903.pdf\[1\]![](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2zEkWCXNjqWnRZYqicQFvwQWAtAbdZkDy3LKb6KssyMNxvO21EuUpRB8KjB1oU8KqJmIZmvz5IeUBg/640?wx_fmt=png&from=appmsg)

**关于使用COT**：现在应该是大模型本身就应该具备的能力，只需要在Prompt 中添加了一句**“Let's Step by Step”**，将艰难的任务分解成更小，更简单的步骤。CoT将大型任务转化为多个可管理的任务，并对模型的思维过程进行了阐释。

##### Self-consistency with CoT（CoT的自我一致性）

**原论文**：https://arxiv.org/pdf/2203.11171.pdf\[2\]![](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2zEkWCXNjqWnRZYqicQFvwQWdG0vNAvZ958VZsofxQ3ACeA4JRiaS4FMgHiaq5WEmvN9lQpDqoyVekGQ/640?wx_fmt=png&from=appmsg)

**Self-consistency with CoT（CoT的自我一致性）**：一种CoT在实际应用中的方案。简单地要求模型对同一提示进行多次回答，并将多数结果作为最终答案。 它是CoT（Chain of Thought）的后续方法。

#### TOT

**原论文**：https://arxiv.org/pdf/2305.10601.pdf\[3\]

具体结构图如下：虚线左边为基本Prompt、CoT以及CoT Self Consisitency，虚线右边为ToT。![](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2zEkWCXNjqWnRZYqicQFvwQWqdCYicL36AtPeJbarbm6wniavK3mHTnnnAU3wodIaBxdRUFgNoiaRiaAyg/640?wx_fmt=png&from=appmsg)

  
**ToT思维树的基本过程**：从原始输入开始，在思维链的每一步，采样多个分支。逐渐形成树状结构，对每一个分支进行评估，然后在合适的分支上进行搜索，探索多种推理的可能性。

它首先将问题分解为多个思考步骤，并在每个步骤中生成多个思考，从而创造一个树形结构。搜索过程可以是BFS(广度优先搜索)或DFS(深度优先搜索)，每个状态由分类器(通过一个prompt)或少数服从多数的投票原则来决定。

**任务分解可通过以下几种方式实现**：

1.  给LLM一个简单的提示词“Steps for XYZ.”，“What are the subgoals for achieving XYZ?”;
    
2.  使用针对具体任务的指令，例如对一个写小说的任务先给出“Write a story outline.”指令;
    
3.  使用者直接输入;
    

#### GOT

**原论文**：https://arxiv.org/pdf/2308.09687\[4\]

  
![](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2zEkWCXNjqWnRZYqicQFvwQWavLc7XyofOolPwq4fgDuGbQIz2dpiaSBGILltfeL3yCJIiaSyRu0ibNvQ/640?wx_fmt=png&from=appmsg)

**Graph of Thoughts**：同时支持多链、树形以及任意图形结构的Prompt方案，支持各种基于图形 的思考转换，如聚合、回溯、循环等，这在CoT和ToT中是不可表达的。将复杂问题建模为操作图 (Graph of Operations，GoO)，以LLM作为引擎自动执行，从而提供解决复杂问题的能力。某种程度上，GoT囊括了单线条的CoT和多分枝的ToT。

无论是CoT还是ToT，本质上是通过Prompt的精心设计，激发出模型原有的Metacognition，只是如何通过某条神经元的线索能更加精准的调动出大脑中最擅长Planning的部分

#### LLM+P

**原论文**：https://arxiv.org/pdf/2304.11477\[5\]

  
![](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2zEkWCXNjqWnRZYqicQFvwQW3rt0IfKOGx8PtLegg0Qb6icnccJriamuJK74LPJROhjK0ibag5zEHrYLg/640?wx_fmt=png&from=appmsg)

**LLM+P**：通过借助一个外部的**经典Planner**来进行一个**更加长序列的整体规划**。

这种方法利用规划域定义语言(Planning Domain Definition Language, PDDL)作为中间接口来描述规划问题。这是第一个将经典规划器的优点纳入 LLM 的框架。 LLM+P 接收一个规划问题的自然语言描述，然后用自然语言返回一个解决该问题的正确（或最优）计划。**过程如下**：

1.  首先将语言描述转换为用规划域定义语言（Planning Domain Definition Language）编写的文件
    
2.  然后利用经典规划器快速找到一个解决方案，再将找到的解决方案翻译成自然语言。
    

根本上讲， Planning Step是外包给外部工具的，当然也有一个前提：需要有特定领域的PDDL和合适的 Planner。

作者还定义了一组不同的基准问题，这些问题取自常见的规划场景。通过对这些基准问题的全面实验，作者发现LLM+P能够为大多数问题提供最优的解决方案，而 LLM 甚至不能为大多数问题提供可行的计划。

详细介绍如下：

> “
> 
> **1. LLM的强项**： 大语言模型（如GPT、BERT等）在处理自然语言理解、生成以及处理非结构化问题上表现突出。它们可以推理、生成文本，并根据已有的上下文生成合理的方案，特别适合处理灵活且复杂的任务。
> 
> 但是，LLM在面对长序列规划问题时（需要多步骤的复杂推理和任务执行）存在一定的局限性。由于LLM是概率模型，随着推理步骤的增加，预测错误的累积会导致模型在长序列任务中的性能下降。

> “
> 
> **2. Planner的强项**： 经典规划器（如A\*算法、基于图的规划器等）在处理结构化问题和长序列任务上具有优势。它们可以精确地规划和推理，确保在给定条件下找到最优的执行步骤，但它们往往需要明确的规则和约束来进行规划，对非结构化问题的处理能力较弱。

> “
> 
> **3. LLM+P 的协作**：
> 
> *   **LLM作为任务的高层次决策器**，用于理解自然语言描述的复杂任务，识别任务的核心要素，并生成一个初步的任务框架或序列。这一过程涉及到从任务描述中推断出目标、子目标和可能的策略。
>     
> *   **Planner则接管具体的规划细节部分**，借助经典规划算法，完成复杂任务的长序列规划。在这个阶段，Planner会优化由LLM生成的高层次策略，确保每一步的合理性，并对长序列任务进行整体优化。
>     

> “
> 
> **经典的Planner算法**种类繁多，每种算法都有其特定的应用场景和优势：
> 
> 1.  A\*、Dijkstra和Bellman-Ford等算法适用于图搜索和路径规划问题。
>     
> 2.  RRT和PRM在处理复杂、高维空间中的机器人运动规划方面表现出色。
>     
> 3.  HSP、STRIPS、SAT规划器以及PDDL等用于处理更加复杂、基于任务执行的自动规划问题。
>     

### 反思和完善

上述规划模块不涉及任何反馈，这使得实现解决复杂任务的长期规划变得具有挑战性。为了解决这一挑战，可以利用一种机制，**使模型能够根据过去的行动和观察反复思考和细化执行计划**。

其目标是纠正并改进过去的错误，这有助于提高最终结果的质量。同时反思任务是否已经完成，并终止任务。这在复杂的现实世界环境和任务中尤其重要，其中试错是完成任务的关键。这种反思或批评机制的两种流行方法包括**ReAct**和**Reflexion**。

#### ReAct(融合推理与执行的能力)

个人理解一下：CoT、ToT 都是作用在大模型本身的内在推理（Reason）过程上，而 ReAct 则是统筹整个系统，从推理过程，结合外部工具共同实现最终的目标（Reason + Action），通过结合推理（Reasoning）和行动（Acting）来增强推理和决策的效果。

*   **推理（Reasoning）**： LLM 基于「已有的知识」或「行动（Acting）后获取的知识」，推导出结论的过程。
    
*   **行动（Acting）**： LLM 根据实际情况，使用工具获取知识，或完成子任务得到阶段性的信息。
    

**原论文**：https://arxiv.org/pdf/2210.03629\[6\]

以ReAct论文中下面这张图来看，可以更清晰的理解ReAct与CoT、ToT的**区别**：![](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2zEkWCXNjqWnRZYqicQFvwQWWmBeJ4AOibcT1GwuwAtnibPiaKwQBIOwpGmKqWiaib58u3zkOuBOpXqDJEQ/640?wx_fmt=png&from=appmsg)

对于ReAct这个框架可以理解为是一种**结合了推理和行动**的新型人工智能框架，主要用于增强AI系统在复杂环境中的决策能力和执行效率。ReAct框架的核心思想是通过实时检索相关信息和执行基于这些信息的行动，来辅助AI系统进行更准确的推理和决策。

> “
> 
> 为什么结合推理和行动，就会有效增强 LLM 完成任务的能力？

> “
> 
> *   **仅推理（Reasoning Only）**：LLM 仅仅基于已有的知识进行推理，生成答案回答这个问题。很显然，如果 LLM 本身不具备这些知识，可能会出现幻觉，胡乱回答一通。
>     
> *   **仅行动（Acting Only）**： 大模型不加以推理，仅使用工具（比如搜索引擎）搜索这个问题，得出来的将会是海量的资料，不能直接回到这个问题。
>     
> *   **推理+行动（Reasoning and Acting）**： LLM 首先会基于已有的知识，并审视拥有的工具。当发现已有的知识不足以回答这个问题，则会调用工具，比如：搜索工具、生成报告等，然后得到新的信息，基于新的信息重复进行推理和行动，直到完成这个任务。
>     

在ReAct框架中，AI系统不仅依赖于其预训练的知识，还会在遇到新情况时，主动检索外部信息（如数据库、网络资源等），并将这些信息整合到其决策过程中。这一过程可以看作是AI系统在“思考”（Reasoning）和“行动”（Acting）之间的循环，其中：

1.  **思考（Reasoning）**：AI系统基于当前状态和目标，进行推理和规划，确定下一步需要采取的行动或需要检索的信息。
    
2.  **行动（Acting）**：根据推理结果，AI系统执行相应的行动，如检索信息、执行任务等。
    
3.  **反馈**：AI系统根据行动的结果，更新其状态和知识，然后再次进入思考阶段，形成一个闭环。
    

**ReAct框架的优势**：它使AI系统能够适应不断变化的环境，处理之前未见过的情况，而不仅仅是依赖于预训练数据。通过实时检索和整合新信息，AI系统可以做出更准确、更灵活的决策，提高其在复杂任务中的表现。

#### Reflexion(动态记忆和自我反思)

**原论文**：https://arxiv.org/pdf/2303.11366\[7\]![](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2zEkWCXNjqWnRZYqicQFvwQW0qDMiawalD97ibWT8RichAIkveREv7via0iarlmyv4QpZK22NVgSgjDTibTg/640?wx_fmt=png&from=appmsg)

Reflexion是一个框架，旨在**通过赋予智能体动态记忆和自我反思能力来提升其推理技巧**。该方法采用**标准的强化学习（RL）**设置，其中**奖励模型提供简单的二元奖励，行动空间遵循ReAct中的设置，即通过语言增强特定任务的行动空间，以实现复杂的推理步骤**。

每执行一次行动后，智能体会计算一个启发式评估，并根据自我反思的结果，可选择性地重置环境，以开始新的尝试。启发式函数用于确定轨迹何时效率低下或包含幻觉应当停止。效率低下的规划指的是长时间未成功完成的轨迹。幻觉定义为遭遇一系列连续相同的行动，这些行动导致在环境中观察到相同的结果。

大模型Agent 有哪些部分组成?
-----------------

在基于 LLM 的智能体中，**LLM 的充当着智能体的“大脑”的角色，同时还有 4 个关键部分**：如下图所示，Agent 共由4个关键部分组成：

1.  规划（Planning）
    
2.  记忆（Memory）
    
3.  工具（Tools）
    
4.  行动（Action）
    

下面详细剖析： ![](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2zEkWCXNjqWnRZYqicQFvwQWlslgJ0bFWu4icibGmcrcyDbJ19AwrIXFwiaxKOpS4g5sGqsEhjQ9Ctqpg/640?wx_fmt=png&from=appmsg) 

### 规划（Planning）

![](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2zEkWCXNjqWnRZYqicQFvwQWicdIQE9EWF9wxGJouRYG94WY8zzeB9lFb6sRt8q6V0BbEg8fJsoKAJw/640?wx_fmt=png&from=appmsg)智能体会把**大型任务分解为子任务**，并规划执行任务的流程。智能体会对任务执行的过程进行**思考和反思**，决定是继续执行任务，或判断任务完结并终止运行。

大致分为**两种类型**：一种是**不依赖反馈的计划**，另一种则是**基于反馈的计划**。

#### 不依赖反馈的计划

**特点：**

1.  **不参考执行反馈**：在计划制定和执行过程中，不依赖于任务执行后的即时反馈。
    
2.  **预先确定**：计划在执行前就已经完全确定，不随执行过程中的变化而调整。
    

**常用策略：**

1.  **单路径推理：**
    

*   类似于决策树中的单路径探索，每一步都基于当前状态和预定规则或策略选择下一步行动，直到达到目标状态。
    
*   优点：简单直接，计算量相对较小。
    
*   缺点：对不确定性和动态变化的环境适应性差。
    

3.  **多路径推理：**
    

*   生成多个可能的计划路径，并考虑不同路径之间的转换可能性。
    
*   优点：灵活性高，能应对一定的不确定性。
    
*   缺点：计算复杂度高，需要更多的计算资源。
    

5.  **使用外部规划器：**
    

*   利用专门的规划算法（如A\*、Dijkstra算法等）或规划系统（如HTN规划器）来搜索最优或可行的计划。
    
*   优点：能够找到高质量的解决方案，适用于复杂问题。
    
*   缺点：依赖于外部系统和算法的性能，可能需要大量的预处理和计算。
    

#### 基于反馈的计划

**特点：**

1.  动态调整：根据任务执行过程中的实时反馈来动态调整计划。
    
2.  适应性强：能够很好地应对不确定性和动态变化的环境。
    

**反馈来源：**

1.  **任务执行结果的客观反馈**：如传感器数据、任务完成状态等。
    
2.  **人的主观判断**：在人类参与的任务中，根据人类的评价和指示来调整计划。
    
3.  **辅助模型提供的反馈**：通过模拟、预测或分析等手段生成的反馈，用于优化计划。
    

**优势：**

*   提高系统在不确定性和复杂环境中的适应性和鲁棒性。
    
*   能够更好地应对突发情况和意外事件。
    

**挑战：**

*   需要实时处理和分析反馈数据，对系统的实时性要求较高。
    
*   在高度动态和复杂的环境中，反馈可能不完全准确或存在延迟，增加了规划的难度。
    

### 记忆（Memory）

![](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2zEkWCXNjqWnRZYqicQFvwQWibK1sL2IPWhvI1OGibibJrnXicv1C0CnFTgrMHQuJ6Y842STBAZEIiaYHZA/640?wx_fmt=png&from=appmsg)

**Memory**在Agent系统中扮演重要角色，它**存储和组织从环境中获取的信息**，以指导未来行动。

#### 结构划分

结构上，内存模块通常包含短期记忆和长期记忆两个部分。短期记忆暂存最近的感知，长期记忆存储重要信息供随时检索，详细介绍如下：

1.  **短期记忆**：指在执行任务的过程中的上下文，会在子任务的执行过程产生和暂存，在任务完结后被清空；例如，记住一个电话号码直到拨打完毕。
    
2.  **长期记忆**：指长时间保留的信息（为Agent提供保留和召回长期信息的能力），一般是指外部知识库，通常用向量数据库来存储和检索。长期记忆可以进一步分为显性记忆和隐性记忆。
    

*   显性记忆，可以有意识地回忆和表达的信息，显性记忆又可以分为 情景记忆（个人经历的具体事件）和语义记忆（一般知识和概念）。
    
*   隐性记忆，这种记忆通常是无意识的，涉及技能和习惯，如骑自行车或打字。
    

**短期记忆和长期记忆的对比：**

特性

短期记忆

长期记忆

生命周期

对话或任务期间，短期有效

跨对话和任务，长期有效

存储位置

内存、缓存、内存数据库、对话管理器上下文存储

关系型数据库、NoSQL、向量存储、知识图谱、对象存储

访问速度

快速访问（通常在内存中）

稍慢（通常持久化存储在数据库）

数据类型

当前上下文、临时信息

用户偏好、历史记录、关系信息等

典型应用场景

多轮对话中的上下文追踪

跨会话的个性化服务、个性偏好、长期用户信息

示例技术

Redis、内存数据库、对话管理上下文

MySQL、MongoDB、FAISS、Neo4j、ES

#### 格式划分

格式上，内存信息可以用自然语言表达，也可以编码为向量嵌入提高检索效率，还可以利用数据库存储，或组织为结构化列表表示内存语义。

1.  **自然语言**：内存信息有时可以用自然语言表达，这种方式对于人类易于理解和解释，但在机器处理时可能效率较低。
    
2.  **向量嵌入**：为了提高检索效率，内存信息常被编码为向量嵌入（Vector Embeddings）。向量嵌入能够将信息映射到高维空间中的点，通过计算点之间的距离来评估信息的相似度，从而实现高效的检索和匹配。
    
3.  **数据库和结构化列表**：对于需要精确管理和高效查询的信息，可以使用数据库或结构化列表来组织内存。这种方式不仅便于信息的存储和检索，还能够清晰地表达内存信息的语义关系。
    

#### 操作划分

操作上，主要通过记忆读取、写入和反射三种机制与环境交互。读取提取相关信息指导行动，写入存储重要信息，反射总结见解提升抽象水平。

1.  **记忆读取（Read）**：Agent通过读取内存中的信息来提取相关知识，以指导其行动。以确保Agent能够获取到最相关和最有用的信息。
    
2.  **记忆写入（Write）**：当Agent从环境中获取到新信息或学习到新知识时，它需要将这些信息写入到内存中。写入操作可以是对短期记忆的更新，也可以是将重要信息存储到长期记忆中，以便将来使用。
    
3.  **记忆反射（Reflection）**：记忆反射是Agent对内存信息进行总结和抽象的过程。通过反思过去的经验和知识，Agent可以提炼出更高层次的见解和规律，从而提升其决策能力和适应性。这种过程类似于人类的反思和学习过程，是Agent实现智能的关键环节之一。
    

### 工具（Tools）

LLM 是数字世界中的程序，想要与现实世界互动、获取未知的知识，或是计算某个复杂的公式等，都离不开不工具。所以我们需要为智能体配备各种工具以及赋予它使用工具的能力。

为智能体配备工具 API，比如：计算器、搜索工具、日历、数据库查询工具、调用外部API获取额外信息、 也可以是函数（function）、软件开发工具包（sdk）、ChatPDF 解析文档插件、Midjourey 文生图多模态等。有了这些**工具 API**，智能体就**可以是物理世界交互**，解决实际的问题。

在智能体中，**工具就是函数（Function），工具使用就是调用函数（Call Function）**。在 LLM 中实现函数调用，使用到 LLM 的**Function Calling能力**。

#### Tools use

**Function Calling**是一种**实现大型语言模型连接外部工具的机制**。通过 API 调用 LLM 时，调用方可以描述函数，包括函数的功能描述、请求参数说明、响应参数说明，让 LLM 根据用户的输入，合适地选择调用哪个函数，同时理解用户的自然语言，并转换为调用函数的请求参数（通过 JSON 格式返回）。调用方使用 LLM 返回的函数名称和参数，调用函数并得到响应。最后，如果需求，把函数的响应传给 LLM，让 LLM 组织成自然语言回复用户。

function calling 具体工作流程如下图所示：![](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2zEkWCXNjqWnRZYqicQFvwQW23Z4qYJaubD3zXeXmV6C6oP8LJZFdc4ia2hxtwI3LUKibfKCVKqicghCw/640?wx_fmt=png&from=appmsg)不同 LLM 的 API 接口协议会有所不同，【一文带你了解大模型——智能体（Agent）\[8\]】中详细展示了如何以OpenAI 的 API 协议为例，实现 Function Calling。下面简单的概述一下使用Function Calling需要的步骤：

1.  **函数描述【工具声明】**
    
    假设你的函数（可以自行编码实现，也可以通过调用外部 API 实现）已经被实现，我们需要向 LLM 描述这个函数，函数描述的必备要素：
    

*   函数名
    
*   函数的功能描述
    
*   函数的请求参数说明
    
*   函数的响应参数说明（可选）
    

3.  **调用 LLM 获得函数的请求参数【工具（集合）初始化】**
    
    Function Calling 是通过请求 LLM 的 chat API 实现的，在支持 Function Calling 模型的 chat API 参数中，会有一个 functions 参数 (或 tools，不同 LLM 的参数会有所不同) ，通过传入这个参数，大模型则会知道拥有哪些参数可供使用。并且会根据用户的输入，推理出应该调用哪些函数，并将自然语言转成函数的请求参数，返回给请求方。
    
4.  **调用函数【执行工具】**  
    
    调用方获得 LLM 返回的函数调用信息（函数名称和调用参数）后，自行调用函数，并得到函数执行的响应。如果有需要，还可以把函数执行的响应追加到 chat API 的对话中传给 LLM，让 LLM 组织成自然语言回复用户。
    

> “
> 
> 除了使用Function calling，还有MRKL、Toolformer、HuggingGPT等方法。

### 行动（Action）

行动的职责是**依规划与记忆，使用工具执行具体行动**。包括与外部互动或工具调用，实现输入至输出的转化。比如：智能客服回复、查询天气预报、预约会议等。

将抽象的决策转化为具体的行动，它就像是一个桥梁，连接了Agent的内部世界与外部环境。在执行任务时，需要考虑行动的目标、生成方式、应用范围以及可能产生的影响。

理想的行动应当是有目的，例如完成特定任务、与其他代理进行交流或者探索环境。**行动的产生**可以依赖于查询过去的记忆经验，或者遵循预设的计划。而**行动的范围**，不仅可以通过利用如API和知识库等外部工具来扩展，还需要发挥大型语言模型（LLM）的内在能力，例如规划、对话及理解常识等。架构就像PC的硬件，但仅依赖架构设计是不够的，我们还需要赋予Agent完成不同任务的能力，这些被视为“软件”资源。

在https://arxiv.org/pdf/2308.11432\[9\]中提出了几种方法，包括模型微调、提示工程和机械工程。其中提示工程应该是最为常见的一种形式了，我们常听说的提示词工程师就是在这个语境下的角色。

1.  **模型微调**：使用特定任务数据对模型进行微调，提升相关能力。数据可以来自人类注释、LLM生成或实际应用中收集。这可以使Agent行为更符合人类价值观。
    
2.  **提示工程**，通过自然语言描述向LLM灌输所需的能力，然后将描述作为提示指导Agent操作。这可以让Agent快速获得指定的软件能力。
    
3.  **机械工程**，主要涵盖：
    

*   众包法：整合多个Agent的见解，形成更新的集体响应。
    
*   试错法：Agent先执行操作，根据效果调整行动，逐步优化。
    
*   经验积累法：Agent通过不断探索积累经验，逐步提升软件能力。
    
*   自我驱动法：Agent自主设置目标并在环境中不断探索，最终获得软件能力。
    

Agent的挑战
--------

构建基于大型语言模型（LLM）的智能体是一个新兴领域，面临着众多挑战和限制。以下是几个主要的挑战及可能的解决方案：

*   角色适应性问题：智能体需要在特定领域内有效工作，对难以表征或迁移的角色，可以通过针对性地微调LLM来提高性能。这包括代表非常见角色或心理特征的能力提升。
    
*   上下文长度限制：有限的上下文长度限制了LLM的能力，尽管向量存储和检索提供了访问更大知识库的可能性。系统设计需要创新，以在有限的通信带宽内有效运作。
    
*   提示的鲁棒性：智能体的提示设计需要足够鲁棒，以防微小的变化导致可靠性问题。可能的解决方案包括自动优化调整提示或使用LLM自动生成提示。
    
*   知识边界的控制：控制LLM的内部知识，避免引入偏见或使用用户不知道的知识，是一个挑战。这要求智能体在处理信息时更加透明和可控。
    
*   效率和成本问题：LLM处理大量请求时的效率和成本是重要考量因素。优化**推理速度**和**成本效率**是提升多智能体系统性能的关键。
    

总的来说，基于LLM的智能体构建是一个复杂且多面的挑战，需要在多个方面进行创新和优化。持续的研究和技术发展对于克服这些挑战至关重要。

参考
--

https://www.51cto.com/article/766462.html\[10\]

https://zhuanlan.zhihu.com/p/656683532\[11\]

“AI”科普丨一文带你了解基于大模型的Agent\[12\]

https://zhuanlan.zhihu.com/p/697706325\[13\]

一文彻底理解大模型 Agent 智能体原理和案例\_大模型agent-CSDN博客\[14\]

Al Agent：大模型时代重要落地方向 - 大模型知识库|大模型训练|开箱即用的企业大模型应用平台|智能体开发|53AI\[15\]

Agent : 一文读懂LLM Agent架构，详解Profile，Memory，Planning，Action模块作用-CSDN博客\[16\]

“AI”科普丨一文带你了解基于大模型的Agent\[17\]

LLM+P：赋予大语言模型最佳机器人规划能力-CSDN博客\[18\]

Agent : 一文读懂LLM Agent架构，详解Profile，Memory，Planning，Action模块作用-CSDN博客\[19\]

https://zhuanlan.zhihu.com/p/642360366\[20\]

【Reflextion论文总结】-CSDN博客\[21\]

### 参考资料

\[1\]

https://arxiv.org/pdf/2201.11903.pdf:_https://arxiv.org/pdf/2201.11903.pdf_

\[2\]

https://arxiv.org/pdf/2203.11171.pdf:_https://arxiv.org/pdf/2203.11171.pdf_

\[3\]

https://arxiv.org/pdf/2305.10601.pdf:_https://arxiv.org/pdf/2305.10601.pdf_

\[4\]

https://arxiv.org/pdf/2308.09687:_https://arxiv.org/pdf/2308.09687_

\[5\]

https://arxiv.org/pdf/2304.11477:_https://arxiv.org/pdf/2304.11477_

\[6\]

https://arxiv.org/pdf/2210.03629:_https://arxiv.org/pdf/2210.03629_

\[7\]

https://arxiv.org/pdf/2303.11366:_https://arxiv.org/pdf/2303.11366_

\[8\]

一文带你了解大模型——智能体（Agent）:_https://zhuanlan.zhihu.com/p/697706325_

\[9\]

https://arxiv.org/pdf/2308.11432:_https://arxiv.org/pdf/2308.11432_

\[10\]

https://www.51cto.com/article/766462.html:_https://www.51cto.com/article/766462.html_

\[11\]

https://zhuanlan.zhihu.com/p/656683532:_https://zhuanlan.zhihu.com/p/656683532_

\[12\]

“AI”科普丨一文带你了解基于大模型的Agent:_https://mp.weixin.qq.com/s?\_\_biz=MjM5ODIwNjEzNQ==&mid=2649887742&idx=3&sn=1e9294ed9a6188ae0221da548c46a0e2&chksm=bff45f2fb6b94e9e242b254e5ec83f7c52c693c87e706e35b0e2469bb09d5b9f4105a64188f4&scene=27_

\[13\]

https://zhuanlan.zhihu.com/p/697706325:_https://zhuanlan.zhihu.com/p/697706325_

\[14\]

一文彻底理解大模型 Agent 智能体原理和案例\_大模型agent-CSDN博客:_https://blog.csdn.net/xiangxueerfei/article/details/140658207_

\[15\]

Al Agent：大模型时代重要落地方向 - 大模型知识库|大模型训练|开箱即用的企业大模型应用平台|智能体开发|53AI:_https://53ai.com/news/qianyanjishu/1137.html_

\[16\]

Agent : 一文读懂LLM Agent架构，详解Profile，Memory，Planning，Action模块作用-CSDN博客:_https://blog.csdn.net/sinat\_37574187/article/details/134237075_

\[17\]

“AI”科普丨一文带你了解基于大模型的Agent:_https://mp.weixin.qq.com/s?\_\_biz=MjM5ODIwNjEzNQ==&mid=2649887742&idx=3&sn=1e9294ed9a6188ae0221da548c46a0e2&chksm=bff45f2fb6b94e9e242b254e5ec83f7c52c693c87e706e35b0e2469bb09d5b9f4105a64188f4&scene=27_

\[18\]

LLM+P：赋予大语言模型最佳机器人规划能力-CSDN博客:_https://blog.csdn.net/m0\_59235699/article/details/141401191_

\[19\]

Agent : 一文读懂LLM Agent架构，详解Profile，Memory，Planning，Action模块作用-CSDN博客:_https://blog.csdn.net/sinat\_37574187/article/details/134237075_

\[20\]

https://zhuanlan.zhihu.com/p/642360366:_https://zhuanlan.zhihu.com/p/642360366_

\[21\]

【Reflextion论文总结】-CSDN博客:_https://blog.csdn.net/qq\_51478840/article/details/140497573_

热门文章回顾

欢迎订阅我们的人工智能基础知识合集，目前《**机器学习笔记**》和《**深度学习笔记**》合集已基本更新完成，欢迎**点击下方图片进入合集目录**。

[![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2xXAHh0ibu8Qm7GQCc7WyHMNPkQt1AYGMbwUFwW2pjHQd7uVrg9KiaxH8nYoWU6RAst4hx1sUcNtvGw/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=Mzk1NzgzMjY3OQ==&action=getalbum&album_id=3785370097922080771&scene=126#wechat_redirect)
==========================================================================================================================================================================================================================================================================================================================================

[![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2xXAHh0ibu8Qm7GQCc7WyHMNcpUmtsXPLDea24yflSMRSsWptr0zN6R6YichsicqQjZJsnLfDWh6HyjA/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=Mzk1NzgzMjY3OQ==&action=getalbum&album_id=3787967363480551430&scene=126#wechat_redirect)

  

目前《**多模态论文笔记**》合集图像生成相关内容已基本更新完成（后续会更新视频生成相关论文），欢迎**点击下方图片进入合集目录**。

  
[![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/sIdpyuMxu2wj1qlRnWnIrWQrVtB11u6Wqr4jzKc7rEbyq5TllicicII1RaKMwEMQnziauLDZzL8qaAz3oAVI5wHvQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=wxpic)](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=Mzk1NzgzMjY3OQ==&action=getalbum&album_id=3789791049510551554#wechat_redirect)

  

  

![](http://mmbiz.qpic.cn/mmbiz_png/BcFGiaibWRapm61svLJ6RIDcbBQoNHMJkxgtPozaZWjHEoW0K5S8XYCsSWEKOoib80icWAckMCeGDmB3xjibxgkCHbw/0?wx_fmt=png) 编程Cookbook

 ![](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E%3C!-- Icon from Lucide by Lucide Contributors - https://github.com/lucide-icons/lucide/blob/main/LICENSE --%3E%3Cg fill='none' stroke='%23888888' stroke-linecap='round' stroke-linejoin='round' stroke-width='2'%3E%3Cpath d='M2.062 12.348a1 1 0 0 1 0-.696a10.75 10.75 0 0 1 19.876 0a1 1 0 0 1 0 .696a10.75 10.75 0 0 1-19.876 0'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/g%3E%3C/svg%3E) 阅读![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M16.154 6.797l-.177 2.758h4.009c1.346 0 2.359 1.385 2.155 2.763l-.026.148-1.429 6.743c-.212.993-1.02 1.713-1.977 1.783l-.152.006-13.707-.006c-.553 0-1-.448-1-1v-8.58a1 1 0 0 1 1-1h2.44l1.263-.03.417-.018.168-.015.028-.005c1.355-.315 2.39-2.406 2.58-4.276l.01-.16.022-.572.022-.276c.074-.707.3-1.54 1.08-1.883 2.054-.9 3.387 1.835 3.274 3.62zm-2.791-2.52c-.16.07-.282.294-.345.713l-.022.167-.019.224-.023.604-.014.204c-.253 2.486-1.615 4.885-3.502 5.324l-.097.018-.204.023-.181.012-.256.01v8.218l9.813.004.11-.003c.381-.028.72-.304.855-.709l.034-.125 1.422-6.708.02-.11c.099-.668-.354-1.308-.87-1.381l-.098-.007h-5.289l.26-4.033c.09-1.449-.864-2.766-1.594-2.446zM7.5 11.606l-.21.005-2.241-.001v8.181l2.45.001v-8.186z' fill='%23000'/%3E%3C/svg%3E) 赞 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cpath d='M0 0h24v24H0z'/%3E    %3Cpath fill='%23576B95' d='M13.707 3.288l7.171 7.103a1 1 0 0 1 .09 1.32l-.09.1-7.17 7.104a1 1 0 0 1-1.705-.71v-3.283c-2.338.188-5.752 1.57-7.527 5.9-.295.72-1.02.713-1.177-.22-1.246-7.38 2.952-12.387 8.704-13.294v-3.31a1 1 0 0 1 1.704-.71zm-.504 5.046l-1.013.16c-4.825.76-7.976 4.52-7.907 9.759l.007.287c1.594-2.613 4.268-4.45 7.332-4.787l1.581-.132v4.103l6.688-6.623-6.688-6.623v3.856z'/%3E  %3C/g%3E%3C/svg%3E) 分享 ![](data:image/svg+xml;charset=utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='24' height='24' viewBox='0 0 24 24'%3E  %3Cdefs%3E    %3Cpath id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-a' d='M0 0h24v24H0z'/%3E  %3C/defs%3E  %3Cg fill='none' fill-rule='evenodd'%3E    %3Cmask id='a62bde5b-af55-42c8-87f2-e10e8a48baa0-b' fill='%23fff'%3E      %3Cuse xlink:href='%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-a'/%3E    %3C/mask%3E    %3Cg mask='url(%23a62bde5b-af55-42c8-87f2-e10e8a48baa0-b)'%3E      %3Cg transform='translate(0 -2.349)'%3E        %3Cpath d='M0 2.349h24v24H0z'/%3E        %3Cpath fill='%23576B95' d='M16.45 7.68c-.954 0-1.94.362-2.77 1.113l-1.676 1.676-1.853-1.838a3.787 3.787 0 0 0-2.63-.971 3.785 3.785 0 0 0-2.596 1.112 3.786 3.786 0 0 0-1.113 2.687c0 .97.368 1.938 1.105 2.679l7.082 6.527 7.226-6.678a3.787 3.787 0 0 0 .962-2.618 3.785 3.785 0 0 0-1.112-2.597A3.687 3.687 0 0 0 16.45 7.68zm3.473.243a4.985 4.985 0 0 1 1.464 3.418 4.98 4.98 0 0 1-1.29 3.47l-.017.02-7.47 6.903a.9.9 0 0 1-1.22 0l-7.305-6.73-.008-.01a4.986 4.986 0 0 1-1.465-3.535c0-1.279.488-2.56 1.465-3.536A4.985 4.985 0 0 1 7.494 6.46c1.24-.029 2.49.4 3.472 1.29l.01.01L12 8.774l.851-.85.01-.01c1.046-.951 2.322-1.434 3.59-1.434 1.273 0 2.52.49 3.472 1.442z'/%3E      %3C/g%3E    %3C/g%3E  %3C/g%3E%3C/svg%3E) 推荐 ![](data:image/svg+xml,%3Csvg width='25' height='24' viewBox='0 0 25 24' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M22.242 7a2.5 2.5 0 0 0-2.5-2.5h-14a2.5 2.5 0 0 0-2.5 2.5v8.5a2.5 2.5 0 0 0 2.5 2.5h2.5v1.59a1 1 0 0 0 1.707.7l1-1a.569.569 0 0 0 .034-.03l1.273-1.273a.6.6 0 0 0-.8-.892v-.006L9.441 19.1l.001-2.3h-3.7l-.133-.007A1.3 1.3 0 0 1 4.442 15.5V7l.007-.133A1.3 1.3 0 0 1 5.742 5.7h14l.133.007A1.3 1.3 0 0 1 21.042 7v4.887a.6.6 0 1 0 1.2 0V7z' fill='%23000' fill-opacity='.9'/%3E%3Crect x='14.625' y='16.686' width='7' height='1.2' rx='.6' fill='%23000' fill-opacity='.9'/%3E%3Crect x='18.725' y='13.786' width='7' height='1.2' rx='.6' transform='rotate(90 18.725 13.786)' fill='%23000' fill-opacity='.9'/%3E%3C/svg%3E) 留言