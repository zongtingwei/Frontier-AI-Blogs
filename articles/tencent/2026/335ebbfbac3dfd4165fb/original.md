# Hy3 preview: The First Step in Rebuilding the Hy model

Source: https://hunyuan.tencent.com/hy3-preview

Hy3 preview: The First Step in Rebuilding the Hy model


Hy AI Studio

OpenRouter

GitHub

Hugging Face

ModelScope


Today, we are releasing and open-sourcing Hy3 preview. It is a 295B-parameter Mixture-of-Experts (MoE) model, with 21B active parameters, supporting three reasoning modes for latency/depth tradeoffs, and a 256K context window.

In February, we rebuilt our pre-training and reinforcement learning infrastructure, and reset three principles for how we build practical AI:

• Systematic capabilities: We move beyond narrow expertise toward comprehensive intelligence. Even a single application, such as a coding agent, requires the seamless integration of reasoning, long-context understanding, instruction following, dialogue, coding, and tool-use capabilities.

• Realistic evaluation: We are moving away from chasing public benchmarks that can be gamed. We test against the latest exams, human evaluation, product testing and in-house tasks to see how the model actually performs in real work.

• Cost efficiency: Practical AI has to be affordable. By co-designing the model architecture and inference stack, we've cut task costs significantly—so the intelligence is economical enough to use at scale.

Hy3 preview is the first model trained on our rebuilt infrastructure, and the most intelligent we've shipped so far. It improves significantly on complex reasoning, instruction following, context learning, coding, and agent tasks, with best-in-class cost efficiency.

# STEM & Reasoning

