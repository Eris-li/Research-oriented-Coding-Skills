# Scientific Writing · 英文遣词造句

供英文初稿、翻译、局部润色和只读审阅按需查用。先确定一句话要传达的对象、关系与证据，再选表达。保留项目术语、符号和作者已明确的语气。段落顺序见[论文结构](paper-structure.md)，符号定义见[记号设计](notation-design.md)。

**按问题查阅**　主语、谓语、时态与因果见第 1–4 节，否定、条件、比较与数量变化见第 5–8 节，指代、拆句、公式和压缩见第 9–12 节。

[P01](scientific-writing-examples.md#p01)–[P18](scientific-writing-examples.md#p18) 指向[句子精读库](scientific-writing-examples.md)中的论文。库内按原文短语、页码和存档行号定位。以下教学对照为原创，判断依赖给定语境，不将合著论文中的句法归为某位作者的固定偏好。

## 写作和审阅时怎样用

- **起草。** 先从材料中确认动作主体、实际比较的量、证据类型和必要条件。选取下面对应的一节，写完后把每个新增事实指回依据。
- **翻译和润色。** 对照原句复查主语指代、量词、时间、比较口径与因果方向。把并列、插入和从句拆回各自的断言，逐一查证。材料没有给出某项结果，不代表该项实验没有做过。
- **只读审阅。** 先用主技能的三项终审要求检查事实，再标出真正改变含义或造成歧义的词与句法，说明影响。不因个人偏好强行统一语态或字数，不提供替换稿。

## 1 主语和语态决定先谈什么

一个句子的主语位置选谁，决定读者先看到什么。[P01](scientific-writing-examples.md#p01) L275 写 `we prove that the optimal control is given by...`，主句主语是作者（we prove），承担证明的责任；that 从句内部用被动结构把待证对象 optimal control 推到从句主语位，让结论与定理陈述中的术语直接对齐，读者不需要在长句里找被证明的东西是什么。两层主语各做各的事：外层标施事，内层标论题。

[P15](scientific-writing-examples.md#p15) L23 `the photon sees...` 以光子作主语，整段跟踪的就是光子在不同区域遭遇什么。如果改成被动态 `different effective media are encountered`，叙述焦点转向介质性质，光子退出主语位，读者需要自己追踪观察对象。两种写法都合语法，区别在于谁留在句首持续接收后续谓语。

选主动还是被动，要看这个句子需要先呈现谁。把校准写成两种形式可以看到差别：

> `We calibrated the detector.`（原创）

强调的是动作和执行者。

> `The detector was calibrated.`（原创）

强调的是对象及其状态，动作退后。如果后文要讨论探测器的性能而不是谁做了什么，被动态更顺；如果要接着说作者下一步做了什么，主动态更顺。语态不是风格偏好，它编排的是这句和下句之间的信息衔接。

## 2 谓语和宾语一起选

动词的精确程度取决于它右边接什么宾语、句中还有什么修饰。不能只把动词按强弱排队，因为同一个动词换一个宾语就改变了它承诺的东西；但动词本身也携带语义——prove 承诺逻辑证明，indicate 只承诺迹象——选词要同时看动词和搭配。

[P02](scientific-writing-examples.md#p02) L137 先写 `though not rigorous`，再接 `indicates`：插入语把证据等级标在句面上，indicates 把启发性分析的结论标记为迹象而非定理；紧接着同段写 `we prove this rigorously`，prove 的宾语指向 3-design 这一特定情况的命题。两句的证据区分既靠插入语和修饰词，也靠动词自身的承诺等级：indicate 只给方向，prove 给出完整证明。

搭配提示：derive 通常接推导所得的表达式或界（derive an upper bound）；construct 接给出的具体对象（construct a family of codes）；prove 接命题（prove that the code achieves capacity）。选哪个动词，要先确定宾语是什么、证据在哪里。

[P06](scientific-writing-examples.md#p06) 摘要 L9 `we show` 和引言 L17 `we find that, in contrast to the expectation...` 报告的是同一个理论发现。show 不带修饰，注意力落在宾语的否定结构上；find 配 `in contrast to the expectation` 把结果放进预期反差里。

[P17](scientific-writing-examples.md#p17) L14 `we demonstrate experimentally a procedure...`，demonstrate 的宾语是一个可执行的实验流程，experimentally 标出证据类型。同一个 demonstrate 在 [P01](scientific-writing-examples.md#p01) 摘要里接的是理论断言，依据是证明。选 demonstrate 还是 show 还是 prove，要先确定宾语是什么、证据在哪里，然后看哪个动词和这组搭配匹配。

## 3 时态和情态

定义和数学恒等式用现在时（`the fidelity is defined as...`），因为它们不依赖实验时间。本文执行的操作也常用现在时（`we construct...`），读者把论文当作当下展开的论证来读。既往实验的具体结果用过去时（`the measured efficiency reached the design target`），但过去时标记的是实验发生在过去，不意味着结论已经失效或被推翻。多篇文献至今积累的结论可用现在完成时（`several groups have observed this scaling`），标记的是跨越多个时间点至今仍然成立的积累。

情态动词控制的是作者对结论的承诺程度。假设已知事实是：数值检验了一个候选态，观察范围内误差符合模型。下面几句话展示合乎证据与越界之间的边界：

> `The computed errors are consistent with the model over the tested range.`（原创）

合乎证据：只报告已测范围内误差与模型吻合，不声称最优。

> `This state is optimal.`（原创）

越界：没有全局证据就断言最优。

> `This state may be optimal.`（原创）

情态动词 may 把断言降为可能性，但最优性仍不是已测范围内的证据所能得出的发现。

> `We have not ruled out that a better state exists.`（原创）

换一种方式标记同一限制：直接说还没排除什么。这比 may 更明确，因为它指出了缺少的证据是什么。

## 4 因果主张需要什么依据

[P11](scientific-writing-examples.md#p11) L15 `decreases exponentially with the distance` 中 with 标记函数依赖关系——随距离如何变化；紧随其后 `due to the fiber attenuation` 归因——为什么变化。两个介词各管一件事，with 描述伴随变化，due to 声称原因。把 with 换成 due to 会在还没给出机制的位置就提前归因。

[P17](scientific-writing-examples.md#p17) L52 `is consistent with` 说的是：观测结果与一个有条件的理论预测相容，该预测在写入及读出时忽略了自旋退相干与其他损耗。观测本身没有声称这些损耗实测为零。

区分伴随观测、与理论相容和因果断言，对结论的可靠性至关重要。假设已知事实是：观测到温度改变时线宽也改变，仅此而已，没有控制变量、没有确定变化方向、没有理论模型。

> `The linewidth changed with the temperature.`（原创）

合乎证据：只报告两个量同时变化的观测，不暗示谁控制谁。

> `The linewidth change is consistent with thermal broadening.`（原创）

越界：thermal broadening 凭空增加了变宽的方向（线宽增大）和物理机制，这些都不在已知事实中。

> `The temperature change caused the linewidth to broaden.`（原创）

越界：因果断言加方向，需要控制变量实验或已确立的物理机制支持。即使加上 may 写成 `may have caused`，仍然在补充一个没有证据的因果方向——可能的因果仍然是因果主张，只是降了确信度，没有降主张类型。

## 5 否定、量词和保证

否定一个全称命题和否定结果本身是两件事。[P06](scientific-writing-examples.md#p06) 引言写 `does not always outperform`，否定的是"在所有情形下都优于"，逻辑上等价于存在至少一个反例，但不能单独推出"在所有情形下都不优于"，也不能推出"在大多数情形下优于"。后文随即给出两类参数区间，分别对应优于和不优于的情形，`not always` 恰好为这种正反两面并存的结论留出空间。

假设同一个联合估计问题，把否定对象换掉，两句话的承诺截然不同：

（原创）`Joint estimation does not always outperform separate estimation under this model.`

（原创）`Joint estimation never outperforms separate estimation under this model.`

前者只承诺存在至少一个反例，后者排除所有情形。如果你证明了两类参数区间分别对应不同结果，`never` 与已证事实矛盾，`not always` 才准确。注意 `not always` 不蕴含"通常仍优于"，对多数情形不置可否。

[P09](scientific-writing-examples.md#p09) 用另一种方式否定：`no longer guaranteed to provide` 否定的是保证关系，而非下界本身。写 `does not provide a lower bound` 则断言该量不是下界，比否定保证关系更强，且缺乏证明支持。选择否定"保证"还是否定"结果"取决于你的证据覆盖了哪一层。

## 6 条件和极限

`B if A` 承诺 A 成立时 B 成立，对 A 不成立时不置可否。`B only if A` 方向相反：B 成立则 A 必然成立，即 A 是 B 的必要条件。`B if and only if A` 同时锁定两个方向。`B provided A` 在功能上接近 `if`，但把 A 显式标记为前提条件，提醒读者去核实。[P01](scientific-writing-examples.md#p01) 写 `a sufficient condition`，满足它即可达到目标但不排除其他路径；[P03](scientific-writing-examples.md#p03) 写 `a necessary and sufficient condition`，同时声明充分性与必要性，丢掉任何一半都会破坏等价刻画。

极限次序是一种特殊的条件依赖。[P12](scientific-writing-examples.md#p12) 写 `must first take the limit`，要求先令 $N\to\infty$，再令 $\varepsilon\to 0$；`must` 表示逻辑必要性，次序不可交换。把 `must` 换成 `should` 会把数学必要降为方法论建议，读者可能误以为反序取极限只是不方便而非不正确。

条件可以嵌套。[P16](scientific-writing-examples.md#p16) 的可饱和性必要条件写 `there must be some`，要求存在一种固定 $k-1$ 个自由度的方式使得后续条件成立：外层是必要条件（`must`），内层是存在量词（`some`），两层分别回答"是否必须"和"是否存在"。拆句时要让与结论相关的前提仍然可见——把 `provided` 从句移到前一段末尾再在下一段写结论，读者就需要回翻才能核实条件是否满足。`whereas` 把对比压在一句内，但它连接的是并列观察，不负责从一侧向另一侧传递假设。

## 7 比较对象与资源

比较两个量需要平行结构：被比较的对象在语法上占据相同位置，比较的指标相同，条件对齐。考虑一个原创例子：在相同曝光时间下，方案 A 与方案 B 的均方误差不同，已知 A 的均方误差较小。

（原创）`With the same exposure time, the mean squared error of scheme A is smaller than that of scheme B.`

`that of` 回指 `the mean squared error`，使读者确认被比较的是同一指标在两个方案上的取值。省掉 `that of` 写成 `smaller than scheme B`，语法上在比较误差与方案本身，逻辑不通。

（原创，错误示范）`The mean squared error of scheme A is smaller than scheme B.`

这句把误差和方案放在 `than` 两侧，不是合法的比较。配平结构本身不等于证明某个机制——你只报告了两个数值的大小关系，没有解释为什么 A 更小。[P07](scientific-writing-examples.md#p07) 写 `signal-to-noise ratio advantage` 时显式写出最优经典方案 `the optimum classical scheme` 作为比较基准，增益的量化才有意义。

## 8 数量变化和达到界

`by` 标记变化幅度，`to` 标记终值。假设一项误差率由 8% 降到 6%：

（原创）`The error rate decreased to 6%.`

（原创）`The error rate decreased by two percentage points.`

第一句报告终值，第二句报告绝对变化量。如果写 `decreased by 25%`，报告的是相对减少——从 8% 到 6% 的降幅占原值的四分之一。两个百分点和 25% 描述同一件事的不同侧面，混用会误导读者。

`achieve` 和 `attain` 都可以表示达到，但宾语性质决定句子承诺什么。[P12](scientific-writing-examples.md#p12) 在 HNKS 条件不成立的前提下写 `provide no advantage over parallel`，结论限定在渐近极限（`asymptotically`），删去该词会让读者推断有限资源下同样无优势。[P08](scientific-writing-examples.md#p08) 写 `achieved by any coherent state` 时，`any` 把施事扩展到整类相干态，但 `under the proper energy constraint` 仍将其限定于给定能量条件。标度律的渐近逼近、有限资源下的精确达到、受约束条件下的可达性是三种不同的"达到"，动词相同时区分来自修饰语和前提从句。

## 9 冠词、名词串与主谓一致

英文冠词的选择取决于读者在当前语境能否唯一辨认所指对象。the 预设读者此刻可以确定指的是哪一个，但语境中的可辨认不能代替数学上的唯一性证明。一个优化问题可能有多个解，但如果上文刚证明了某个解的性质，下文写 `the solution obtained above` 用 the 是因为读者已能确定所指。反过来，即使解唯一，首次提出问题时仍可写

> `a solution to the optimization problem`

因为读者此时尚未建立指称。a 标记的是信息状态，不是在宣称解不唯一。

主谓一致的难点常出现在集合名词与复数名词混用时。比较两个句子：

> `A set of candidate measurements is constructed from these observables.`

> `The candidate measurements are applied to the quantum state.`

第一句主语是 set，动词单数；第二句主语是 measurements，动词复数。写作时先确认句子在谈容器还是容器里的元素。

名词串过长时，读者无法判断修饰对象。`optimal quantum control unitary gate sequence` 里 optimal 修饰的是 control、unitary、gate 还是整个 sequence，仅凭词序无法确定。展开为带介词的形式不需要词数阈值，只需要出现歧义就展开：

> `an optimal sequence of unitary gates for quantum control`

介词 of 和 for 把修饰关系写明，optimal 只能修饰 sequence。

## 10 回指与拆句

当段落里出现两个单数名词，代词 it 就可能指向任何一个。假设上文提到 input pulse 和 reference pulse，紧接着写

> `It is attenuated before entering the medium.`

读者无法判断 it 指哪个脉冲。消歧的方式是重复关键名词：

> `The input pulse is attenuated before entering the medium.`

[P09](scientific-writing-examples.md#p09) 的 `the former...the latter` 之所以有效，是因为前文恰好只列出 Chernoff bound 和 Helstrom limit 两项，读者能按顺序一一对应。先行项超过两个或间隔过远时，former/latter 反而增加回溯负担。

[P07](scientific-writing-examples.md#p07) 中 `albeit at the cost of` 把让步嵌入主句，让同时测量的能力和多节点的代价在一句内完成交接。如果拆成两句，前提"可同时测量"容易与代价脱钩，读者需要自行重建折中关系。拆句的原则是每句保留自己的动作主体和前提条件；当前提只在前句出现、后句靠代词隐式继承时，拆开后要把前提补回去或用从句显式标记。

## 11 公式作为句子成分

给定事实：在 $n>0$ 次试验中观察到 $k$ 次成功，定义观测频率 $f=k/n$。用这组事实写两种句式。

式后接 where 展开符号：

> Let $f = k/n$ be the observed frequency, where $k$ is the number of successes in $n > 0$ trials.

where 从句延续主句标点，逐一交代各符号的含义，即使符号在前文已定义过，在关键定义句中用 where 重新锚定也是常见做法。

式中公式作主语：

> Given $n > 0$ trials with $k$ successes, $f$ denotes the ratio $k/n$.

这里 $f$ 作主语，denotes 作谓语，$k/n$ 作宾语，句号直接落在公式后。替换检查："$f$ denotes the ratio of successes to total trials"仍是完整句。公式结尾是否加逗号取决于公式在句中的句法角色，不能一律认为未完句就必须加。

注意 which 引导的非限制性从句如果跟在公式后面，先行词可能是紧邻的名词，也可能回指前面整个分句。如果存在歧义，直接复述名词比依赖 which 更可靠。

## 12 删冗余与译后回读

中文论文译成英文后常见的冗余不在修辞风格，而在句内重复了读者已能推断的信息。"我们利用该方法对系统进行了分析"里"利用该方法"和"进行了"都可以省掉，直接写 `We analyzed the system` 即可传达同样的动作和施事。但如果"该方法"是本句首次告诉读者用了哪种方法，省掉就丢失了限定，此时应保留并写出方法名称。判断标准是这个词是否在本句承担了读者尚不知道的限定或转折。

转折词同理。`However, in contrast to Ref. [3], our bound is tight.` 里 however 和 in contrast to 做同一件事，去掉 however 不丢信息。但如果上一句刚说"该界与 Ref. [3] 形式相似"，转折词提示读者接下来的结论方向变了，省掉会让相似与差异的衔接断裂。

译后回读的核心是检查英文句的断言范围是否与中文原句一致。如果中文写"在某些情形下不成立"，英文不能译成 `does not hold`——省掉"在某些情形下"把部分否定变成了全称否定。审阅时只需指出哪个词改变了断言范围以及影响是什么，不需要代写替换句。

## 交回前的语义核对

把句子中的每一个从句与给定材料配对，特别核对解释性从句是否加入未提供的操作、器件或原因。公式入句后复查分母取值域、分支是否互斥和适用范围。最后把压缩后的结论单独读一遍，看原来的条件还在不在。只交用户要求的内容，核对过程不写进稿件。
