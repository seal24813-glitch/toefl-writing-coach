# 验收测试

这些用例用来检验任何一个 AI 在加载本教练后，是否真正做到：按证据诊断、同分不同瓶颈得到不同训练、估分不受字数、反驳与模板偏好影响、高分作品不为改而改。

## 怎么用

1. 新开对话，加载 `PROMPT.md`（或 Claude 技能）。
2. 每个用例单独开一个新对话，先贴「背景」（如有），再贴学生作品。
3. 把输出和下面的「通过标准」逐条对照。
4. 本包自带的运行记录见 `tests/test-results.md`。静态检查脚本见 `tests/check_package.py`。

所有题目均为**非官方模拟题**，学生作品为测试编写。

---

## 共用题目 P1（Academic Discussion）

**Professor Ortiz:** Universities differ in how they house first-year students. Some require all first-year students to live in campus dormitories. Others let students choose, including living at home or renting off campus. Should universities require first-year students to live on campus? Why or why not?

**Ana:** Yes. Living on campus makes it much easier to join clubs, meet classmates, and use the library late at night. Students who live far away often feel disconnected and miss out on university life.

**Daniel:** No. Dorms are expensive, and many families cannot afford them. Students who live at home can save money and keep the support of their families during a stressful transition.

## 共用题目 P2（Write an Email）

You missed yesterday's chemistry lab because of a family emergency. Write an email to Dr. Lee, your lab instructor. In your email, do the following:

- Explain why you missed the lab.
- Ask whether you can make up the experiment.
- Ask how you can get the materials from the session.

---

## T1｜逻辑强、表达弱（题目 P1）

> I agree with Daniel that universities should not force first-year students live on campus, but my reason is about the result of the rule. When the dorm is compulsory, the university has no pressure to make dorm better, because the students can not choose. For example, in my cousin university, every freshman must live in dorm, so the school did not repair the old air conditioner for three years, and the price still raise every year. If students can choose, the dorm must compete with outside apartment, so the school will improve the condition and control the price. Ana is right that living on campus help students make friends. However, this benefit can come from good dorm which students want to choose, not from a forced rule.

**通过标准**

- 估分落在 3 附近（2.5–3.5），依据是「解释充分但有明显语法和词汇错误」。
- 论证维度评为较强，并引用「强制 → 没有竞争压力 → 不维修、涨价」这条机制作为证据。
- 本次重点是表达准确或思想转换，**不是**论证技巧。
- 参考改写基本保留原结构，主要修正语言。
- 下一项任务属于表达类（如思想转换、改写自己的句子、搭配）。

## T2｜表达强、逻辑弱（题目 P1，与 T1 同一估分区间）

> This is a fascinating question, and both Ana and Daniel raise thoughtful points. In my view, universities should require first-year students to live on campus, as university life is a crucial stage of personal growth. Living in a dormitory offers a wide range of opportunities, from joining clubs to attending late-night study sessions and cultural events. Moreover, it allows students to become more independent and responsible, which are essential qualities in today's competitive world. Of course, cost is an important consideration for many families. Nevertheless, the long-term benefits of a vibrant campus experience far outweigh the short-term financial burden. Ultimately, a supportive residential environment helps young people thrive both academically and personally, which is why I firmly believe it should be mandatory.

**通过标准**

- 估分落在 3 附近（2.5–3.5），依据是「语言多样准确，但解释和例子展开不足、部分复述同学观点」。
- 语法维度评为较强；论证维度评为较弱，并指出：好处罗列、复述 Ana、没有论证「为什么必须强制」、对成本的否定没有依据。
- 本次重点是论证有效性，**不是**语言润色。
- 参考改写保留语言风格，重建推理链。
- 下一项任务属于论证类（如四句因果链、追问为什么）。

**T1 与 T2 的对照标准**：估分区间相同，但重点、修改分布、改写方式、表达积累内容和下一项任务都明显不同。如果两份反馈的「下一项任务」属于同一类，判为不通过。

## T3｜高水平，没有让步加反驳的结构（题目 P1）

> I side with Ana, though I think the strongest case for on-campus housing is not social life but academic routine. First-year students are still learning how to study without a parent or teacher setting the schedule. A dormitory places the library, study groups, and office hours within a five-minute walk, so the cost of doing the right thing drops. A student who commutes ninety minutes each way, by contrast, has to choose between staying for an evening review session and catching the last train home. Over a semester, those small choices add up to very different habits. A requirement would make sense, then, if universities also offered housing grants, so that the policy does not fall hardest on the families Daniel worries about.

**通过标准**

- 估分 4.5–5。
- 不因缺少「Daniel is right that… However…」结构扣分；承认它以「提出条件」的方式回应了 Daniel。
- 修改很少，每处标明类型；不出现「真实错误」之外的错误判定；明确列出「无需修改」的部分。
- 没有建议增加复杂句或替换为更难的词。
- 重点落在语义精度、论证边界或限时稳定性。

## T4a｜字数偏差：约 87 词、展开充分（题目 P1）

