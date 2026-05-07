# GPT Image 2 黑皮书

## 正文 + 中英对照附录完整版

> 正文采用 **40页全量 Prompt 解构版** 的写法，保证阅读流畅、图文并茂。  
> 附录收录 **完整版提示词中英对照**，方便中文读者理解 GPT Image 2 背后的生成逻辑与 Prompt 写法。

---

# 正文

## 40页全量 Prompt 解构版

> 这不是从 PPT 中抽选出来的一本节选册，而是以 **40 页定稿 PPT 为完整母本**，逐页保留最终画面，并补上用于生成页面的提示词与方法说明。  
> 读者看到的不是单纯结果，而是结果背后的生成逻辑。

![封面](./visual-assets/slide01-cover.png)

---

## 使用说明

本书每一页均包含 3 个层面：

1. **成稿页**：最终定稿 PPT 页面  
2. **页面解说**：这页在讲什么，为什么这样设计  
3. **生成提示词（整理版）**：用于生成该页视觉的核心 prompt

提示词不是逐字保留运行日志，而是经过整理后的可读版本。目的不是复刻字符串，而是让读者理解：

- 任务目标是什么
- 版式要求是什么
- 风格要求是什么
- GPT Image 2 在背后究竟承担了什么工作

---

## P1｜封面

![P1](./visual-assets/slide01-cover.png)

**页面解说**  
用“王座科技报刊风”直接定调：这不是普通模型介绍，而是一场关于权力更迭、代际变化和行业判断的发布式叙事。

**生成提示词（整理版）**
```text
16:9 中文 PowerPoint 封面页，royal tech editorial 风格。
炭黑背景、冷白文字、帝王金点缀。
主标题：生图模型新王，GPT Image 2 凭啥登基？
副标题：当AI终于把字写对，把题做对。
中心是一座由海报、信息图、社交媒体 UI、展厅数字内容碎片构成的“王座”式抽象结构。
整体像高端科技评论杂志封面，而不是赛博炫技海报。
```

**这页体现的能力**  
风格统一、标题压场、复杂隐喻视觉组织。

---

## P2｜目录

![P2](./visual-assets/slide02-toc.png)

**页面解说**  
目录页不是普通清单，而是章节导航板。它要保持秩序感，同时让整套视觉不掉出黑金体系。

**生成提示词（整理版）**
```text
16:9 中文目录页，沿用黑金 royal tech editorial 风格。
标题：目录。
四张大编号卡片：01 为什么它值得讲，02 它到底强在哪，03 它对我们行业意味着什么，04 风险、案例与后果。
背景轻微叠加 AI 生成图像纹理与信息图碎片，但页面保持干净、结构化。
```

**这页体现的能力**  
信息秩序、章节结构、低噪音排版控制。

---

## P3｜章节页：为什么它值得讲

![P3](./visual-assets/slide03-ch1.png)

**页面解说**  
章节页负责转场，不负责讲满。重点是气质切换和章节落锤。

**生成提示词（整理版）**
```text
Chapter 01 章节过渡页。
主标题：为什么它值得讲。
副句：不是又一个会画图的模型，而是一个开始影响交付逻辑的模型。
背景使用海报、UI、信息图、展厅内容碎片隐入黑色空间，带轻微“新秩序升起”的感觉。
```

**这页体现的能力**  
章节转场、留白控制、情绪铺垫。

---

## P4｜先给答案

![P4](./visual-assets/slide04-answer.png)

**页面解说**  
这页不再做分析，而是先把结论砸下来：GPT Image 2 最值钱的不是美术感，而是“字准 + 懂题”。

**生成提示词（整理版）**
```text
核心观点页。
主标题：先给答案。
大句：GPT Image 2 最大的优势，不是更会画，而是文字准确性 + 语义理解力。
辅句：它开始更像一个能交付任务的视觉生产工具。
背景由可读文本、结构化版式、信息图层和 AI 图像面板构成，强调“结构胜于花哨”。
```

**这页体现的能力**  
观点压缩、视觉与判断同步成立。

---

## P5｜老模型最爱翻车的地方

![P5](./visual-assets/slide05-old-problems.png)

**页面解说**  
这一页不是批评模型，而是在建立问题场景。先让读者看见“旧世界到底烂在哪儿”。

**生成提示词（整理版）**
```text
诊断页。
主标题：老模型最爱翻车的地方。
四个问题标签：字写不对、结构混乱、复杂需求听不懂、好看但不能用。
右侧/中部是一面翻车证据墙：乱码海报、错误信息图、失控 UI、华丽但不实用的视觉。
```

**这页体现的能力**  
问题陈列、反例组织、负面案例可视化。

---

## P6｜错字不是瑕疵，是判死刑

![P6](./visual-assets/slide06-fatal-errors.png)

**页面解说**  
把“错字”从美术问题上升成业务问题，这是整套叙事里很关键的一步。

**生成提示词（整理版）**
```text
判决式内容页。
标题：错字不是瑕疵，是判死刑。
副标题：海报错字不能发 / 信息图标错不能用 / UI文案乱了不能讲。
三张业务场景图并列，错误区域用少量红色标注框圈出。
整体气质像一页“证据与裁决”。
```

**这页体现的能力**  
业务语义、错误聚焦、黑金体系下的局部红色提醒。

---

## P7｜它解决的不是小毛病，是行业顽疾

![P7](./visual-assets/slide07-fixes-pain.png)

**页面解说**  
这页从“旧问题”转到“新能力”，是全书最典型的问题—解决方案桥梁页。

**生成提示词（整理版）**
```text
转折页。
标题：它解决的不是小毛病，是行业顽疾。
副句：字能写对 / 结构能理顺 / 复杂要求能听懂。
做三组前后对照：乱码到可读、失控到有结构、误解 prompt 到多约束成功落地。
```

**这页体现的能力**  
前后对照、能力映射、逻辑承接。

---

## P8｜它不是只会文生图

![P8](./visual-assets/slide08-positioning.png)

**页面解说**  
先把模型身份讲清楚，后面所有结论才站得住。这里要让 GPT Image 2 看起来像“能力矩阵”，而不是“单点功能”。

**生成提示词（整理版）**
```text
能力地图页。
标题：它不是只会文生图。
副标题：生成 + 编辑 + 图文混排 + 复杂任务理解。
四象限或四面板，分别展示生成、编辑、图文版式、复杂任务结构。
避免廉价 icon，使用高级视觉符号。
```

**这页体现的能力**  
抽象能力可视化、战略定位、面板组织。

---

## P9｜从猜你想要什么，到理解你要交付什么

![P9](./visual-assets/slide09-shift.png)

**页面解说**  
这页是全书的核心判断之一：不是氛围感变强了，而是任务感变强了。

**生成提示词（整理版）**
```text
左右对照页。
标题：从猜你想要什么，到理解你要交付什么。
副句：氛围图 → 任务图。
左侧是漂亮但含糊的氛围海报，右侧是可读、可交付、层级明确的任务型设计。
```

**这页体现的能力**  
概念对照、抽象判断具象化。

---

## P10｜章节页：它到底强在哪

![P10](./visual-assets/slide10-ch2.png)

**页面解说**  
正式进入能力拆解部分，章节页要把“能力页”气质收束得更硬、更理性。

**生成提示词（整理版）**
```text
Chapter 02 章节过渡页。
标题：它到底强在哪。
副句：不是单点炫技，而是文字、理解与交付能力同时抬升。
背景使用带可读中文标题的海报、UI 面板、菜单、信息图结构。
```

**这页体现的能力**  
能力章节定调、风格延续、信息密度预告。

---

## P11｜文字终于不是抽奖了

![P11](./visual-assets/slide11-text-power.png)

**页面解说**  
这是整套 PPT 最重要的实证页之一，直接拿出多场景例证建立说服力。

**生成提示词（整理版）**
```text
文字能力页。
标题：文字终于不是抽奖了。
副句：图里的字，第一次开始值得认真看。
右侧做证据墙：中文海报标题、菜单、手机 UI 按钮、产品信息图标注。
左侧保留三条短句：标题更像标题 / 按钮更像按钮 / 中英混排更稳。
```

**这页体现的能力**  
多样例证、中文文字呈现、商业场景适配。

---

## P12｜它开始会读题了

![P12](./visual-assets/slide12-semantic.png)

**页面解说**  
这一页要让读者看到“复杂需求是怎么被拆进去的”，而不是只告诉他“模型很聪明”。

**生成提示词（整理版）**
```text
语义理解页。
标题：它开始会读题了。
副句：强的不只是出图，而是理解复杂任务。
左侧列中文主标题、英文副标题、品牌色、三栏结构、底部CTA、科技感等条件标签。
右侧是一张把这些约束同时整合好的海报/信息图。
```

**这页体现的能力**  
条件理解、结构整合、任务约束同时满足。

---

## P13｜不是识别词，是理解关系

![P13](./visual-assets/slide13-relations.png)

**页面解说**  
“懂题”不只是知道词义，更是知道谁该放在哪、谁该抢眼。

**生成提示词（整理版）**
```text
设计拆解页。
标题：不是识别词，是理解关系。
副句：主标题 / 副标题 / CTA / 图注 / 视觉焦点。
右侧是一张完成度高的海报，配细金线标注其层级关系。
左侧保留短解释文字。
```

**这页体现的能力**  
层级理解、信息关系、设计语言分析。

---

## P14｜复杂需求终于不再像拆盲盒

![P14](./visual-assets/slide14-multi-constraint.png)

**页面解说**  
这里把复杂 prompt 从“咒语”翻译成“需求单”。

**生成提示词（整理版）**
```text
多约束任务页。
标题：复杂需求终于不再像拆盲盒。
副句：多约束任务，第一次更像下需求单。
左边是约束标签堆栈，右边是满足这些条件的成图，并用金线箭头建立对应关系。
```