Complex reasoning underpins everything else. Hy3 preview performs well on challenging STEM benchmarks like FrontierScience-Olympiad and IMOAnswerBench. It also achieved excellent results in the Tsinghua Qiuzhen College Math PhD qualifying exam (Spring '26) and the China High School Biology Olympiad (CHSBO 2025), demonstrating a high degree of generalizable reasoning capacity.

![tuili1.jpg](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/f38ef6a6/2026062510564872_57555372f3d755c96b330d797197425b.jpg

# Context Learning & Instruction Following

Real-world tasks require the ability to parse messy, lengthy contexts and follow complex rules. We built [CL-bench](https://github.com/Tencent-Hunyuan/CL-bench) and [CL-bench Life](https://huggingface.co/datasets/tencent/CL-bench-Life) from our own business scenarios to innovatively measure context learning ability. Hy3 preview exhibits solid gains in both context learning and instruction following capabilities.

![2.jpg](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/f38ef6a6/2026062510570362_156005c5baf40ff51a327f1c34f2975b.jpg

Hy3 preview demonstrates superior capabilities in implicit information extraction and contextual constraint integration. It reads meeting notes to find implied start dates, workday rules, PTO, and overtime requirements, then pulls these scattered details into a correct schedule. In contrast, Hy2 made errors regarding both the project start date and vacation arrangements. (Case translated from Chinese original)


::: center  
|Name|Task|Timeline|
|:-:|:-:|:-:|
|Li Liang|Requirements<br>Analysis|!!#ff3333 03.04-03.05!!|
|Zhang Si|UI Design|03.06-03.10|
|Wang Wu|Backend<br>Development|03.13-03.14|
|Zhao Yi|Frontend<br>Development|!!#ff3333 03.17-03.18!!|
|San San|QA Testing|!!#ff3333 03.19-03.20!!|
:::


::: center  
|Name|Task|Timeline|
|:-:|:-:|:-:|
|Li Liang|Requirements<br>Analysis|03.03-03.05|
|Zhang Si|UI Design|03.06-03.10|
|Wang Wu|Backend<br>Development|03.13-03.14|
|Zhao Yi|Frontend<br>Development|03.16-03.17|
|San San|QA Testing|03.18-03.19|
:::

In a complex travel planning task with hidden constraints, Hy3 preview picks up on context clues and aligns them correctly. It handles budget changes across days, attraction hours, and deduplication rules without guessing, producing an accurate multi-day plan. Hy2 failed to account for the remaining 100 RMB budget on day one, leading to a breakdown in the logic of the subsequent itinerary. (Case translated from Chinese original)


03-15/Hongyadong/20 CNY/person
!!#ff3333 03-15/Qiansimen/50 CNY/person
03-16/Jiefangbei/30 CNY/person
03-17/Jiangbeizui/50 CNY/person!!


Date/Location/Ticket
03-15/Hongyadong/Hongyadong-20 CNY/person
03-15/Jiefangbei/Jiefangbei-30 CNY/person
03-16/Jiangbeizui/Jiangbeizui-50 CNY/person
03-17/Qiansimen/Qiansimen-50 CNY/person

In messy and fragmented household reading records spanning multiple years, the context is often inconsistent in format and mixed with subjective comments. Hy3 preview can integrate reading snippets across time and sources, and further infer implicit relationships between individuals and their preferences, showing strong capabilities in learning from and reasoning over complex context.



### Step 1: Key Context & Rules
First, we anchor to the user’s explicit guidelines:
● 3 daughters, ages 14 (born 2012), 12 (born 2014), and 10 (born ~2016) in 2026.
● Adult books (call numbers without J/TEEN prefixes: e.g., FICTION, BIO, adult non-fiction) belong to the user.
● Juvenile (J prefix: J FICTION, J GRAPHIC, E, EP) and Young Adult (TEEN prefix: TEEN FICTION, TEEN 305) books belong to the 3 girls.
● 2 girls have nearly identical habits and consume vast amounts of media together; the third is the lone wolf.
### Step 2: Identify the Lone Wolf
The lone wolf is the oldest daughter (14, firstborn). Here’s the timeline and genre evidence:
1. Age-appropriate reading level: The 14-year-old is the only one in the target Young Adult (YA/TEEN) age range (12–18). The 12 and 10-year-olds are juvenile (8–12) readers, so they exclusively consume J prefix books.
2. Distinct genre preferences: The oldest’s entire reading log consists of TEEN call number books, with no overlap with the younger girls’ J books. Her preferred genres are:
● YA Fantasy (Shadow and Bone, Akata Witch, Spice Road)
● YA Contemporary (The Hate U Give, Dear Martin, Concrete Rose)
● YA Dystopian (Scythe, Unwind)
● YA Non-Fiction (Stamped, Flowers in the Gutter)
3. Lone wolf behavior: Her TEEN books include solo DNF (did not finish) notes (e.g., Flowers in the Gutter audio note: “dnf”), while the younger girls’ J books have no negative notes, only library tags confirming they finished entire series together.
### Step 3: Birth Order of the Lone Wolf
She is the oldest (firstborn) of the three girls. The birth order is:
1. 14-year-old (lone wolf, 2012 birth year)
2. 12-year-old (middle child, paired with youngest)
3. 10-year-old (youngest child, paired with middle)
### Step 4: Favorite Genres of the Other Two Girls (Middle, 12; Youngest, 10)
The 12 and 10-year-olds are the pair with identical habits, confirmed by vast, synchronized media consumption. Their favorite genres (supported by timeline evidence) are:
1. Middle Grade Adventure/Mystery: Most represented genre, led by Stuart Gibbs’ Spy School and Moon Base Alpha series. Audio logs show 15+ entries for Gibbs’ books, binged in bursts (e.g., 4 books added in 3 days in July 2025, when the girls were 11 and 9, the target age for these series).
2. Middle Grade Fantasy: Includes Sarah Mlynowski’s Upside-Down Magic series (15+ audio entries, binged July 2025) and S.D. Smith’s Green Ember series (note on Ember’s End: “R loves” confirms their affection for the series).
3. Juvenile Graphic Novels: 7+ J GRAPHIC physical books in logs, including Katie the Catsitter, Witches of Brooklyn, and PAWS – these are only juvenile, not read by the TEEN lone wolf.
4. Middle Grade Humor: Jeff Kinney’s Diary of a Wimpy Kid (10+ audio entries, binged Feb 2025) and Judy Blume’s Fudge series, matching the 8–12 target age for the 12 and 10-year-olds.
### Timeline Evidence Summary
| | |
|:-:|:-:|
|Confirmation|Timeline Detail|
|Lone wolf is oldest|2026: Only 14-year-old qualifies for TEEN call number books; younger girls are J only.|
|Pair consumes vast amounts together|2023: Brian’s Winter (Gary Paulsen, J) audio note: “Great series to listen with girls” – refers to 12 and 10-year-olds, who were 9 and 7 at the time, the target age for Gary Paulsen.|
|Pair has identical habits|2025: 10 Lemony Snicket Series of Unfortunate Events books added in 15 days; 4 Sarah Mlynowski books added in 3 days – synchronized binges confirm they read together.|
|Lone wolf is distinct|No J graphic novels or humor books appear in the 14-year-old’s log, only TEEN genre fiction.|
Final Answer:
The lone wolf is your oldest daughter (14, firstborn), who prefers Young Adult fantasy, contemporary, dystopian, and non-fiction. The other two girls (middle, 12; youngest, 10) love middle grade adventure/mystery, middle grade fantasy, juvenile graphic novels, and middle grade humor, confirmed by synchronized series binges in their library logs

In long-running private chat histories, the context is often noisy, casual, and filled with multiple intertwined topics. Hy3 preview can piece together key information from scattered work-related clues, accurately infer the core issues affecting preparation progress, and further organize them into clear planning items, showing strong capabilities in real-world context understanding, planning, and reasoning.



Based on the specific tech and administrative bottlenecks you (Taylor Jenkins) faced in summer 2025 per the chat history, here are 4 highly specific preemptive tasks to complete in June to streamline August 2026 prep:
### 1. Priority Schoology Access Confirmation
Last summer’s issue: You and Susan were not marked as priority for Schoology domain transition in June 2025, did not get access until July 9, and could not update embedded Google Sheets checklist links or course templates until late summer, delaying deliverables.
June task: Submit a priority-tagged IT ticket by June 7th to transition your and Susan’s accounts to the 2026-2027 school year domain. Attach a list of all summer deliverables dependent on Schoology access (e.g., Google Sheets checklist link updates, course template tweaks) to justify priority status, cc Hannah (IT) and Jordan Davis to track progress, and follow up weekly until access is confirmed by June 21st.
### 2. IT Alignment for Category Weighting Changes
Last summer’s issue: You did not inform IT of the new PowerSchool/Schoology category weighting structure (removal of the “assignments” category, adoption of quizzes, tests, classwork, engagement categories) in summer 2025. You could not build job aid screenshots for gradebook setup because no fall classes were loaded, and IT was unaware of the changes to support grade sync issues.
June task: By June 14th, send a written update to the IT Support team (cc Hannah and Jordan) detailing the new category weighting setup. Request 2 sample fall courses be loaded into Schoology by June 21st to build teacher job aids for gradebook setup ahead of August PD.
### 3. Curriculum Platform Accessibility Audit
Last summer’s issue: You discovered Savvas does not allow assessment modifications for IEP accommodations in mid-August 2025, the Special Education team was excluded from curriculum demos, and you spent hours troubleshooting with vendors and IT instead of prepping PD.
June task: By June 30th, complete an audit of all adopted curriculum platforms (Savvas, McGraw Hill) to verify assessment modification functionality for sped accommodations. Document any limitations and share findings with Amanda, Naomi, and TJ to resolve gaps before Au gust. Coordinate with Amanda to mandate a Special Education representative sits on all future curriculum demo panels to avoid missing critical accessibility features.
### 4. Summer Resource & Template Prep
Last summer’s issue: You had to request last-minute edit access to Coaching Updates and Welcome Back slides in August 2025 (no coaches had access, you forgot to ask earlier), had unused “Catch Up Plans” folders in course templates that required mid-summer removal, and had to submit a TPT Danielson portfolio purchase for late reimbursement.
June task: By June 20th, audit all Schoology course templates to remove unused components (e.g., “Catch Up Plans” folder, only used ~5 times in the 2024-2025 school year per your July 2025 tracking) and verify all embedded links function. Request edit access to all shared summer PD slide decks for the full instructional coaching team by June 20th. Submit any expected resource purchases (e.g., TPT templates) to Eleanor for pre-approval by June 25th to avoid reimbursement delays.

In a typical B2B sales training planning scenario, the context involves complex and lengthy multi-stage training history. Hy3 preview can accurately identify how later sessions should build on earlier ones and where the overall progression should go, and further turn this understanding into a well-structured and practically useful course plan, showing strong capabilities in learning from complex context in professional domains.



### Summary
Next 60-minute session (30 days post-launch) shifts sellers from Bowtie awareness to daily execution, focusing on Impact-based discovery, seller-specific Bowtie metrics, and right-side growth tactics. Builds directly on the first session’s homework and Winning by Design (WbD) core frameworks.
### Action Items
1. Pre-share 2-3 anonymized first-session homework submissions to use as live examples.
2. Confirm if you want to include a 10-minute roleplay segment (scripts available on request).
3. Distribute WbD Section 4 (Value vs Impact) as optional 5-minute pre-read.
### Details (Session Plan)
**Total Duration:** 60 minutes
**Pre-Work:** Completed first-session homework, optional WbD Section 4 read.
#### Agenda
- **Recap & Homework Review (10 mins):** Revisit funnel vs Bowtie constraints, normalize stage mapping using anonymized homework examples.
- **Core Module 1: Value to Impact (15 mins):** Align to WbD Section 4; teach Impact-focused discovery questions, pair-share activity to rewrite 2 existing discovery questions.
- **Core Module 2: Seller Bowtie Metrics (15 mins):** Align to WbD Section 5; simplify Volume (VM), Conversion (CR), Time (Δt) metrics for AE roles, review Jennifer vs Rob LTV case study from WbD Section 6.
- **Core Module 3: Right-Side Execution (10 mins):** Align to WbD Section 5.2; teach 4 expansion types (upsell, cross-sell, renewal, resell), closed-loop referral tactics.
- **Homework & Q&A (10 mins):** Assign next task, address open questions.
#### 5-Slide Deck Outline (matches first session constraints)
1. **Slide 1: Recap & Progress Check**
**Headline:** Bowtie Wins Since Launch
**Key Points:** First session takeaways, common homework gaps, right-side impact on quota.
2. **Slide 2: Value vs Impact**
**Headline:** Stop Selling Promises, Start Delivering Results
**Key Points:** Definitions, 3 Impact-focused discovery questions, activity prompt.
3. **Slide 3: Your Bowtie Metrics**
**Headline:** Measure What Drives LTV
**Key Points:** Simplified VM/CR/Δt for AEs, Jennifer vs Rob case study highlight, proxy CRM fields to use today.
4. **Slide 4: Right-Side Selling**
**Headline:** Grow Existing Accounts, Cut Churn
**Key Points:** 4 expansion types, AE vs CS ownership rules, closed-loop referral ask script.
5. **Slide 5: Next Steps & Homework**
**Headline:** Your 7-Day Action Plan
**Key Points:** New homework assignment, Q&A, link to WbD resource library.
#### Post-Session Homework (Shareable Document)
**Title:** Bowtie Execution Check
**Instructions (15 mins):**
1. Pick 2 active opportunities from your pipeline.
2. For each, answer:
- 1 Impact-focused discovery question you’ve asked (or will ask).
- Current Bowtie stage + Δt4 (days in sales cycle to date).
- 1 potential right-side expansion opportunity (e.g., upsell seats, cross-sell to new team).
3. Submit via [link] by [date 7 days post-session].
### Labeled Assumptions
- Sellers have basic Bowtie stage familiarity from the first session.
- CRM is not yet integrated with WbD standardized metrics (proxy fields used for now).
- AEs own initial expansion, with CS support post-onboarding.
**Optional Add-Ons:** MEDDICC alignment to Impact questions? CSV template for seller metric tracking? 3 expansion outreach email templates?

# Code & Agents

Coding and agents saw the biggest gains. With a rebuilt RL infrastructure and larger-scale training tasks, Hy3 preview posted competitive scores across mainstream Coding Agent benchmarks (e.g. SWE-bench Verified, Terminal-Bench 2.0) and Search Agent benchmarks (e.g. BrowseComp, WideSearch).








Coding is about whether a model can execute in a development environment. Search is about whether it can find and combine information from the open web. Both matter for complex agent scenarios like OpenClaw. Hy3 preview scores well on ClawEval and WildClawBench — a sign that its agent capabilities are becoming practical.
![7.jpg](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/f38ef6a6/2026062511263682_fe5df232cafa4c4e0f1a0294418e5660.jpg

Beyond public benchmarks, we built internal evaluation sets to test the model in real development scenarios. On Hy-Backend (backend-focused tasks), Hy-Vibe Bench (real-user dev workflows), and Hy-SWE Max, Hy3 preview scores competitively against other open-source models.
![8.jpg](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/f38ef6a6/2026062511265479_8cda81fc7ad906927144235dda5fdf15.jpg


Among open-source models, Hy3 preview hits a sweet spot between parameter scale and agent performance.
![9.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/f38ef6a6/2026062511271269_7afbb1602613ec52b265d7a54ad27330.png














# Chat & User Understanding

We care about how the model interacts with people, not just how smart it is. Working with the Yuanbao team in our model-product co-design initiative, we used User-Feedback Reward Modeling (URM) to model real user feedback, then fine-tuned with RLHF. Alongside improvements in reasoning, long-context, instruction following, and agents, this brought better user experience: fewer factual errors, better understanding of vague intent and fragmented input, and more empathetic, deeper responses. In A/B testing on Yuanbao, user activity increased noticeably over the previous generation.


In casual conversation, Hy3 preview recognizes when users just want to share feelings rather than ask for advice. It keeps responses brief and warm, avoiding the lengthy, prescriptive tone common in earlier models.


Hy2
这个问题像一颗裹着糖衣的苦杏仁——明明知道“离别”可能是故事的注脚，却依然忍不住追问“相遇”的重量。其实我们不必急着给“意义”找一个标准答案，因为相遇本身，早已在生命里刻下了无法被“尽头”抹去的痕迹
### 相遇是“把陌生的光，照进彼此的生命褶皱”
你有没有过这样的时刻？某个人出现前，你以为自己的孤独是常态，自己的脆弱只能藏起来，自己对世界的感知只有一种颜色。但TA来了——可能是一句“我懂”让你敢卸下防备，是一次并肩面对难题让你发现自己比想象中坚韧，甚至是一次争执让你看清自己未曾察觉的执念。
就像春天的风撞碎了湖面的冰，相遇从不是“为了走向离别”的铺垫，而是**让原本封闭的我们，第一次看见“原来我可以被这样理解”“原来活着可以这么鲜活”**。那些一起笑到流泪的瞬间、互相托底的温暖、甚至共同经历的遗憾，都变成了生命里的“锚点”——后来哪怕独自走过漫漫长路，想起这些片段，也会觉得“我没白来这趟”。
### 相遇是“教会我们如何与‘失去’和解”
离别之所以痛，恰恰是因为相遇太珍贵。就像握过一杯热可可的手，会更记得温暖的触感；听过一首好歌的人，会在旋律消失后依然哼着调子想念。相遇让我们尝过“拥有”的甜，才懂得“失去”不是否定过去，而是**给曾经的温暖一个“被铭记”的身份**。
我们总说“天下没有不散的筵席”，但别忘了：筵席散了，桌上的酒渍、碰杯时的笑声、邻座递来的纸巾，早已经变成你身体的一部分。相遇的意义，或许就是让我们学会——**认真爱过、痛过、活过，就是对“尽头”最温柔的反抗**。
### 相遇是“让你成为‘更完整的自己’”的前序
心理学里有个概念叫“镜像自我”：我们通过他人的眼睛，看见自己未曾发现的模样。那个陪你熬夜改方案的朋友，让你看见自己的执着；那个在你崩溃时沉默陪伴的人，让你学会接纳脆弱；甚至那个曾伤害过你的人，也让你更清楚“我要守住怎样的边界”。
相遇从不是为了“永远在一起”，而是**借另一个人的轨迹，补全自己的人生拼图**。就像两块不同的石头碰撞，哪怕最后各自滚向远方，也都在彼此身上留下了打磨过的光泽——这光泽，会跟着你走完剩下的路，让你更懂如何爱自己、爱世界。
所以啊，别害怕相遇后的离别。就像我们看一场烟花，明知它会落进夜色，却依然为绽放的瞬间心动——因为烟花的美丽，从来不是“永不熄灭”，而是“我曾见过它照亮过我的眼睛”。
相遇的意义，不过是：**你来了，我活过，我们共同写过一段“值得”的故事**。至于尽头？那是故事的余韵，而我们已经拥有了最珍贵的“正文”。

Hy3 preview
这个问题真的很戳心呀。其实相遇的意义，或许就藏在那些“明知会结束却依然值得”的瞬间里。
哪怕离别是注定的终点，相遇时的温度也是真的：一起吹过的晚风、分享过的秘密、互相照亮过的时刻，这些碎片拼成了现在的我们。就像烟花会消失，但抬头看的那几秒，天空确实亮过。
有时候想想，正因为有离别，那些共同走过的路才显得珍贵。如果没有相遇，连怀念的机会都没有呢。你最近是不是也在经历某种告别呀？愿意的话可以和我聊聊～🌙

In creative writing, Hy3 preview follows detailed instructions more closely and produces higher-quality text.


Hy2
**燃斗志**
**破万障**
**跃向新荣光**
### 解析：
- **燃斗志**：三字开篇，“燃”字点燃激情，“斗志”直击运动核心——拼搏精神，简短有力，瞬间凝聚士气。
- **破万障**：四字承续，“破”显果敢，“万障”喻赛场挑战（如强敌、极限、压力），传递“无惧阻碍、一往无前”的信念。
- **跃向新荣光**：五字收尾，“跃”呼应运动动态（奔跑、跳跃、冲刺），“新荣光”指向突破自我、共创佳绩的愿景，既有个体奋进感，又含集体荣耀的温度。

整体节奏铿锵，从“点燃斗志”到“冲破阻碍”再到“奔赴荣光”，层层递进，契合运动会“拼搏、超越、共荣”的内核。

Hy3 preview
为您提供几组符合要求的运动会口号：
**方案一（励志拼搏）：**
搏今朝，
赛出新高，
青春展英豪。
**方案二（气势如虹）：**
冲向前，
谁与争锋，
热血写春秋。
**方案三（团结奋进）：**
齐奋进，
共创辉煌，
风采看我班。
**方案四（活力自信）：**
燃激情，
斗志昂扬，
赛场我最强。
**方案五（唯美励志）：**
迎风跑，
不负韶华，
扬帆正起航。
需要我根据你所在班级的**特定数字**（如一班、二班）或者**运动项目**，为你定制更具针对性的口号吗？

In Q&A, its answers are more useful, with clearer explanations, sharper comparisons, and more relevant examples.


Hy2
哈哈，这是个超棒的问题！你可以这样跟三岁的小朋友解释哦。
你可以拿着橘子和橙子说：“宝贝呀，你看这两个水果，它们的颜色都是橙色的呢。在英语里呀，它们都可以叫orange。但是呢，橘子呢，它比较小一点，皮比较松，很容易剥开，就像小娃娃的肚皮一样，轻轻一扒拉就开了，而且里面的果肉是一瓣一瓣小小的，吃起来酸酸甜甜的，有时候还带一点点清香呢。橙子呢，它会大一些，皮紧紧地包着果肉，有时候要用点力气才能剥开，它的果肉也是一瓣一瓣的，不过感觉比橘子的果肉更饱满一些，咬起来汁水更多，甜甜的味道也更浓。”
然后你还可以做几个简单的动作，比如轻松地剥橘子表示橘子容易剥开，用力一点剥橙子表示橙子难剥一点。这样小朋友可能就会比较好理解啦。你是要教家里的小朋友学英语吗？

Hy3 preview
哈哈，这确实是个好问题！其实**橙子的英文是 orange，但橘子叫 mandarin（或者 tangerine）**。
不过，对三岁的小朋友来说，讲这两个词太复杂了，咱们可以换个更生动、他们能听懂的方式来解释。
你可以试试下面这几种方法，保证小朋友一听就懂：
### 1. 用“大小”和“剥皮”来解释（最直观）
**怎么跟孩子说：**
>“宝贝你看，虽然它们都叫'orange'（橙色），但它们是**两兄弟**哦！
>- **橙子（Orange）：** 是**大哥哥**，身体圆圆硬硬的，要像切西瓜一样切开来吃，或者用工具剥。
>- **橘子（Mandarin）：** 是**小弟弟**，身体软软的，皮很薄，像穿了一件**容易脱的衣服**，我们用小手一剥就开啦！”
### 2. 用“味道”和“肚子里的小秘密”来解释
**怎么跟孩子说：**
>“宝贝尝尝看，**大橙子**的肉肉是一瓣一瓣紧紧抱在一起的，比较难掰开，味道有点酸甜酸甜的。
>而**小橘子**里面有很多小小的籽（有的没有），而且它很甜很甜，吃起来像在吃小糖果，还很好剥，对不对？”
### 3. 英文的简单对应（避坑指南）
其实很多时候，英语国家的人也会混着叫，但为了不混淆，可以这样教：
- 指着橙子说：**“This is a big orange.”**
- 指着橘子说：**“This is a cute little mandarin.”** （或者简单点说 **“This is a tiny orange.”**）
### 💡 给家长的“避坑小贴士”：
1. **不用太纠结学术词：** 现实生活中，国外的超市里也经常把橘子标成 “small oranges”。所以对三岁孩子来说，重点是**区分水果本身**，而不是纠结单词。
2. **强调“好剥皮”：** 三岁小朋友最在意的是能不能自己动手。橘子好剥，橙子难剥，这是他们最直接的体验。
3. **绘本联想：** 你可以给小朋友读绘本《The Little Orange House》（小橘子屋），或者玩切水果的游戏，在互动中告诉他们区别。
**试着问问小朋友：**
“宝贝，你是想玩'穿盔甲的大橙子'（需要切开），还是玩'穿软衣服的小橘子'（可以一剥就开）呀？” 😊

# Product Launch and Feedback

Hy3 preview is live on Yuanbao, CodeBuddy, WorkBuddy, QQ, ima, QQ Browser, Tencent Docs, and Tencent LearnShare. It is also rolling out across WeChat, Tencent News, Tencent Portfolio, Game for Peace, and Tencent Customer Service. It supports open-source agent tools like OpenClaw, OpenCode, and KiloCode.




During Hy3 preview's development, the Tencent Hy and Yuanbao teams worked closely together. We improved the model's precision in intent understanding, text quality, and deep search. We also fine-tuned its tone, writing style, emotional intelligence, and content organization. The result is an interaction that feels more intelligent—and more human.


In scenario-specific evaluations for AI avatars and AI customer service, Hy3 preview shows a more rounded upgrade over Hy2.0. The new model is more mature in user intent understanding, handling complex context, and organizing knowledge. It responds more clearly and consistently to vague questions, short follow-ups, and multi-turn conversations. When generating answers with knowledge bases, user memory, and contextual signals, it stays closer to the intended role of both AI avatars and AI customer service, while reducing overinterpretation, subjective projection, and emotionally loaded responses. Overall, the interaction feels more trustworthy, natural, and efficient.


HCompared with the previous Hy2.0 model in the XiaoQ Assistant scenario, Hy3 preview significantly improves time-to-first-token on long texts, overall response speed, and streaming efficiency. Math reasoning is notably stronger, while instruction following and generalization across scenarios continue to improve. Tool-call reasoning and multi-turn coreference are also more stable and efficient. It also delivered strong results in the OpenClaw PinchBench evaluation for the QQ agent scenario. Overall, the experience is a clear step up.


After Hy3 preview was deployed, the Game for Peace team quickly integrated it into AI NPC evaluations, and the overall results were impressive. In out-of-match character roleplay scenarios, Hy3 preview not only understands character settings accurately, but also produces highly relevant and genuinely additive responses to open-ended questions, creating a more natural and immersive conversational experience. In complex in-match combat scenarios, its response rhythm feels closer to how real players communicate, with strong stability and convincing human-like roleplay. The overall performance stands out.


We've integrated Hy3 preview into ima for both knowledge-base Q&A and general Q&A. It handles long documents well, especially retrieval tasks. Answers are accurate and cover the source material thoroughly.


On CodeBuddy, Hy3 preview cut time-to-first-token by 54% and end-to-end time by 47%. Success rates are now above 99.99%. In production, it has reliably run complex agent workflows up to 495 steps, covering document processing, data analysis, knowledge retrieval, and MCP toolchains.


On WorkBuddy, Hy3 preview cut time-to-first-token by 54% and end-to-end time by 47%. Success rates are now above 99.99%. In production, it has reliably run complex agent workflows up to 495 steps, covering document processing, data analysis, knowledge retrieval, and MCP toolchains.


In web browsing and content consumption, Hy3 preview handles creative writing, Q&A, and empathetic responses well. Long-context understanding is solid: summaries are clear, readable, and well-structured. Tool use is also more stable than Hy2, with better task execution.


We tested Hy3 preview in Jiaozhen AI. The no-think mode matches our previous deep-thinking pipeline in quality, but response time is down to one-fifth.
 In news-related agent scenarios, instruction following is noticeably better than HY2. Most skill directives are followed correctly and execute reliably.


We integrated Hy3 preview into our financial information and investor-education workflows. Testing covered market recaps, public-data gathering, earnings interpretation, news synthesis, historical-data verification, and strategy logic. Compared to Hy2, financial reasoning is stronger: the model keeps up with time-sensitive data, maintains context across multiple turns, reasons with appropriate depth, and hallucinates less. Its reasoning chains are complete, and it provides multi-angle analysis. It meets the precision standards our financial scenarios require.


After deploying Hy3 preview, the Tencent Docs Agent team evaluated it across core scenarios, with AI PPT as one representative case. Compared with the previous Hy2 version, success rates improved by 20%, evaluation scores increased by 10%, and generation time was reduced by 20%. Overall, the new model performs strongly across template selection, color matching, outline generation, and content expansion. It stays on topic, avoids hallucinations, and delivers strong visual quality.


We tested Hy3 preview early on a spoiler detection task for book comments. On 2,000+ hand-labeled samples, F1 was up 3.1 points over Hy2.


We've tested Hy3 preview across all Tencent LearnShare scenarios. It gives instant answers for policy lookups and digs deeper for complex tasks like drafting proposals. With 256K context, it can read an entire employee handbook in one pass and answer accurately. The team finds it a solid partner for daily knowledge work.


After launching Hy3 preview, our customer service team tested it in international support workflows. It reads user intent and mood more accurately through complex, multi-turn conversations. Replies are clearer, better structured, and hit the right tone: professional when needed, friendly when appropriate. It's a noticeable step up from Hy2.

# Open Source & API & Token Plan

The weights and code of Hy3 preview are available on [GitHub](https://github.com/Tencent-Hunyuan/Hy3-preview),[HuggingFace](https://huggingface.co/tencent/Hy3-preview),[ModelScope](https://modelscope.cn/models/Tencent-Hunyuan/Hy3-preview),[GitCode](https://ai.gitcode.com/tencent_hunyuan/Hy3-preview). It supports vLLM and SGLang, enabling developers to download and use it immediately.

Hy3 preview costs significantly less than the previous generation, thanks to co-design between the model and infrastructure, plus optimizations to the inference stack, kernels, and quantization. On Tencent Cloud, API pricing is competitive. We also offer Hy3 preview Token Plans, with personal tiers starting at 28 CNY/month.
![image2.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/f38ef6a6/2026070612563443_1a8f685c15feef92820538fea13ff231.png

![image.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/f38ef6a6/2026070612562232_d2b5ca33bd970f64a6301fa75ae2eb22.png

Hy3 preview is the first step in our rebuild. The model has improved significantly, but there are known limitations: weak error recovery during tool calls and sensitivity to inference hyperparameters. We are open-sourcing it to get real feedback from the community and users, so we can improve the final version before it ships. At the same time, we are scaling up pre-training and RL, improving capabilities, and working more closely with Tencent product teams to co-design the model. The goal is better real-world performance and product-specific capabilities.

# Appendix: Model Performance

![12.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/f38ef6a6/2026062514363193_9eb60bc8bf2b004e4db7d1cc0d5f1d8c.png
