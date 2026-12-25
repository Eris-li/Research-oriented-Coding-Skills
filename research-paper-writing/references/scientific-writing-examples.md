# 量子信息英文论文的句子精读

与[英文遣词造句](scientific-writing.md)配合使用。18 篇论文各读两处，按问题选读。P 编号标识论文，p. 为所列版本的 PDF 页，L 为本次存档正文的行号。反引号标出短语定位，英文替换属于用法分析。合著署名不能确定某句由谁执笔。

## 语料与查法

按署名查阅时，Sisi Zhou 见 P01–03、P12，Haidong Yuan 见 P04–06，Quntao Zhuang 见 P07–09、P18，Liang Jiang 见 P10–12、P14，Alexey V. Gorshkov 见 P13–17。P12 和 P14 各只计一次。

在这 18 篇存档中，检索 we 后跟动作动词的形式，show 出现在 15 篇，find 在 10 篇，demonstrate 在 7 篇，prove 在 5 篇。计数包含摘要，止于致谢、参考文献、附录或补充材料中最先出现的标题。允许两词之间有一个 also、now、first、then 或 further。这里数的是命中该结构的论文篇数，不用于规定用词频率或判定证据强弱。

## 按句子问题查找

- [P01　预处理证明的主语和证据结构（Zhou–Michalakis–Gefen）](#p01)
- [P02　近最优性的层级和严格性限定（Zhou–Chen）](#p02)
- [P03　充要条件与不可能性结果的措辞（Zhou）](#p03)
- [P04　方案层级与推翻先验预期（Yuan）](#p04)
- [P05　量词作用域与有限-无穷对比（Chen–Chen–Yuan）](#p05)
- [P06　否定量词与假设范围的显式标记（Chen–Yuan）](#p06)
- [P07　比较指标与让步插入（Zhuang–Zhang–Shapiro）](#p07)
- [P08　存在性判断中的证据力度与施事标记（Zhuang）](#p08)
- [P09　代词回指简化对比与保证关系的精确否定（Zhuang–Shapiro）](#p09)
- [P10　偏好比较与唯一性路径（Jiang et al.）](#p10)
- [P11　函数关系介词与二段式限定（Jiang et al.）](#p11)
- [P12　极限次序作为前提条件与零优势的范围限定（Zhou–Jiang）](#p12)
- [P13　用限定词框定等价的适用范围（Gorshkov 等）](#p13)
- [P14　区分物理障碍与工程困难时的动词和条件（Gorshkov 等）](#p14)
- [P15　用隐喻主语和参照基准连接单光子图像（Gorshkov 等）](#p15)
- [P16　用否定和存在量词精确陈述可饱和条件（Qian 等）](#p16)
- [P17　区分实验-理论符合程度的措辞（Novikova 等）](#p17)
- [P18　用动词隐喻和归一化基准呈现量子优势（Xia 等）](#p18)

## 同一动词在不同文献和位置中的分工

P06 摘要（L9）用 we show，引言（L17）对同一命题换成 we find that, in contrast to the expectation...。两处宾语相同：show 不带修饰，注意力落在宾语的否定结构；find 配 in contrast to the expectation 把结果放进既有预期的反差里。

P02 第 II 节非正式概述（L137）先写 indicates 配 though not rigorous 标出直觉论证的证据等级，紧接 we prove this rigorously 配定理编号标出严格证明。同节 L103 写 we find in Theorem 1，find 的宾语是定理结论，依据是数学证明而非数据。find 能报告的范围取决于宾语和上下文给出的证据类型，不天然绑定实验发现。

P01 摘要（L25）写 we demonstrate that...，宾语是一条理论断言：通过全局控制，对广泛但非全部的量子态和测量，在独立噪声下渐近恢复无噪声精度极限，依据是证明。P17 摘要（L14）写 we demonstrate experimentally...，宾语变成一个可执行的操作流程；实验结果报告数据与理论预测吻合，并报告效率有实质提升，两项是并列结论而非前者为后者的依据。demonstrate 本身不区分理论与实验，区分来自副词 experimentally 和宾语的性质。选词时需要看动词右侧的搭配，不是给动词本身排强弱。

## 精读条目

<a id="p01"></a>

### P01 · 预处理证明的主语和证据结构（Zhou–Michalakis–Gefen）

- [2210.11393v3，p.5，L275](https://arxiv.org/pdf/2210.11393v3#page=5) `we prove that the optimal control` 节首预告句，外层 we prove 标明本节目标，内层 is given by 是数学英语给出表达式的固定结构，将最优控制的具体形式作为从句内容呈现，适用范围限于纯态与对易测量。

- [2210.11393v3，p.14，L1157](https://arxiv.org/pdf/2210.11393v3#page=14) `a sufficient condition` 在含噪测量渐近极限中标明蕴含方向，满足此条件即可达到 QFI 但不排除其他路径。"necessary condition"将蕴含方向反转为不满足则必不可达，改变的是条件与结论之间的逻辑关系而非对原命题的否定。在实验路径设计中 sufficient 与 necessary 的选择决定读者把条件理解为保证性路径还是排除性限制。

<a id="p02"></a>

### P02 · 近最优性的层级和严格性限定（Zhou–Chen）

- [2502.03536v3，p.4，L137](https://arxiv.org/pdf/2502.03536v3#page=4) `though not rigorous` 插入语将前文分析显式降级为启发性论证，与紧接其后对 3-design 情形使用 prove 形成证据等级对比。删去插入语不会自动改变 indicates 的情态强度，但读者失去了判断哪些结论已有严格证明、哪些仍待补全的显式标记。这种在同一段内用插入语分层标注严格性的写法可迁移到分阶段展开论证的场合。

- [2502.03536v3，p.15，L1089](https://arxiv.org/pdf/2502.03536v3#page=15) `sufficient conditions for randomized measurements` 后接 near-optimal 与 weakly near-optimal 两个层级，声明的是每个层级各自的充分条件而非二者的等价或兼容性。去掉 sufficient 只写"conditions for near-optimality"会让读者无法判断这是完整刻画还是单向蕴含。在涉及多级近似质量时显式写出 sufficient 并分列层级名称可避免将不同定义混为一谈。

<a id="p03"></a>

### P03 · 充要条件与不可能性结果的措辞（Zhou）

- [2402.18765v2，p.1，L33](https://arxiv.org/pdf/2402.18765v2#page=1) `a necessary and sufficient condition` 出现在引言中，声明 RGNKS 条件完整刻画了受限控制策略能否达到 SQL 的边界。sufficient 方向给出可行路径，necessary 方向排除不满足条件时的可能性；只保留一半会丢失等价刻画的另一方向。

- [2402.18765v2，p.4，L127](https://arxiv.org/pdf/2402.18765v2#page=4) `constant QFI upper bounds` 配合 no-go results 给出常数修饰的上界，在 RGNKS 条件被破坏时该界不依赖使用次数，但不意味 QFI 恒定或该上界是最紧的。no-go 是物理学标记不可能性的术语，标出的是被排除的缩放目标而非可改进的中间估计。在需要将结论定性为排除性而非建设性的场合，no-go 比单纯报告 upper bound 更准确地定位贡献类型。

<a id="p04"></a>

### P04 · 方案层级与推翻先验预期（Yuan）

- [1601.04466v2，p.1，L13](https://arxiv.org/pdf/1601.04466v2#page=1) `the most general scheme` 借 SWAP 门将平行方案纳入为特例，建立本文讨论范围内的方案包含层级。这一包含关系限定的是比较框架，不能由此推断不存在更宽的框架，也不能仅凭包含断定严格优势或最优性。most general 配合 as a special case 是建立方案层级的常见结构，使用前需确认所讨论的类确实是最宽的。

- [1601.04466v2，p.4，L135](https://arxiv.org/pdf/1601.04466v2#page=4) `contrary to the conventional belief` 声明结果与常规预期矛盾，belief 标明被推翻的是直觉而非已证定理。换成"contrary to previous results"会把被质疑的对象从预期换作先前结果，读者还需要核对比较范围与前提。推翻预期而非推翻证明时 belief 比 results 准确，这一区分适用于需要界定被挑战对象性质的场合。

<a id="p05"></a>

### P05 · 量词作用域与有限-无穷对比（Chen–Chen–Yuan）

- [2109.05807v3，p.6，L484](https://arxiv.org/pdf/2109.05807v3#page=6) `in general not saturable` 中 in general 是对混合态负面结果的作用域限定，并非精确的量词，它留下可能的例外，不能换成严格全称或概率陈述。去掉 in general 会变成对所有混合态的全称否定，逻辑更强且可能不正确；若需严格范围应补定义。

- [2109.05807v3，p.14，L1251](https://arxiv.org/pdf/2109.05807v3#page=14) `any collective measurement on finite copies` 中 any 是全称量词，配合 finite 与同句 genuinely infinite copies 构成可达性的精确分界线。此处的全称断言限于图 1 中 δ=0 的具体算例，不能直接推广到任意混态。全称量词与 finite/infinite 对比联合锁定了不可能性结论的边界，这一结构在量子信息中用于划定资源门槛时很常见。

<a id="p06"></a>

### P06 · 否定量词与假设范围的显式标记（Chen–Yuan）

- [1903.11259v1，p.1，L17](https://arxiv.org/pdf/1903.11259v1#page=1) `does not always outperform` 中 not always 否定的是全称命题而非存在性命题，表明联合估计并不在所有情形下都优于分别估计。后文随即给出两类参数区间，分别对应联合估计优于和不优于分别估计的情形，not always 恰好为这种部分否定留出空间。在报告非全局性结论时 not always 比"never"或"may not"更精确地匹配已证明正反两类情形并存的事实。

- [1903.11259v1，p.4，L248](https://arxiv.org/pdf/1903.11259v1#page=4) `while assuming the dynamics is fixed` 显式标记前文未优化动力学、仅优化探针态和测量这一前提，与后段引入控制方案后的结果构成对照。省略这一从句会让读者把前文最优性误读为已包含控制的终极结论。

<a id="p07"></a>

### P07 · 比较指标与让步插入（Zhuang–Zhang–Shapiro）

- [1711.10459v2，p.1，L17](https://arxiv.org/pdf/1711.10459v2#page=1) `signal-to-noise ratio advantage` 原句在目标探测场景中，将双模压缩态方案的信噪比与 the optimum classical scheme 的信噪比并列，advantage 指前者相对后者在同一指标上的增益。

- [1711.10459v2，p.4，L121](https://arxiv.org/pdf/1711.10459v2#page=4) `albeit at the cost of` 这里 albeit 接介词短语而非从句，原句先确认可同时测量，再以 albeit 插入多节点代价，最后联系瞬态事件的适用性，让步使读者一次看到折中。代价是需要多个测量节点，而可同时测量才是该方案更适合瞬态事件的理由。用「but at the cost of」同样可接短语，区别在于 albeit 语气更轻、不打断句子主干。

<a id="p08"></a>

### P08 · 存在性判断中的证据力度与施事标记（Zhuang）

- [2103.11054v2，p.1，L14](https://arxiv.org/pdf/2103.11054v2#page=1) `seem to show` 是主句谓语（主语 energetic considerations），不在 Despite 引导的让步介词短语内。seem to 降低断言强度，句末 from that perspective 进一步限定判断范围。

- [2103.11054v2，p.3，L83](https://arxiv.org/pdf/2103.11054v2#page=3) `achieved by any coherent state` 被动语态把 the limit 置于主位承接前文已知信息，新信息落在句末的 any coherent state input under the proper energy constraint。any 把施事扩展到整类相干态，能量条件仍作限定。改为主动态语法正确，主位与焦点的分布随之改变。

<a id="p09"></a>

### P09 · 代词回指简化对比与保证关系的精确否定（Zhuang–Shapiro）

- [2109.11079v1，p.2，L81](https://arxiv.org/pdf/2109.11079v1#page=2) `the former is easily obtained` former 和 latter 分别回指同一句前半段的 Chernoff bound 与 Helstrom limit，免去重复多词术语。whereas 把对比压在一句内，后半段省略了「easily obtained」，读者从平行结构补全。还原省略部分写成「whereas the latter is not easily obtained」在术语密集的对比中可提高清晰度。

- [2109.11079v1，p.4，L199](https://arxiv.org/pdf/2109.11079v1#page=4) `no longer guaranteed to provide` 否定的是保证关系而非结果本身，即替换后下界的证明链断裂，该量是否仍为下界处于未定状态。后文用高低信噪比两个极限的行为为将其当作近似提供理由。写「does not provide a lower bound」则直接断言不是下界，比原文更强。

<a id="p10"></a>

### P10 · 偏好比较与唯一性路径（Jiang et al.）

- [0709.4539v2，p.1，L19](https://arxiv.org/pdf/0709.4539v2#page=1) `rather than for direct state transfer` 在有损通道语境下，more desirable 表达偏好比较，rather than 标记被比下去的一方，但不排除直接态传输的物理可能性。前半句用不定式 to generate，后半句用介词 for，形式不对称。

- [0709.4539v2，p.16，L585](https://arxiv.org/pdf/0709.4539v2#page=16) `the only way to propagate error` the only way 把误差传播路径限定为纠缠对的初始误差；范围由主语 The circuit of Fig. 21c 限于该电路，(say, S₁ to S₂) 是举例而非穷举。将 the only way 换为「a possible way」会把排他声明变为存在性声明。

<a id="p11"></a>

### P11 · 函数关系介词与二段式限定（Jiang et al.）

- [0809.3629v2，p.1，L15](https://arxiv.org/pdf/0809.3629v2#page=1) `decreases exponentially with the distance` with 标记 distance 为函数自变量，表示「随距离增大而指数衰减」。due to the fiber attenuation 紧跟其后归因，两个介词分别承担「如何变化」和「为何变化」。用「over the distance」强调重点会偏向空间范围描述，但两个介词并非绝对不可互换，差异在于是否直接表达函数依赖。

- [0809.3629v2，p.4，L125](https://arxiv.org/pdf/0809.3629v2#page=4) `not needed for communication` 前半句 only important to obtain the logical outcomes 已经把"重要"限定在获取逻辑结果这一种用途上；后半句 not needed for communication 排除站间通信对物理比特输出的必要性。important 判断价值，needed 判断必要性，两者不同义，但 only 已将 important 的适用范围收窄到逻辑结果。

<a id="p12"></a>

### P12 · 极限次序作为前提条件与零优势的范围限定（Zhou–Jiang）

- [2003.10559v3，p.7，L488](https://arxiv.org/pdf/2003.10559v3#page=7) `must first take the limit` must 表示逻辑必要性，first...before 编码两步极限操作的不可交换次序，即先取 N→∞ 再取 ε→0。because 后面给出两项并列原因。将 must 换为「should」会把数学必要降为方法论建议。

- [2003.10559v3，p.9，L642](https://arxiv.org/pdf/2003.10559v3#page=9) `provide no advantage over parallel` 在 HNKS 条件不成立的前提下，该句断言序列策略相对并行策略无优势，asymptotically 限定结论只对渐近情形作出断言，对有限资源情形未作判断。删去 asymptotically 会丢失这一限定。

<a id="p13"></a>

### P13 · 用限定词框定等价的适用范围（Gorshkov 等）

- [quant-ph/0604037v3，p.4，L139](https://arxiv.org/pdf/quant-ph/0604037v3#page=4) `a certain degree of` 限定 equivalence 的程度，表示部分等价。等价涉及的具体量（最优效率和最优自旋波）由前文分句给出，该短语本身不否定其他方面的等价，也不指定哪些量。

- [quant-ph/0604037v3，p.2，L91](https://arxiv.org/pdf/quant-ph/0604037v3#page=2) `smoothest possible spin wave` 在给定光学深度下标记平滑程度与反向传播量之间折中的最优端。换成 a smooth spin wave 会丢掉最优性语义；折中的另一端由同句 with the least amount of (backward) propagation 交代。

<a id="p14"></a>

### P14 · 区分物理障碍与工程困难时的动词和条件（Gorshkov 等）

- [0706.3879v2，p.1，L13](https://arxiv.org/pdf/0706.3879v2#page=1) `prohibits high-fidelity addressing` 在衍射极限聚焦下，当相同原子间距为 $\lambda$ 量级或更小时，光学分辨率排除了对单个原子的高保真度寻址。prohibits 表达受限条件下的不可行，换成 limits 或 hinders 不足以传达排除。

- [0706.3879v2，p.3，L49](https://arxiv.org/pdf/0706.3879v2#page=3) `insignificant effect` 判断来自数值模拟，provided $\Omega_{ca} < 0.1\,\Omega_c$ 是结论成立的条件从句，省掉它结论就变成无条件的。括注 (which will always hold below) 把该条件与后续取值联系起来，两者功能不同：provided 限定成立范围，括注确认后文参数落在此范围内。

<a id="p15"></a>

### P15 · 用隐喻主语和参照基准连接单光子图像（Gorshkov 等）

- [1103.3700v1，p.1，L23](https://arxiv.org/pdf/1103.3700v1#page=1) `the photon sees` 以光子作主语，直接呈现光子在阻塞区内外遭遇不同有效介质的图景。被动态改写会将叙述焦点转向介质性质。该段已有 control field 一词，若改写为 the field propagates through，field 会与 control field 产生指代冲突。

- [1103.3700v1，p.2，L69](https://arxiv.org/pdf/1103.3700v1#page=2) `as expected for` 把刚得到的共振衰减结果锚定在读者已有知识（二能级介质的指数衰减）上，标示这是预期参照。换成 consistent with 会失去"这正是你应该预见到的"这层信号。在从特殊极限验证一般公式的写法中，两者的论证功能不同。

<a id="p16"></a>

### P16 · 用否定和存在量词精确陈述可饱和条件（Qian 等）

- [2011.01259v1，p.2，L57](https://arxiv.org/pdf/2011.01259v1#page=2) `there must be some` 这是可饱和性的必要条件：必须存在某种固定 $k-1$ 个自由度的方式，使得该操作不额外提供关于目标量 $q(\boldsymbol{\theta})$ 的有用信息。any 在否定句中把有用信息的要求推到零，弱化成 little 则把精确的不存在变成模糊小量。

- [2011.01259v1，p.5，L200](https://arxiv.org/pdf/2011.01259v1#page=5) `applies to physical settings beyond` 原句在推广到 qubit sensors 之外时附了两个条件——需满足对应的方程假设并使用相应的半范数——并用 should hold 而非断言。先扩后收的结构让读者同时看到推广潜力和实际边界。去掉条件，读者可能在不满足假设的系统上套用结论。

<a id="p17"></a>

### P17 · 区分实验-理论符合程度的措辞（Novikova 等）

- [quant-ph/0702266v1，p.1，L14](https://arxiv.org/pdf/quant-ph/0702266v1#page=1) `good agreement` 表示与理论预测的比较结果，没有统一的数值刻度，精度承诺取决于后文实际展示的比较方式。

- [quant-ph/0702266v1，p.2，L52](https://arxiv.org/pdf/quant-ph/0702266v1#page=2) `is consistent with` 原句讨论多种控制场轮廓下最优效率不随轮廓变化的观测。写入和读出时忽略自旋退相干和其他损耗是理论预测的条件，不是观测的前提。consistent with 表达观测未排除该理论预测，换成 confirms 则承诺观测为理论提供了正面证据，后者需要对系统误差和替代解释有更充分的排除。

<a id="p18"></a>

### P18 · 用动词隐喻和归一化基准呈现量子优势（Xia 等）

- [1910.08825v3，p.5，L71](https://arxiv.org/pdf/1910.08825v3#page=5) `quantum advantage survives` 原句的比较条件是纠缠与经典可分方案使用相同 EOT，在此前提下"survives"传达低转换效率没有消灭量子优势的信息。这个动词暗含读者可能预期低效率会消灭优势，但不意味着优势大小随效率下降保持不变。换成"persists under"同样表达存续，语气更中性，省去了对抗性隐喻，两者都是可行的选择。

- [1910.08825v3，p.4，L61](https://arxiv.org/pdf/1910.08825v3#page=4) `normalized to the SQL` 把标准量子极限设为归一化参照。归一化因子由问题定义中的权重预先确定，不是从数据中拟合得到的参数。