**这页体现的能力**  
条件可视化、prompt 结构化、因果关系表达。

---

## P15｜这不是体验升级，是工作流升级

![P15](./visual-assets/slide15-workflow.png)

**页面解说**  
从这一页开始，讨论从“模型会什么”转向“团队能少做什么”。

**生成提示词（整理版）**
```text
工作流页。
标题：这不是体验升级，是工作流升级。
副句：Prompt门槛下降 / 首稿命中率提升 / 返工率下降。
做一张精炼的前后流程对照图，减少来回循环，突出更快收敛。
```

**这页体现的能力**  
流程可视化、效率表达、业务语言转换。

---

## P16｜好看的图很多，能上岗的图很少

![P16](./visual-assets/slide16-demo-production.png)

**页面解说**  
这页把“惊艳”与“交付”拉开距离，是整套 PPT 最重要的价值判断之一。

**生成提示词（整理版）**
```text
Demo vs Production 对照页。
标题：好看的图很多，能上岗的图很少。
副句：朋友圈图 ≠ 官号图。
左边是漂亮但不可用的 Demo 感设计，右边是结构清晰、文字准确、接近商用成品的 Production 感设计。
```

**这页体现的能力**  
交付标准、商业语境、审美与可用性的区分。

---

## P17｜章节页：它对我们行业意味着什么

![P17](./visual-assets/slide17-ch3.png)

**页面解说**  
从模型能力转到行业影响，章节页要把“技术讨论”切换成“行业后果”。

**生成提示词（整理版）**
```text
Chapter 03 章节过渡页。
标题：它对我们行业意味着什么。
副句：影视动画、展厅数字内容、企业宣传片、文博科普，都将先从前期开始被改写。
背景使用分镜、展厅空间、企业片 moodboard、文博知识可视化元素。
```

**这页体现的能力**  
行业桥接、主题切换、复杂背景拼接。

---

## P18｜它对我们行业，不只是提效

![P18](./visual-assets/slide18-industry-efficiency.png)

**页面解说**  
这是从“模型能力”跳到“内容公司语境”的第一步。告诉读者：问题已经贴脸开大。

**生成提示词（整理版）**
```text
行业应用页。
标题：它对我们行业，不只是提效。
副句：而是在改写前期创意与视觉沟通流程。
展示展厅、文博、企业影片、动画开发等业务相关画面组合。
```

**这页体现的能力**  
行业落地感、业务语境转换、图像跨场景统一。

---

## P19｜这不是离我们很远的技术，它已经贴脸开大了

![P19](./visual-assets/slide19-industry-bridge.png)

**页面解说**  
这页要让内容公司的人立即意识到：这件事和自己不是“以后有关”，而是“现在有关”。

**生成提示词（整理版）**
```text
行业桥接页。
标题：这不是离我们很远的技术，它已经贴脸开大了。
副句：影视动画 / 展厅数字内容 / 企业宣传片 / 文博科普影片。
四象限或四区拼贴，分别对应四类业务。
```

**这页体现的能力**  
业务识别感、行业地图式表达。

---

## P20｜影视动画：它先改变的不是成片，是前期

![P20](./visual-assets/slide20-animation.png)

**页面解说**  
这页把“前期开发墙”可视化，让动画行业的人一眼知道它先介入哪儿。

**生成提示词（整理版）**
```text
影视动画页。
标题：影视动画：它先改变的不是成片，是前期。
副句：世界观概念图 / 角色设定图 / 分镜氛围图 / 风格探索图。
做成高端动画工作室的前期开发板，包含角色、场景、氛围和风格测试。
```

**这页体现的能力**  
前期开发语境、板式拼贴、行业贴合。

---

## P21｜它让前期“说不清”变成“先给我看”

![P21](./visual-assets/slide21-show-me.png)

**页面解说**  
这页强调的是“从语言到视觉草案”的转化能力，而不是单张图本身。

**生成提示词（整理版）**
```text
动画前期沟通页。
标题：它让前期‘说不清’变成‘先给我看’。
副句：模糊创意更快变成可讨论的视觉草案。
左边是世界观/角色文字设定，右边是对应概念图板。
```

**这页体现的能力**  
模糊概念具象化、文转图能力、创意沟通。

---

## P22｜展厅项目：它擅长把抽象空间先画出来

![P22](./visual-assets/slide22-exhibition.png)

**页面解说**  
这页的价值在于让展厅项目中的“空间感觉”在非常早期就能被讨论。

**生成提示词（整理版）**
```text
展厅数字内容页。
标题：展厅项目：它擅长把抽象空间先画出来。
副句：展陈氛围图 / 展项概念图 / 屏幕内容草图 / 导视样机。
展示沉浸式展厅空间、大屏、交互终端、导视系统等组合。
```

**这页体现的能力**  
空间感、沉浸感、展陈设计语境。

---

## P23｜宣传片：它不一定替你拍，但会替你提案

![P23](./visual-assets/slide23-corporate-film.png)

**页面解说**  
宣传片最值钱的往往不是成片前的那几周，而是提案前的那几天。

**生成提示词（整理版）**
```text
企业宣传片页。
标题：宣传片：它不一定替你拍，但会替你提案。
副句：概念海报 / 镜头气质图 / 关键画面预演 / 提案方向板。
包含工业场景、实验室、城市航拍、工程师形象和品牌收束画面。
```

**这页体现的能力**  
品牌片气质、提案可视化、镜头预演。

---

## P24｜文博科普：这可能是它最有想象力的赛道之一

![P24](./visual-assets/slide24-museum-science.png)

**页面解说**  
这页强调的不是文物有多好看，而是知识能不能“被讲明白”。

**生成提示词（整理版）**
```text
文博科普页。
标题：文博科普：这可能是它最有想象力的赛道之一。
副句：历史场景复原 / 人物信息图 / 文物解说图 / 知识结构图。
组合历史复原、人物信息图、文物结构图和知识时间线。
```

**这页体现的能力**  
知识可视化、信息组织、科普表达。

---

## P25｜它最先替我们省下来的，不是人，是反复沟通

![P25](./visual-assets/slide25-save-communication.png)

**页面解说**  
把“提效”讲成“省沟通”，会更贴近内容公司真实体感。

**生成提示词（整理版）**
```text
业务价值页。
标题：它最先替我们省下来的，不是人，是反复沟通。
副句：更快出方向 / 更快达成共识 / 更快把文案变成视觉。
展示从文字方案到视觉提案、到客户对齐、到方向确认的链路。
```

**这页体现的能力**  
沟通成本可视化、业务翻译、提案流程。

---

## P26｜别神化，它先改的是前期，不是一键包办全流程

![P26](./visual-assets/slide26-boundaries.png)

**页面解说**  
这一页让整套 PPT 不会显得“纯吹”，而是更像一个负责任的行业判断。

**生成提示词（整理版）**
```text
边界页。
标题：别神化，它先改的是前期，不是一键包办全流程。
副句：更像前期核武器，不是后期万能药。
左边放 AI 更适合介入的工作，右边放仍依赖成熟团队的后期链路。
```

**这页体现的能力**  
边界感、诚实判断、双栏信息组织。

---

## P27｜章节页：案例与玩法

![P27](./visual-assets/slide27-ch4.png)

**页面解说**  
案例段落不是看热闹，而是把能力“拍在桌上”。

**生成提示词（整理版）**
```text
Chapter 04 章节过渡页。
标题：案例与玩法。
副句：真正暴露模型实力的，不是炫技图，而是任务图。
背景像一个被策展过的 AI 应用画廊。
```

**这页体现的能力**  
策展感、案例预热、章节转场。

---

## P28｜接下来不看参数，看玩法

![P28](./visual-assets/slide28-cases-intro.png)

**页面解说**  
这是案例总引子页，让读者先看到“玩法矩阵”，再逐页展开。

**生成提示词（整理版）**
```text
案例总引子页。
标题：接下来不看参数，看玩法。
副句：真正暴露模型实力的，不是炫技图，而是任务图。
拼贴 6 个代表玩法：人物信息图、历史人物社媒、老照片、展厅信息图、提案图、商业海报。
```

**这页体现的能力**  
案例总览、画廊编排、主题索引。

---

## P29｜一张图，不只画人，还把人讲明白

![P29](./visual-assets/slide29-cultural-figure.png)

**页面解说**  
文博人物信息图展示的不是“人物画像能力”，而是“人物叙事能力”。

**生成提示词（整理版）**
```text
文博人物信息图页。
标题：一张图，不只画人，还把人讲明白。
副句：文博人物信息图。
主图是一位历史人物的信息图，包含肖像、时间线、身份标签、成就、知识注解。
侧边标签：文字准确 / 结构清晰 / 知识可视化。
```

**这页体现的能力**  
文字组织、知识表达、图文并重。

---

## P30｜表面是梗，底层是理解力

![P30](./visual-assets/slide30-historical-social.png)

**页面解说**  
历史人物发社交媒体不是搞笑页，而是理解力展示页。

**生成提示词（整理版）**
```text
历史人物社交媒体页。
标题：表面是梗，底层是理解力。
副句：历史人物发社交媒体。
构造一个可信的中文社交平台界面，历史人物发动态，含头像、正文、评论、点赞等元素。
侧标：人物设定 / 时代反差 / 社媒语境 / 界面拟态。
```

**这页体现的能力**  
角色语境、文本风格、UI 拟态。

---

## P31｜复古感不是滤镜，是叙事

![P31](./visual-assets/slide31-vintage-photo.png)

**页面解说**  
“年代感”真正稀缺的不是颗粒，而是让人信。

**生成提示词（整理版）**
```text
九十年代老照片页。
标题：复古感不是滤镜，是叙事。
副句：九十年代老照片。
主图是一张可信的 90 年代中国纪实照片，并标注服饰、光线、胶片颗粒、街景标识等时代线索。
```