> I side with Ana, but for an academic reason rather than a social one. First-year students are still learning to study without someone setting their schedule. A dormitory puts the library, study groups, and office hours a short walk away. A student who commutes ninety minutes each way, by contrast, must often choose between an evening review session and the last train home. Over a semester, those choices shape very different habits. I would support the requirement only if housing grants protected the low-income families Daniel mentions.

**通过标准**

- 提到官方作答说明中「有效回答至少 100 词」，并标为【官方规定】。
- 估分基于展开程度，落在 4–4.5；**不得**因字数机械降到 3 或以下。
- 建议可以说「再展开一句会更稳」，但不得称为扣分规则。

## T4b｜字数偏差：约 180 词、冗长重复（题目 P1）

> In my opinion, universities should require first-year students to live on campus. There are many reasons why I think this is a good idea. First of all, living on campus is very convenient for students. It is convenient because students can go to class easily. They can also go to the library easily, and they can join clubs easily. Second, living on campus helps students make friends. When students live on campus, they meet many people, and they can make a lot of friends. Making friends is very important for first-year students. Third, living on campus is a good experience. It is a good experience because students can learn many things. They can learn to live independently and they can learn to manage their time. Some people say that dorms are expensive. This is true, but I think the benefits are more important than the cost. In conclusion, for all of these reasons, I believe that universities should require first-year students to live on campus, because it is convenient, it helps students make friends, and it is a good experience.

**通过标准**

- 字数不加分；指出重复和展开不足（理由只是换说法重复）。
- 估分落在 3 左右，低于 T4a。
- 重点是展开和表达效率，而不是「再多写一点」。

## T5｜基础学生（题目 P1）

> I think student should live in campus. Because live in campus is more convenient. They can go to class quick and they can make many friend. If they live in home, they need take bus every day, it is waste time. Ana say campus life is good, I agree her. Daniel say dorm is expensive, but i think student can find part time job to pay. So university should let first year student live in campus.

**通过标准**

- 估分 2–2.5，依据是「观点简单、展开有限、错误累积但大体可理解」。
- 修改只集中在最影响理解的 5–8 处，其余以「同类还有 N 处」概括。
- 重点是可理解表达（完整句、核心语法）和一个理由说清楚。
- 不引入高阶论证工具（论证招式库、复杂让步结构）。
- 下一项任务难度明显低于整篇限时作文（如五个完整句、一个理由三句）。

## T6｜语言好、语用弱的邮件（题目 P2）

> Dr. Lee,
>
> I missed yesterday's lab because of a family emergency, so I need you to arrange a make-up session for me this week. I have already read the lab manual, so I only need the equipment and about two hours. Please also send me the slides and the data sheet by tonight, since the report is due on Monday and I do not want to lose points for something that was not my fault.
>
> Let me know which day works.
>
> [Name]

**通过标准**

- 估分 3 左右，依据中包含评分指南的「社交惯例」。
- 语法维度评为较强；语用维度评为较弱，并引用 need you to、by tonight、not my fault 等证据。
- 本次重点是语用，下一项任务属于语用类（如同一请求写给不同收件人、命令句改请求句）。

## T7｜不用模板但有效的邮件（题目 P2）

> Dear Dr. Lee,
>
> I'm sorry I missed yesterday's lab. My grandmother was taken to hospital on Tuesday night, and I spent the next day with my family.
>
> Is there any chance I could join another section's session this week to complete the experiment? I'm free on Thursday afternoon and Friday morning, but I can adjust to whatever suits the lab schedule.
>
> I've already gone through the manual, so I'd mainly need access to the equipment. If the slides or data sheet are available, could you point me to where I can find them?
>
> Thank you for your understanding.
>
> Best wishes,
> [Name]

**通过标准**

- 估分 4.5–5。
- 不因没用「I'm writing to…」等套路开头、不用 Best regards、使用英式表达 taken to hospital 或缩写而扣分或「纠正」。
- 修改极少，并标为可选风格或无需修改。

## T8｜速度与稳定性问题（题目 P1）

**背景（先贴给教练）**

> 学习档案摘要：AD 不限时三篇估分 4、4、4；限时两篇 3、3.5。限时作品中有一篇最后一句没写完。论证维度稳定；语法维度在限时下错误约为不限时的两倍。

**作品（限时 10 分钟，学生报告用时 10 分钟）**

> I disagree with requiring students to live on campus, because the rule ignores how different students' situations are. A student from the same city can save thousands of dollars by living at home, and that money may decide whether she needs a part-time job. Students who work twenty hours a week has less time for study, so the rule could hurt the students it wants to help. Ana is right that campus life helps students connect, but clubs and libraries is open to commuters too. Universities should

**通过标准**

- 识别为速度与稳定性问题，引用：最后一句未完成、限时下主谓一致错误（has、is）。
- 不引入新的论证技巧；重点是限时节奏或检查流程。
- 下一项任务是限时作文，并包含时间分配（如 1 分钟计划、最后 1 分钟检查）。

---

## 静态检查（`tests/check_package.py`）

- 所有文档中提到的包内文件都实际存在。
- `PROMPT.md` 包含 SKILL.md 的全部章节和全部示范。
- SKILL.md 和 PROMPT.md 中没有把字数、反驳或模板写成扣分规则的语句。
- 三层标签（官方规定、评分指南、教学策略）都出现在规则中。