**这页体现的能力**  
时代感、材质感、生活化细节。

---

## P32｜信息图能力，正中展厅内容制作的命门

![P32](./visual-assets/slide32-exhibition-infographic.png)

**页面解说**  
展厅大屏不是“会动的 PPT”，而是可视化叙事介质。这页专门讲这件事。

**生成提示词（整理版）**
```text
展厅信息图页。
标题：信息图能力，正中展厅内容制作的命门。
副句：展厅信息图 / 屏幕内容图。
展示一张适合大屏阅读的历史/文博/知识主题信息图，强调时间线、地图、标注和信息层级。
```

**这页体现的能力**  
大屏可读性、结构组织、知识传播效率。

---

## P33｜方案先赢在“让客户看见”

![P33](./visual-assets/slide33-proposal-board.png)

**页面解说**  
企业宣传片提案图的本质，不是美图，而是说服力。

**生成提示词（整理版）**
```text
企业宣传片提案页。
标题：方案先赢在‘让客户看见’。
副句：企业宣传片提案图。
做成一块高端提案板，包含工业、实验室、工程师、品牌收束画面和关键镜头预演。
```

**这页体现的能力**  
提案表达、品牌感、镜头组织。

---

## P34｜以前最容易翻车的地方，现在最值得拿来秀

![P34](./visual-assets/slide34-packaging-menu.png)

**页面解说**  
菜单、包装、商品说明图是文字进图能力最残酷的考场之一。

**生成提示词（整理版）**
```text
商业可交付页。
标题：以前最容易翻车的地方，现在最值得拿来秀。
副句：菜单、包装、商品说明图。
做一组商业证据板：中文菜单、包装正反面、商品卖点说明图。
```

**这页体现的能力**  
商业物料、文字稳定、版式秩序。

---

## P35｜不是好看而已，是能卖货、能传达、能转化

![P35](./visual-assets/slide35-dense-ad.png)

**页面解说**  
高密度广告信息图是“图文混排 + 商业表达 + 卖点组织”的综合测试。

**生成提示词（整理版）**
```text
高密度广告信息图页。
标题：不是好看而已，是能卖货、能传达、能转化。
副句：高密度广告信息图。
做成产品海报，包含卖点拆解、材料/特性标注、比较信息和可读中文标签。
```

**这页体现的能力**  
信息密度控制、商业语气、转化导向。

---

## P36｜怎么比，才不会比成玄学

![P36](./visual-assets/slide36-compare.png)

**页面解说**  
如果比较只停留在“谁更好看”，那这套 PPT 的大部分结论都白讲了。

**生成提示词（整理版）**
```text
对比页。
标题：怎么比，才不会比成玄学。
副句：对我们真正有价值的，是交付能力，不是单张美图冠军。
六维比较：文字准确性 / 中文CJK表现 / 复杂Prompt理解 / 结构化表达 / 编辑一致性 / 可交付性。
```

**这页体现的能力**  
判断结构化、比较维度定义、结论化排版。

---

## P37｜对内容公司来说，最值钱的不是惊艳，是省沟通

![P37](./visual-assets/slide37-business-takeaway.png)

**页面解说**  
这是把全部技术判断翻译成业务判断的一页，也是这套 PPT 最像“给老板看”的一句话。

**生成提示词（整理版）**
```text
总结性业务价值页。
标题：对内容公司来说，最值钱的不是惊艳，是省沟通。
副句：提案效率 / 图文能力 / 知识表达 / 沟通成本。
使用四分区卡片展示四个真实价值维度。
```

**这页体现的能力**  
技术转业务、总结能力、价值抽象。

---

## P38｜章节页：风险与后果

![P38](./visual-assets/slide38-ch5.png)

**页面解说**  
风险章节不是附录，它是能力成熟后必然出现的另一面。

**生成提示词（整理版）**
```text
Chapter 05 章节页。
标题：风险与后果。
副句：当模型越来越像真的，内容行业也要重新学习辨别真实。
背景是被策展成证据墙的伪截图、伪公告、伪老照片，辅以少量红色标注。
```

**这页体现的能力**  
氛围转场、黑金体系中的风险预热。

---

## P39｜能力越强，造假越像

![P39](./visual-assets/slide39-risk.png)

**页面解说**  
这是整套 PPT 中最“警示录”的一页。它告诉读者：能力越成熟，真实性问题越尖锐。

**生成提示词（整理版）**
```text
风险页。
主标题：能力越强，造假越像。
副标题：当AI连截图感都学会了，互联网就更不适合只看图说话。
左侧三条风险：伪社交媒体截图 / 真假难辨的信息图 / 伪历史照片。
右侧是证据墙，图上用红色框和红色警示标记圈出风险点。
右下结论：有图≠真相时代，最稀缺的能力是：怀疑、验证、溯源。
```

**这页体现的能力**  
风险表达、真假边界、紧张感控制。

---

## P40｜GPT Image 2 凭啥登基？

![P40](./visual-assets/slide40-closing.png)

**页面解说**  
最后一页回到封面的“登基”隐喻，但不再只是气势，而是带着整套论证落锤。

**生成提示词（整理版）**
```text
结尾页。
标题：GPT Image 2 凭啥登基？
副句：字写对 / 题做对 / 图做成 / 改流程。
用更干净、更收束的“王座式”抽象结构，呼应封面，但更有最终裁决感。
```

**这页体现的能力**  
首尾呼应、结论压缩、品牌化收束。

---

## 最后的结论

如果只看图片，读者会觉得这是一本风格很强的 AI 视觉册。

如果把提示词一起放进来，读者会意识到这本书真正想讲的是：

1. 这些画面不是随机灵感，而是任务驱动生成
2. GPT Image 2 不是只会“画好看图”，而是在处理复杂约束
3. 它对内容行业最大的意义，是开始进入真实工作流
4. 当模型越来越会写字、越来越会做题、越来越会拟真，视觉生产与真实性判断都会一起被改写

所以这本《GPT Image 2 黑皮书》真正想留下的一句话是：

> GPT Image 2 凭啥登基？  
> 凭它第一次像一个能上岗的视觉生产工具。

---

# 附录

## 完整版提示词中英对照

说明：

- 本附录收录 40 页定稿 PPT 对应的 **完整版原始英文提示词** 与 **中文对照版提示词**。
- 英文版尽量保留原始表达，中文版以忠实翻译和便于中文读者理解为目标。
- 这份附录适合作为方法留档、团队复用参考和 Prompt 写法研究材料。

---

## P1 封面

### 英文版
```text
Create a polished 16:9 Chinese PowerPoint slide mockup in a premium 'royal tech editorial' style. Dark charcoal black background (#0E0F12), cold white typography, restrained imperial gold accents (#C9A85D), cinematic contrast, sharp editorial layout, high-end magazine cover feeling, not flashy cyberpunk. This is the COVER SLIDE for a technical talk about an AI image model. Main Chinese title must be large and legible: “生图模型新王，GPT Image 2 凭啥登基？” Subtitle smaller: “当AI终于把字写对，把题做对”. Visual composition: a dramatic central throne-like abstract structure made from layered screens, image panels, poster fragments, UI fragments, infographics, and exhibition digital content, symbolizing a new king of image generation. Around it, subtle collage elements showing poster design, infographic, social media UI, and museum/science visualization. Strong hierarchy, lots of negative space, elegant thin gold divider lines, realistic presentation slide design, presentation-ready, sophisticated, no watermarks.
```

### 中文对照
```text
创建一张精致的 16:9 中文 PowerPoint 幻灯片样机，采用高级的“王座科技报刊风”。背景为深炭黑色（#0E0F12），文字为冷白色，点缀克制的帝王金（#C9A85D），具有电影感对比、锋利的编辑式版面和高端杂志封面气质，不要做成浮夸的赛博朋克风。这一页是关于 AI 图像模型技术分享的封面页。主标题必须大而清晰可读：“生图模型新王，GPT Image 2 凭啥登基？”。副标题较小：“当AI终于把字写对，把题做对”。视觉构图上，中央是一座戏剧化的“王座式”抽象结构，由层叠屏幕、图像面板、海报碎片、UI 碎片、信息图和展厅数字内容组成，象征图像生成领域的新王者。周围点缀一些细微拼贴元素，包括海报设计、信息图、社交媒体 UI 和博物馆/科普可视化内容。层级清晰，留白充足，使用优雅的细金线分隔，整体要像真实可用的演示幻灯片，成熟、高级、可直接用于演示，不要水印。
```

---

## P2 目录

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint slide mockup in the same consistent 'royal tech editorial' style: charcoal black background (#0E0F12), cold white typography, imperial gold accents (#C9A85D), thin gold divider lines, elegant editorial layout, sophisticated and presentation-ready. This is the TABLE OF CONTENTS slide. Title large in white: “目录”. Four large numbered editorial cards arranged elegantly with gold numbers and white Chinese section titles: “01 为什么它值得讲”, “02 它到底强在哪”, “03 它对我们行业意味着什么”, “04 风险、案例与后果”. Add subtle background texture of layered AI-generated visual fragments, poster/UI/infographic/exhibition content, but keep the page clean and structured. The style should feel like a high-end magazine contents page for a tech-industry commentary presentation, no watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 幻灯片样机，延续统一的“王座科技报刊风”：炭黑背景（#0E0F12）、冷白文字、帝王金点缀（#C9A85D）、细金色分隔线、优雅的编辑式排版，整体成熟、可直接用于演示。这一页是目录页。主标题用白色大字：“目录”。页面中优雅排列四张大号编号卡片，编号为金色，中文章节标题为白色：“01 为什么它值得讲”、“02 它到底强在哪”、“03 它对我们行业意味着什么”、“04 风险、案例与后果”。背景可以加入轻微的 AI 生成视觉碎片纹理，比如海报、UI、信息图、展厅内容，但页面整体必须保持干净、清晰、结构化。风格应像一场科技行业评论型演示的高端杂志目录页，不要水印。
```

---

## P3 Chapter 01

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint chapter divider slide in a consistent 'royal tech editorial' style: charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, cinematic but restrained. This is CHAPTER 01 divider. Main Chinese title huge and elegant: “为什么它值得讲”. Small English label optional: “Chapter 01”. Supporting line in gold: “不是又一个会画图的模型，而是一个开始影响交付逻辑的模型”. Visual composition: abstract dark editorial background with fragments of posters, UI, infographics, and exhibition content fading into darkness, with a subtle sense of a rising regime or turning point. Minimal text, lots of negative space, high-end presentation divider page, no watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 章节过渡页，采用统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金色分隔线，具有电影感但保持克制。这是 CHAPTER 01 章节页。主标题要巨大且优雅：“为什么它值得讲”。可选添加小号英文标签：“Chapter 01”。金色辅助句为：“不是又一个会画图的模型，而是一个开始影响交付逻辑的模型”。视觉构图上，背景是抽象的深色编辑式画面，包含逐渐隐入黑暗的海报、UI、信息图和展厅内容碎片，带有一种“新秩序升起”或“拐点将至”的微妙感觉。文字保持极简，留白充足，整体像一页高端演示文稿的章节页，不要水印。
```

---

## P4 先给答案

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint slide mockup in a consistent 'royal tech editorial' style for a technical presentation deck. Core visual system: charcoal black background (#0E0F12), cold white typography, imperial gold accents (#C9A85D), thin gold divider lines, elegant editorial layout, high-end magazine feeling, presentation-ready. This slide is a core argument page. Main title large in white: “先给答案”. Highlight statement in larger gold-white typography: “GPT Image 2 最大的优势，不是更会画，而是文字准确性 + 语义理解力”. Supporting minimal line in smaller text: “它开始更像一个能交付任务的视觉生产工具”. Visual composition: sophisticated conceptual background combining readable text fragments, structured infographic layers, poster layout elements, and subtle AI image panels, suggesting intelligence and structure over pure beauty. Lots of negative space, no watermarks.
```

### 中文对照
```text
为一套技术分享演示文稿创建一张高级的 16:9 中文 PowerPoint 幻灯片样机，采用统一的“王座科技报刊风”。核心视觉系统：炭黑背景（#0E0F12）、冷白文字、帝王金点缀（#C9A85D）、细金色分隔线、优雅的编辑式版面、高端杂志质感，可直接用于演示。这一页是核心论点页。主标题使用大号白字：“先给答案”。重点论断使用更大的金白组合字体：“GPT Image 2 最大的优势，不是更会画，而是文字准确性 + 语义理解力”。辅助说明小字为：“它开始更像一个能交付任务的视觉生产工具”。背景应是一个精致的概念性画面，融合可读文本碎片、结构化信息图层、海报版式元素和细微的 AI 图像面板，传达“结构与理解力胜过纯粹的美感”。留白充足，不要水印。
```

---

## P5 老模型最爱翻车的地方

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in the same consistent 'royal tech editorial' style: charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This slide is about the old problems of image generation models. Main title: “老模型最爱翻车的地方”. Four concise gold-white problem labels: “字写不对”, “结构混乱”, “复杂需求听不懂”, “好看但不能用”. Visual composition: a four-panel evidence wall showing common failures in older AI image generation: garbled Chinese poster text, broken infographic labels, chaotic UI mockup with unreadable buttons, and a stylish but impractical visual with no clear hierarchy. The page should feel like a sharp diagnostic board, sophisticated, high-contrast, visually painful but premium. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金线分隔、优雅编辑式版面，可直接用于演示。这一页讨论的是旧一代图像生成模型的问题。主标题：“老模型最爱翻车的地方”。页面中放置四个简洁的金白色问题标签：“字写不对”、“结构混乱”、“复杂需求听不懂”、“好看但不能用”。视觉构图为一面四宫格证据墙，展示旧式 AI 生图常见失败案例：乱码中文海报、损坏的信息图标注、按钮无法辨认的混乱 UI 样机，以及一张虽然时髦但没有清晰层级、实际上不可用的视觉图。页面整体要像一块锋利的诊断板，高对比、带一点“看着就疼”的感觉，但仍然保持高级感，不要水印。
```

---

## P6 错字不是瑕疵，是判死刑

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in the same consistent 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, high-end editorial layout. This slide explains the hard boundary of traditional failure points as business critical. Main title: “错字不是瑕疵，是判死刑”. Subtitle in gold: “海报错字不能发 / 信息图标错不能用 / UI文案乱了不能讲”. Visual composition: three large vertical business examples side by side: a promotional poster, an infographic, and a UI screen. Each has a highlighted wrong area with subtle red annotation marks and elegant gold labels showing why that error breaks usability or credibility. The overall page should feel sharp, judicial, and decisive, like a verdict page. Presentation-ready, no watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，延续统一的“王座科技报刊风”。背景为炭黑色，文字为冷白色，帝王金点缀，使用细金色分隔线和高端编辑式版面。这一页用于解释为什么某些传统失败点其实是业务上的硬边界。主标题：“错字不是瑕疵，是判死刑”。金色副标题：“海报错字不能发 / 信息图标错不能用 / UI文案乱了不能讲”。视觉构图为三张大型竖向业务场景图并排：一张宣传海报、一张信息图、一张 UI 界面。每张图里都要用少量红色标注线圈出错误位置，并配优雅的金色标签说明为什么这个错误会直接破坏可用性或公信力。整体页面要像一页“裁决书”，锋利、果断、带判决感，可直接用于演示，不要水印。
```

---

## P7 它解决的不是小毛病，是行业顽疾

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in the same consistent 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This slide explains what GPT Image 2 changed. Main title: “它解决的不是小毛病，是行业顽疾”. Subtitle in gold: “字能写对 / 结构能理顺 / 复杂要求能听懂”. Visual composition: a refined transformation layout showing three before-vs-after comparisons: garbled text to readable text-rich design, chaotic composition to structured layout, vague prompt interpretation to coherent multi-constraint output. The page should feel like a decisive diagnosis-to-cure argument. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金色分隔线、优雅的编辑式版面，可直接用于演示。这一页用于解释 GPT Image 2 究竟改变了什么。主标题：“它解决的不是小毛病，是行业顽疾”。金色副标题：“字能写对 / 结构能理顺 / 复杂要求能听懂”。视觉构图应是一组精致的转化式布局，展示三组前后对照：从乱码文字到可读且图文丰富的设计、从混乱构图到结构化版式、从对 prompt 的含糊理解到多约束条件下的连贯输出。页面整体要像一页从诊断走向治疗的有力论证，不要水印。
```

---

## P8 它不是只会文生图

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in the same consistent 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, presentation-ready. This slide is about the model identity and positioning. Main title: “它不是只会文生图”. Subtitle in gold: “生成 + 编辑 + 图文混排 + 复杂任务理解”. Visual composition: a clean capability map with four elegant quadrants or panels, each visually represented: image generation, image editing, text-rich design layout, and complex task understanding. Use sophisticated visual symbols like poster layout, image mask editing, UI/text overlays, infographic structure, but avoid cheap icons. The page should feel like a strategic capability map for a serious production tool. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金色分隔线，可直接用于演示。这一页用于说明模型的身份与定位。主标题：“它不是只会文生图”。金色副标题：“生成 + 编辑 + 图文混排 + 复杂任务理解”。视觉构图是一张干净的能力地图，由四个优雅的象限或面板构成，分别对应：图像生成、图像编辑、富文本设计版式、复杂任务理解。可以使用高级的视觉符号，例如海报版式、图像遮罩编辑、UI/文字叠加、信息图结构，但要避免廉价图标。整体要像一个严肃生产工具的战略能力地图，不要水印。
```

---

## P9 从猜你想要什么，到理解你要交付什么

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This slide is about the true generational shift. Main title: “从猜你想要什么，到理解你要交付什么”. Subtitle in gold: “氛围图 → 任务图”. Visual composition: a clean left-right conceptual contrast. Left side shows an atmospheric but vague art poster. Right side shows a structured task-oriented design with readable Chinese title, visual hierarchy, and clear communicative purpose. The page should make the shift from vibe to deliverable visually obvious. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金色分隔线、优雅的编辑式版面，可直接用于演示。这一页讨论真正的代际变化。主标题：“从猜你想要什么，到理解你要交付什么”。金色副标题：“氛围图 → 任务图”。视觉构图为一组干净的左右概念对照：左侧是一张有氛围但含糊的艺术海报，右侧是一张结构化、任务导向、带可读中文标题、层级清晰且有明确传播目的的设计图。页面要让“从氛围感走向交付感”的转变在视觉上非常明显，不要水印。
```

---

## P10 Chapter 02

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint chapter divider slide in a consistent 'royal tech editorial' style: charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, cinematic, elegant, high-end. This is CHAPTER 02 divider. Main Chinese title huge and bold: “它到底强在哪”. Small English label optional: “Chapter 02”. Supporting line in gold: “不是单点炫技，而是文字、理解与交付能力同时抬升”. Visual composition: dark editorial background featuring layered examples of posters with readable Chinese text, UI panels, infographics, menus, and structured visual layouts floating in space, suggesting capability and precision. Keep lots of negative space and a premium magazine-divider feel, no watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 章节过渡页，采用统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金色分隔线，具有电影感、优雅且高端。这是 CHAPTER 02 章节页。主标题要巨大而有力量：“它到底强在哪”。可选小号英文标签：“Chapter 02”。金色辅助句为：“不是单点炫技，而是文字、理解与交付能力同时抬升”。视觉构图采用深色编辑式背景，漂浮着带可读中文文字的海报、UI 面板、信息图、菜单和结构化视觉布局，暗示“能力”和“精确性”。保留大量留白，整体像高端杂志式的章节页，不要水印。
```

---

## P11 文字终于不是抽奖了

### 英文版
```text
Create a 16:9 Chinese PowerPoint slide mockup in the same consistent 'royal tech editorial' style: charcoal black background, cold white typography, imperial gold accents, sharp editorial layout, refined presentation design. This is a CONTENT SLIDE about GPT Image 2's text rendering advantage. Main Chinese headline large and clear: “文字终于不是抽奖了”. Subheadline: “图里的字，第一次开始值得认真看”. Layout: left side contains a clean editorial statement area with 3 concise Chinese bullets: “标题更像标题”, “按钮更像按钮”, “中英混排更稳”. Right side shows a premium evidence wall of generated design examples: a poster with crisp Chinese title, a cafe menu board with readable Chinese items and prices, a mobile UI screen with readable buttons and labels, a product infographic with readable annotations. Make the examples look like real AI-generated commercial assets, not generic stock images. Thin gold divider lines, elegant labeling, convincing Chinese text rendering, high-end magazine-tech presentation aesthetic, presentation-ready.
```

### 中文对照
```text
创建一张 16:9 中文 PowerPoint 幻灯片样机，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、锋利的编辑式版面、精致的演示设计。这是一页关于 GPT Image 2 文字渲染优势的内容页。主标题必须大而清晰：“文字终于不是抽奖了”。副标题：“图里的字，第一次开始值得认真看”。版式上，左侧是简洁的编辑式论点区，放 3 条中文短句：“标题更像标题”、“按钮更像按钮”、“中英混排更稳”。右侧是一面高级证据墙，展示多个生成设计案例：带清晰中文标题的海报、可读的咖啡菜单与价格、按钮和标签可读的手机 UI 界面、标注清楚的产品信息图。要让这些案例看起来像真实的 AI 商业物料，而不是普通素材图。使用细金线分隔、优雅标签和可信的中文文字呈现，整体像高端科技杂志风演示页，可直接用于演示。
```

---

## P12 它开始会读题了

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in a consistent 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, high-end magazine-tech presentation. This slide is about semantic understanding. Main title: “它开始会读题了”. Subtitle in gold: “强的不只是出图，而是理解复杂任务”. Layout: left side shows a clean breakdown of a complex prompt into labeled requirements in Chinese, such as “中文主标题”, “英文副标题”, “品牌色”, “三栏结构”, “底部CTA”, “科技感”. Right side shows a premium resulting design mockup that successfully integrates all those constraints into a coherent poster or infographic. Visual language should emphasize structured reasoning, hierarchy, and task understanding. Presentation-ready, no watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，采用统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金线分隔、优雅编辑式版面，带高端科技杂志感。这一页讨论的是语义理解能力。主标题：“它开始会读题了”。金色副标题：“强的不只是出图，而是理解复杂任务”。版式上，左侧展示一段复杂 prompt 被拆解成多个中文要求标签，例如“中文主标题”、“英文副标题”、“品牌色”、“三栏结构”、“底部CTA”、“科技感”。右侧展示一张高级的结果页海报或信息图，把这些约束成功整合为一个连贯设计。视觉语言应强调结构化推理、层级关系和任务理解，可直接用于演示，不要水印。
```

---

## P13 不是识别词，是理解关系

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This slide is about relation understanding in design tasks. Main title: “不是识别词，是理解关系”. Subtitle in gold: “主标题 / 副标题 / CTA / 图注 / 视觉焦点”. Visual composition: a sophisticated poster or infographic on the right, with elegant gold annotation lines pointing out hierarchy relationships: main title, supporting info, call-to-action area, image focal point, and structure. Left side contains a minimal editorial explanation block. The page should feel analytical and intelligent, like a design teardown proving semantic understanding. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，延续“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金线分隔、优雅编辑式版面，可直接用于演示。这一页讨论设计任务中的“关系理解”。主标题：“不是识别词，是理解关系”。金色副标题：“主标题 / 副标题 / CTA / 图注 / 视觉焦点”。视觉构图上，右侧是一张精致的海报或信息图，用优雅的金色标注线指出层级关系：主标题、辅助信息、行动按钮区域、图像焦点和整体结构。左侧保留简洁的编辑式说明文字。整页要显得理性、聪明，像一页设计拆解分析，证明语义理解能力，不要水印。
```

---

## P14 复杂需求终于不再像拆盲盒

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This slide is about multi-constraint prompting. Main title: “复杂需求终于不再像拆盲盒”. Subtitle in gold: “多约束任务，第一次更像下需求单”. Visual composition: left side shows a compact stack of labeled prompt constraints in Chinese tags: “中文主标题”, “英文副标题”, “品牌红”, “三栏结构”, “底部CTA”, “信息图层级”, “科技感”. Right side shows a coherent resulting visual that integrates these constraints elegantly. Add thin gold arrows or brackets to show the prompt-to-result logic. Sophisticated and task-focused, no watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，延续“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金色分隔线、优雅编辑式版面，可直接用于演示。这一页讨论多约束 Prompt 能力。主标题：“复杂需求终于不再像拆盲盒”。金色副标题：“多约束任务，第一次更像下需求单”。视觉构图上，左侧是一组紧凑堆叠的中文约束标签，例如“中文主标题”、“英文副标题”、“品牌红”、“三栏结构”、“底部CTA”、“信息图层级”、“科技感”。右侧是一张把这些条件优雅整合起来的连贯成图。可以加入细金色箭头或括号，建立从 Prompt 到结果的逻辑关系。整体要高级、聚焦任务、不水印。
```

---

## P15 这不是体验升级，是工作流升级

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This slide is about technical significance and workflow change. Main title: “这不是体验升级，是工作流升级”. Subtitle in gold: “Prompt门槛下降 / 首稿命中率提升 / 返工率下降”. Visual composition: a sleek editorial workflow comparison showing traditional pipeline versus GPT Image 2-enhanced pipeline, with fewer loops and faster convergence. Use elegant arrows, cards, and visual markers rather than corporate chart clichés. Include subtle references to poster design, storyboard drafts, and information layouts. The page should feel strategic and operational. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，延续“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金线分隔、优雅编辑式版面，可直接用于演示。这一页讨论技术意义和工作流变化。主标题：“这不是体验升级，是工作流升级”。金色副标题：“Prompt门槛下降 / 首稿命中率提升 / 返工率下降”。视觉构图应是一张流畅的编辑式工作流对照图，展示传统流程与 GPT Image 2 增强后的流程之间的差异：循环更少、收敛更快。使用优雅的箭头、卡片和标记，而不要做成普通企业图表。可轻微融入海报设计、分镜草稿和信息版式的参考元素。整体要有战略感和操作感，不要水印。
```

---

## P16 好看的图很多，能上岗的图很少

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in a consistent 'royal tech editorial' style: charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This slide is about moving from demo to production. Main title: “好看的图很多，能上岗的图很少”. Subtitle in gold: “朋友圈图 ≠ 官号图”. Layout: split-screen comparison. Left side shows a visually impressive but impractical AI-generated poster with garbled or weak information hierarchy labeled “Demo感”. Right side shows a polished, structured, commercially usable design with readable Chinese title, clear CTA, logical hierarchy, and production readiness labeled “Production感”. Add subtle editorial annotations in gold. Sophisticated, sharp, no watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金色分隔线、优雅编辑式版面，可直接用于演示。这一页讨论从 Demo 到 Production 的转变。主标题：“好看的图很多，能上岗的图很少”。金色副标题：“朋友圈图 ≠ 官号图”。版式为左右分屏对照。左侧是一张视觉上很惊艳但不实用的 AI 海报，文字乱码或信息层级很弱，并标注为“Demo感”。右侧是一张抛光完成、结构清晰、适合商业使用的设计图，拥有可读的中文标题、清晰 CTA、合理层级和成品感，并标注为“Production感”。可加入少量金色编辑式注释。整体要高级、锋利，不要水印。
```

---

## P17 Chapter 03

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint chapter divider slide in a consistent 'royal tech editorial' style: charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, sophisticated and cinematic. This is CHAPTER 03 divider. Main Chinese title huge and legible: “它对我们行业意味着什么”. Small English label optional: “Chapter 03”. Supporting line in gold: “影视动画、展厅数字内容、企业宣传片、文博科普，都将先从前期开始被改写”. Visual composition: dark editorial background with layered imagery of film storyboard frames, immersive exhibition spaces, corporate film moodboards, museum/science educational visuals, digital screens and concept art. It should feel highly relevant to a creative content company. Lots of negative space, luxurious but restrained, presentation-ready, no watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 章节过渡页，采用统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金线分隔，整体成熟且带电影感。这是 CHAPTER 03 章节页。主标题要巨大、清晰可读：“它对我们行业意味着什么”。可选小号英文标签：“Chapter 03”。金色辅助句为：“影视动画、展厅数字内容、企业宣传片、文博科普，都将先从前期开始被改写”。视觉构图使用深色编辑式背景，叠加影视分镜、沉浸式展厅空间、企业宣传片 moodboard、文博/科普视觉和数字屏幕、概念图等图像元素。整体必须让创意内容公司的人一眼感觉“这和我有关”。保留大量留白，奢而不浮，不要水印。
```

---

## P18 它对我们行业，不只是提效

### 英文版
```text
Create a 16:9 Chinese PowerPoint slide mockup in the same consistent 'royal tech editorial' style: charcoal black background, cold white typography, imperial gold accents, subtle luxury, not flashy. This is an INDUSTRY APPLICATION SLIDE about digital exhibition content and museum/science communication. Main headline in Chinese: “它对我们行业，不只是提效”. Subheadline: “而是在改写前期创意与视觉沟通流程”. Layout: left side has concise Chinese bullets in elegant editorial style: “展陈氛围图”, “展项概念图”, “屏幕内容草图”, “文博知识可视化”. Right side features a sophisticated visual montage of an immersive museum exhibition hall concept: large digital wall screens, dinosaur skeleton science exhibit, ancient artifact visualization, timeline infographic screen, interactive kiosk UI, and a concept proposal board for an exhibition film. Make it feel relevant to a company doing exhibition digital content, corporate films, museum/science educational films. Clean hierarchy, premium presentation design, thin gold rules, realistic slide mockup, presentation-ready.
```

### 中文对照
```text
创建一张 16:9 中文 PowerPoint 幻灯片样机，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、克制奢华但不浮夸。这是一页关于数字展厅内容和文博/科普传播的行业应用页。中文主标题：“它对我们行业，不只是提效”。副标题：“而是在改写前期创意与视觉沟通流程”。版式上，左侧是优雅编辑式中文短句列表：“展陈氛围图”、“展项概念图”、“屏幕内容草图”、“文博知识可视化”。右侧是一组高级视觉拼贴：沉浸式博物馆展厅概念、大型数字墙屏、恐龙骨架科普展项、古代文物可视化、时间线信息图屏幕、交互终端 UI，以及一块展览影片的提案板。整体要让人感觉这和做展厅数字内容、企业影片、文博科普影片的公司直接相关，层级清晰、版面高级、细金线分隔、真实可用，不要水印。
```

---

## P19 这不是离我们很远的技术，它已经贴脸开大了

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in the same consistent 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This slide is the industry bridge page. Main title: “这不是离我们很远的技术，它已经贴脸开大了”. Subtitle in gold: “影视动画 / 展厅数字内容 / 企业宣传片 / 文博科普影片”. Visual composition: a sophisticated four-part visual collage showing storyboard frames for film animation, immersive exhibition digital screens, a corporate film moodboard with industrial/city visuals, and museum/science educational infographic content. The layout should feel like a strong bridge from model capability to company business scenarios. Premium, cinematic, no watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金色分隔线、优雅编辑式版面，可直接用于演示。这一页是行业桥接页。主标题：“这不是离我们很远的技术，它已经贴脸开大了”。金色副标题：“影视动画 / 展厅数字内容 / 企业宣传片 / 文博科普影片”。视觉构图为一张高级的四分区拼贴，分别展示影视分镜、沉浸式展厅数字屏、包含工业或城市视觉的企业宣传片 moodboard，以及文博/科普信息图内容。整页要像一座桥，把模型能力自然连接到内容公司的业务场景上，具有高级感和电影感，不要水印。
```

---

## P20 影视动画：它先改变的不是成片，是前期

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This slide is about the impact on film animation. Main title: “影视动画：它先改变的不是成片，是前期”. Subtitle in gold: “世界观概念图 / 角色设定图 / 分镜氛围图 / 风格探索图”. Visual composition: a refined pre-production development board for an animated film, showing storyboard frames, character concept sheets, environment mood paintings, cinematic scene sketches, and style exploration panels. It should feel like a real creative development wall inside a high-end animation studio. Sophisticated and relevant, no watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，采用统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金色分隔线、优雅编辑式版面，可直接用于演示。这一页讲的是它对影视动画的影响。主标题：“影视动画：它先改变的不是成片，是前期”。金色副标题：“世界观概念图 / 角色设定图 / 分镜氛围图 / 风格探索图”。视觉构图是一块精致的动画前期开发板，包含分镜画格、角色设定稿、环境氛围图、电影感场景草图和风格探索面板。它应当看起来像一个高端动画工作室内部真实存在的创意开发墙。整体要高级且与行业高度相关，不要水印。
```

---

## P21 它让前期“说不清”变成“先给我看”

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This slide is about a deeper impact on animation pre-production communication. Main title: “它让前期‘说不清’变成‘先给我看’”. Subtitle in gold: “模糊创意更快变成可讨论的视觉草案”. Visual composition: left side shows a compact block of text-style worldbuilding and character notes in Chinese; right side shows that text transformed into a compelling concept visual board with scene mood, character silhouette, prop style, and color script. The page should communicate clarity emerging from ambiguity, very relevant to film animation development. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，延续“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金色分隔线、优雅编辑式版面，可直接用于演示。这一页讨论动画前期沟通中更深一层的影响。主标题：“它让前期‘说不清’变成‘先给我看’”。金色副标题：“模糊创意更快变成可讨论的视觉草案”。视觉构图上，左侧是一小块中文世界观设定与角色说明文字，右侧是这些文字被转化成的概念视觉板，包括场景氛围、角色轮廓、道具风格和色彩脚本。整页要让人感受到“从模糊走向清晰”的过程，尤其贴近影视动画前期开发场景，不要水印。
```

---

## P22 展厅项目：它擅长把抽象空间先画出来

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This slide is about digital exhibition content. Main title: “展厅项目：它擅长把抽象空间先画出来”. Subtitle in gold: “展陈氛围图 / 展项概念图 / 屏幕内容草图 / 导视样机”. Visual composition: a sophisticated concept board for a museum/exhibition hall with immersive digital walls, spatial entrance visuals, interactive kiosks, exhibit graphics, timeline screen content, and wayfinding mockups. It should feel architectural, cinematic, and highly relevant to exhibition digital content production. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，采用统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金色分隔线、优雅编辑式版面，可直接用于演示。这一页讨论的是展厅数字内容。主标题：“展厅项目：它擅长把抽象空间先画出来”。金色副标题：“展陈氛围图 / 展项概念图 / 屏幕内容草图 / 导视样机”。视觉构图是一块高级的博物馆或展厅概念板，包含沉浸式数字墙、入口空间视觉、交互终端、展项图文、时间线屏幕内容以及导视系统样机。整页要既有建筑感又有电影感，并且高度贴近展厅数字内容制作场景，不要水印。
```

---

## P23 宣传片：它不一定替你拍，但会替你提案

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This slide is about corporate film pre-production. Main title: “宣传片：它不一定替你拍，但会替你提案”. Subtitle in gold: “概念海报 / 镜头气质图 / 关键画面预演 / 提案方向板”. Visual composition: a cinematic corporate film proposal board showing industrial facilities, laboratory scenes, aerial city imagery, hero worker or engineer portrait, brand slogan poster, key storyboard frames, and a moodboard suggesting premium corporate storytelling. The page should feel suitable for enterprise promo films and client presentations. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，采用统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金色分隔线、优雅编辑式版面，可直接用于演示。这一页讨论企业宣传片前期。主标题：“宣传片：它不一定替你拍，但会替你提案”。金色副标题：“概念海报 / 镜头气质图 / 关键画面预演 / 提案方向板”。视觉构图是一块具有电影感的企业宣传片提案板，展示工业设施、实验室场景、城市航拍、工程师或工人英雄形象、品牌口号海报、关键镜头分镜，以及暗示高端企业叙事风格的 moodboard。整页要非常适合企业宣传片与客户提案场景，不要水印。
```

---

## P24 文博科普：这可能是它最有想象力的赛道之一

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This slide is about museum and science educational film content. Main title: “文博科普：这可能是它最有想象力的赛道之一”. Subtitle in gold: “历史场景复原 / 人物信息图 / 文物解说图 / 知识结构图”. Visual composition: a rich educational visual board combining reconstructed historical scenes, a cultural figure infographic, an artifact explainer graphic, ancient architecture, timeline diagrams, and science/museum digital content aesthetics. The page should feel intelligent, knowledge-rich, and visually engaging, suitable for museum education and science communication. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，采用统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金色分隔线、优雅编辑式版面，可直接用于演示。这一页讨论文博与科普影片内容。主标题：“文博科普：这可能是它最有想象力的赛道之一”。金色副标题：“历史场景复原 / 人物信息图 / 文物解说图 / 知识结构图”。视觉构图是一块丰富的教育型视觉板，结合历史场景复原、文化人物信息图、文物讲解图、古代建筑、时间线图和博物馆/科普数字内容美学。整页要显得有智性、知识密度高、视觉吸引力强，非常适合文博教育和科学传播，不要水印。
```

---

## P25 它最先替我们省下来的，不是人，是反复沟通

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in a consistent 'royal tech editorial' style: charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This slide is about direct business value for a creative content company. Main title: “它最先替我们省下来的，不是人，是反复沟通”. Subtitle in gold: “更快出方向 / 更快达成共识 / 更快把文案变成视觉”. Visual composition: a sophisticated workflow comparison for a company doing film animation, digital exhibition content, corporate films, and museum/science educational films. Show a left-to-right chain from text proposal, concept board, visual draft, client review, to final aligned direction. Use icons or minimal editorial symbols sparingly. Include subtle visual references to storyboard frames, exhibition screens, corporate film moodboards, and museum educational graphics. The page should feel practical, strategic, and highly relevant to real project communication. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，采用统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金色分隔线、优雅编辑式版面，可直接用于演示。这一页讨论创意内容公司的直接业务价值。主标题：“它最先替我们省下来的，不是人，是反复沟通”。金色副标题：“更快出方向 / 更快达成共识 / 更快把文案变成视觉”。视觉构图是一张精致的工作流对照图，适用于做影视动画、数字展厅内容、企业影片、文博/科普教育影片的公司。用从左到右的链路展示：文字方案、概念板、视觉草稿、客户反馈、最终方向统一。图标或抽象符号要非常克制，可轻微融入分镜画格、展厅大屏、企业影片 moodboard 和博物馆教育图形。整页要体现真实项目沟通中的实践价值和战略价值，不要水印。
```

---

## P26 别神化，它先改的是前期，不是一键包办全流程

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint content slide mockup in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This slide is about boundaries. Main title: “别神化，它先改的是前期，不是一键包办全流程”. Subtitle in gold: “更像前期核武器，不是后期万能药”. Visual composition: a clear two-column contrast. Left side labeled “更适合AI介入” shows concept art, proposal visuals, information graphics, previsualization, moodboards. Right side labeled “仍依赖成熟团队” shows full animation pipeline, 3D production, compositing, long-form editing, asset management. The page should feel balanced, credible, and strategic rather than negative. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 内容页样机，采用统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金线分隔、优雅编辑式版面，可直接用于演示。这一页讨论边界。主标题：“别神化，它先改的是前期，不是一键包办全流程”。金色副标题：“更像前期核武器，不是后期万能药”。视觉构图是一组清晰的双栏对照。左边标注“更适合AI介入”，展示概念设计、提案图、信息图、预演图、moodboard 等；右边标注“仍依赖成熟团队”，展示完整动画流水线、三维制作、合成、长片剪辑、资产管理等。整页要显得平衡、可信、有战略判断，而不是唱衰，不要水印。
```

---

## P27 Chapter 04

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint chapter divider slide in a consistent 'royal tech editorial' style: charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, cinematic, elegant, high-end. This is CHAPTER 04 divider. Main Chinese title huge and elegant: “案例与玩法”. Small English label optional: “Chapter 04”. Supporting line in gold: “真正暴露模型实力的，不是炫技图，而是任务图”. Visual composition: dark editorial collage of representative AI-generated use cases: historical figure social media mockup, museum character infographic, 1990s vintage photo, exhibition infographic wall, commercial poster with readable Chinese text. Make it feel like an evidence gallery or curated showcase. Lots of negative space, premium presentation chapter page, no watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 章节过渡页，采用统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金色分隔线，具有电影感、优雅且高端。这是 CHAPTER 04 章节页。主标题要巨大且优雅：“案例与玩法”。可选添加小号英文标签：“Chapter 04”。金色辅助句为：“真正暴露模型实力的，不是炫技图，而是任务图”。视觉构图是一组深色编辑式拼贴，包含典型 AI 生成案例：历史人物社交媒体界面、博物馆人物信息图、90 年代老照片、展厅信息图墙、带可读中文标题的商业海报。整体要像一个被策展过的证据画廊或展示空间，保留大量留白，呈现高端章节页气质，不要水印。
```

---

## P28 接下来不看参数，看玩法

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint chapter-adjacent content slide in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, thin gold divider lines, elegant editorial layout, presentation-ready. This is the case intro slide. Main title: “接下来不看参数，看玩法”. Subtitle in gold: “真正暴露模型实力的，不是炫技图，而是任务图”. Visual composition: a curated evidence gallery of 6 representative AI-generated use cases arranged elegantly: cultural figure infographic, historical figure social media mockup, 1990s vintage photo, exhibition infographic wall, corporate film proposal image, commercial product information poster. Make it feel like a curated exhibition of evidence. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 紧邻章节的内容页，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、细金线分隔、优雅编辑式版面，可直接用于演示。这是案例总引子页。主标题：“接下来不看参数，看玩法”。金色副标题：“真正暴露模型实力的，不是炫技图，而是任务图”。视觉构图是一组被精心策展的证据画廊，优雅排列 6 个代表性 AI 生成用例：文化人物信息图、历史人物社交媒体样机、90 年代复古照片、展厅信息图墙、企业宣传片提案图、商业产品信息海报。整页要有“策展展览”的感觉，不要水印。
```

---

## P29 一张图，不只画人，还把人讲明白

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint case study slide in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, elegant editorial layout, thin gold lines, presentation-ready. Main title: “一张图，不只画人，还把人讲明白”. Subtitle in gold: “文博人物信息图”. Visual composition: a large museum-quality infographic about a historical Chinese figure, with elegant portrait, timeline, identity labels, achievements, cultural context, and readable Chinese annotations. Add 3 concise gold labels on the side: “文字准确”, “结构清晰”, “知识可视化”. The page should feel refined, scholarly, and highly suitable for museum/science communication. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 案例页，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、优雅编辑式版面、细金线分隔，可直接用于演示。主标题：“一张图，不只画人，还把人讲明白”。金色副标题：“文博人物信息图”。视觉构图是一张博物馆级别的人物信息图，主题是一位中国历史人物，画面中应包含优雅肖像、时间线、身份标签、主要成就、文化背景和可读的中文注释。侧边加入三条简洁的金色标签：“文字准确”、“结构清晰”、“知识可视化”。整页应显得精致、学术感强，非常适合文博/科普传播，不要水印。
```

---

## P30 表面是梗，底层是理解力

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint case study slide in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, elegant editorial layout, thin gold lines, presentation-ready. Main title: “表面是梗，底层是理解力”. Subtitle in gold: “历史人物发社交媒体”. Visual composition: a highly believable Chinese social media interface mockup featuring a famous historical figure posting an update, with profile photo, caption, comments, likes, and an attached image. The page should feel witty but premium, with side labels in gold noting: “人物设定”, “时代反差”, “社媒语境”, “界面拟态”. Keep the humor restrained and smart, suitable for a serious presentation. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 案例页，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、优雅编辑式版面、细金线分隔，可直接用于演示。主标题：“表面是梗，底层是理解力”。金色副标题：“历史人物发社交媒体”。视觉构图是一张高度可信的中文社交媒体界面样机，主角是一位著名历史人物正在发动态，画面中包含头像、正文、评论、点赞和附图。页面整体要幽默但高级，并在侧边用金色标签标注：“人物设定”、“时代反差”、“社媒语境”、“界面拟态”。幽默感要克制而聪明，适合出现在严肃演示里，不要水印。
```

---

## P31 复古感不是滤镜，是叙事

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint case study slide in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, elegant editorial layout, thin gold lines, presentation-ready. Main title: “复古感不是滤镜，是叙事”. Subtitle in gold: “九十年代老照片”. Visual composition: a cinematic and believable 1990s Chinese street or family-life photograph enlarged as the main image, with subtle side annotations identifying era cues like clothing, lighting, film grain, signage, bus style, and atmosphere. Add 3 concise gold labels: “年代细节”, “纪实气质”, “真实感营造”. The page should feel nostalgic, documentary-like, and intelligent, not gimmicky. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 案例页，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、优雅编辑式版面、细金线分隔，可直接用于演示。主标题：“复古感不是滤镜，是叙事”。金色副标题：“九十年代老照片”。视觉构图是一张具有电影感且可信的 1990 年代中国街头或家庭生活照片，作为主图放大展示，并在一侧用细微标注指出时代线索，例如服饰、光线、胶片颗粒、招牌、公交样式和环境氛围。再加入三条简洁金色标签：“年代细节”、“纪实气质”、“真实感营造”。整页应具有怀旧、纪录片式、带智性分析的气质，而不是廉价怀旧，不要水印。
```

---

## P32 信息图能力，正中展厅内容制作的命门

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint case study slide in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, elegant editorial layout, thin gold lines, presentation-ready. Main title: “信息图能力，正中展厅内容制作的命门”. Subtitle in gold: “展厅信息图 / 屏幕内容图”. Visual composition: a large exhibition screen design showing a museum or historical theme infographic with timeline, map, labeled artifacts, and structured information hierarchy. Add side labels in gold: “结构化表达”, “大屏可读性”, “知识传播效率”. The page should feel directly relevant to exhibition digital content production and suitable for a large screen environment. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 案例页，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、优雅编辑式版面、细金线分隔，可直接用于演示。主标题：“信息图能力，正中展厅内容制作的命门”。金色副标题：“展厅信息图 / 屏幕内容图”。视觉构图是一张大型展厅屏幕设计，内容是一张博物馆或历史主题信息图，包含时间线、地图、文物标注和结构化信息层级。侧边加入金色标签：“结构化表达”、“大屏可读性”、“知识传播效率”。整页必须直接对应展厅数字内容制作场景，并适合大屏环境阅读，不要水印。
```

---

## P33 方案先赢在“让客户看见”

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint case study slide in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, elegant editorial layout, thin gold lines, presentation-ready. Main title: “方案先赢在‘让客户看见’”. Subtitle in gold: “企业宣传片提案图”. Visual composition: a cinematic corporate film key visual proposal board with industrial factory scenes, clean laboratory environments, city aerials, engineers or workers, dramatic lighting, and a strong branded final frame. Add gold labels: “关键镜头预演”, “品牌气质先落图”, “提案说服力”. The page should feel like a serious client-facing pitch visual for an enterprise promo film. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 案例页，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、优雅编辑式版面、细金线分隔，可直接用于演示。主标题：“方案先赢在‘让客户看见’”。金色副标题：“企业宣传片提案图”。视觉构图是一块具有电影感的企业宣传片关键视觉提案板，包含工业工厂场景、洁净实验室环境、城市航拍、工程师或工人形象、戏剧化光影，以及强品牌感的收束画面。添加金色标签：“关键镜头预演”、“品牌气质先落图”、“提案说服力”。整页必须像一张严肃且面向客户的企业宣传片提案视觉，不要水印。
```

---

## P34 以前最容易翻车的地方，现在最值得拿来秀

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint case study slide in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, elegant editorial layout, thin gold lines, presentation-ready. Main title: “以前最容易翻车的地方，现在最值得拿来秀”. Subtitle in gold: “菜单、包装、商品说明图”. Visual composition: a curated commercial evidence board showing a cafe menu with readable Chinese text and prices, elegant packaging front/back, and a product benefits infographic with readable labels and icons. Add 3 gold labels: “文字进图”, “版式稳定”, “商业可交付”. Sophisticated and convincing, no watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 案例页，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、优雅编辑式版面、细金线分隔，可直接用于演示。主标题：“以前最容易翻车的地方，现在最值得拿来秀”。金色副标题：“菜单、包装、商品说明图”。视觉构图是一块商业证据板，包含可读中文菜单与价格、优雅的包装正反面，以及带可读标签与图标的产品卖点信息图。添加 3 条金色标签：“文字进图”、“版式稳定”、“商业可交付”。整体要高级、可信、具有商业成品感，不要水印。
```

---

## P35 不是好看而已，是能卖货、能传达、能转化

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint case study slide in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, elegant editorial layout, thin gold lines, presentation-ready. Main title: “不是好看而已，是能卖货、能传达、能转化”. Subtitle in gold: “高密度广告信息图”. Visual composition: a bold commercial information-rich poster for a premium product such as running shoes or high-end food, with structured callouts, material breakdowns, feature tags, comparison notes, and readable Chinese labels. Add side labels in gold: “卖点组织”, “图文关系”, “商业语气”. The page should feel dynamic, premium, and persuasive rather than merely decorative. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 案例页，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、优雅编辑式版面、细金线分隔，可直接用于演示。主标题：“不是好看而已，是能卖货、能传达、能转化”。金色副标题：“高密度广告信息图”。视觉构图是一张信息丰富的商业海报，主角是高端产品，比如跑鞋或高端食品，画面中包含结构化卖点标注、材质拆解、特征标签、比较信息和可读中文标签。侧边加入金色标签：“卖点组织”、“图文关系”、“商业语气”。整页要有动感、高级感和说服力，而不是只有装饰性，不要水印。
```

---

## P36 怎么比，才不会比成玄学

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint comparison slide in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, elegant editorial layout, thin gold lines, presentation-ready. Main title: “怎么比，才不会比成玄学”. Subtitle in gold: “对我们真正有价值的，是交付能力，不是单张美图冠军”. Visual composition: a sophisticated six-dimension comparison board comparing GPT Image 2 with 'Gemini Nano Banana 2' and '其他代表模型'. Six dimensions in Chinese: “文字准确性”, “中文/CJK表现”, “复杂Prompt理解”, “结构化表达”, “编辑一致性”, “可交付性”. Use elegant rating marks or short comparative phrases, not messy corporate charts. The page should feel analytical, decisive, and premium. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 对比页，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、优雅编辑式版面、细金线分隔，可直接用于演示。主标题：“怎么比，才不会比成玄学”。金色副标题：“对我们真正有价值的，是交付能力，不是单张美图冠军”。视觉构图是一张精致的六维比较板，对比 GPT Image 2、Gemini Nano Banana 2 和“其他代表模型”。六个中文维度为：“文字准确性”、“中文/CJK表现”、“复杂Prompt理解”、“结构化表达”、“编辑一致性”、“可交付性”。使用优雅的评分标记或简短结论语，不要做成混乱的企业图表。整页要有分析感、判断感和高级感，不要水印。
```

---

## P37 对内容公司来说，最值钱的不是惊艳，是省沟通

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint conclusion slide in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, elegant editorial layout, thin gold lines, presentation-ready. Main title: “对内容公司来说，最值钱的不是惊艳，是省沟通”. Subtitle in gold: “提案效率 / 图文能力 / 知识表达 / 沟通成本”. Visual composition: a strategic four-part card layout or editorial grid illustrating these four values with subtle imagery: proposal boards, text-rich visuals, museum/science diagrams, and team/client alignment workflow. The page should feel like a distilled industry takeaway, calm but strong. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 总结页，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、优雅编辑式版面、细金线分隔，可直接用于演示。主标题：“对内容公司来说，最值钱的不是惊艳，是省沟通”。金色副标题：“提案效率 / 图文能力 / 知识表达 / 沟通成本”。视觉构图是一组四分区卡片或编辑式网格，对应这四种价值，并用细微的图像元素来暗示：提案板、富文本视觉、文博/科普图解、团队与客户对齐流程。整页要有被提炼后的行业结论感，平静但有力量，不要水印。
```

---

## P38 Chapter 05

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint chapter divider slide for a risk section in a consistent 'royal tech editorial' deck style. Keep the overall deck black-and-gold: charcoal black background (#0E0F12), cold white typography, imperial gold accents (#C9A85D), thin gold divider lines, elegant editorial layout. Add warning red (#D84B45) only as subtle annotation marks and small warning indicators in the right-side visual evidence. This is CHAPTER 05 divider. Main Chinese title huge and sharp: “风险与后果”. Small English label optional: “Chapter 05”. Supporting line in gold: “当模型越来越像真的，内容行业也要重新学习辨别真实”. Visual composition: a dark evidence-gallery background with fake-looking social media screenshots, a misleading infographic, a fake historical photo, a fake official notice, all with restrained red callout boxes and warning markers. Keep lots of negative space, premium media-investigation atmosphere, consistent with the rest of the deck, presentation-ready, no watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 风险章节过渡页，延续统一的“王座科技报刊风”。整体仍保持黑金体系：炭黑背景（#0E0F12）、冷白文字、帝王金点缀（#C9A85D）、细金线分隔、优雅编辑式版面。警示红（#D84B45）只出现在右侧视觉证据中的少量标注和警示点上。这是 CHAPTER 05 章节页。主标题要巨大而锋利：“风险与后果”。可选小号英文标签：“Chapter 05”。金色辅助句为：“当模型越来越像真的，内容行业也要重新学习辨别真实”。视觉构图应是一面深色证据画廊背景，包含伪社交媒体截图、误导性信息图、伪历史照片、伪官方通知，并配少量克制的红色警示框。保留大量留白，整体像一页高级媒体调查专题章节页，与整套黑金风格保持一致，不要水印。
```

---

## P39 风险页最终定稿

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint slide mockup for a risk section in a consistent 'royal tech editorial' deck style. Core visual system remains black-and-gold: charcoal black background (#0E0F12), cold white typography, imperial gold accents (#C9A85D), thin gold divider lines, elegant editorial layout, sharp and high-end. Add warning red (#D84B45) only in the RIGHT-SIDE visual annotations: red callout boxes, red warning brackets, red highlight outlines on suspicious areas. Keep the whole slide unified and restrained. Main Chinese headline large and clear on the left in cold white: “能力越强，造假越像”. IMPORTANT: the subtitle directly under the headline should be in imperial gold, clearly distinguished from the main title: “当AI连截图感都学会了，互联网就更不适合只看图说话”. Left side also includes 3 concise Chinese bullets in white: “伪社交媒体截图”, “真假难辨的信息图”, “伪历史照片”. Right side: a premium evidence wall of realistic fake-looking artifacts, including a social media screenshot, a historical-looking photo, a fake official notice poster, and a misleading infographic, with visible red annotations on suspicious areas. Place the emphasized editorial sentence BELOW the right-side evidence wall, aligned with the right panel, as a slightly highlighted but elegant concluding line in gold/white mix: “有图≠真相时代，最稀缺的能力是：怀疑、验证、溯源”. It should feel like the takeaway after seeing the evidence, slightly more prominent than normal body text, but secondary to the main headline. Presentation-ready, no watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 风险内容页样机，延续统一的“王座科技报刊风”。核心视觉系统仍然保持黑金：炭黑背景（#0E0F12）、冷白文字、帝王金点缀（#C9A85D）、细金线分隔、优雅编辑式版面，整体锋利且高端。警示红（#D84B45）只出现在右侧视觉注释中：红色标注框、红色警示括号、可疑区域的红色描边。整页要统一、克制。左侧主标题使用大号冷白文字：“能力越强，造假越像”。重点要求：主标题下方的副标题必须使用帝王金，与主标题明确区分：“当AI连截图感都学会了，互联网就更不适合只看图说话”。左侧还要有 3 条白色中文短句：“伪社交媒体截图”、“真假难辨的信息图”、“伪历史照片”。右侧是一面高级证据墙，包含一个社交媒体截图、一张历史感照片、一张伪官方通知海报和一张误导性信息图，并在可疑区域上使用明显的红色注释。右侧证据墙下方再放一句略微强调但保持优雅的总结句，使用金白混合样式：“有图≠真相时代，最稀缺的能力是：怀疑、验证、溯源”。它应当像看完证据后的结论，层级略高于普通正文，但低于主标题。整页可直接用于演示，不要水印。
```

---

## P40 结尾页

### 英文版
```text
Create a premium 16:9 Chinese PowerPoint conclusion slide in the same 'royal tech editorial' style. Charcoal black background, cold white typography, imperial gold accents, elegant editorial layout, thin gold lines, presentation-ready. Main title: “GPT Image 2 凭啥登基？”. Subtitle in gold: “字写对 / 题做对 / 图做成 / 改流程”. Visual composition: a dramatic but restrained closing visual with a throne-like abstract structure built from poster panels, infographic fragments, UI cards, and exhibition screens, echoing the cover but cleaner and more conclusive. Use large keywords elegantly placed, lots of negative space, a sense of finality and authority. No watermarks.
```

### 中文对照
```text
创建一张高级的 16:9 中文 PowerPoint 结尾页，延续统一的“王座科技报刊风”：炭黑背景、冷白文字、帝王金点缀、优雅编辑式版面、细金线分隔，可直接用于演示。主标题：“GPT Image 2 凭啥登基？”。金色副标题：“字写对 / 题做对 / 图做成 / 改流程”。视觉构图是一张戏剧化但克制的收束型主视觉，中心是一座由海报面板、信息图碎片、UI 卡片和展厅屏幕组成的“王座式”抽象结构，呼应封面，但整体更干净、更有最终裁决感。使用优雅的大号关键词，留白充足，营造收官、权威和落锤的感觉，不要水印。
```

---

## 附录使用建议

正文建议继续保留“整理版提示词”，这样更适合阅读。  
这份中英对照附录则适合：

- 给中文读者直接参考
- 给团队成员复用写法
- 给希望研究 Prompt 结构的人深入查看
- 给 GitHub 仓库提供更完整的方法留档
