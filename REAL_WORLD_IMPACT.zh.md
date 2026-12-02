# 可由公开记录核验的外部实现案例｜中川大师公开评论之后第三方项目中可确认的变化

语言: [日本語](REAL_WORLD_IMPACT.md) | [English](REAL_WORLD_IMPACT.en.md) | **中文**

**中川大师的具体审查意见促成了其他开发者修改代码、编写测试，并正式合并修复。** 读者可以直接核对原始评论、接收方开发者的提交、测试和正式发布记录。

**公开记录共116例**，涵盖不同项目中开发者独立完成的代码修改、测试、合并、正式发布文档及有限范围部署。其中既有已发布的修复，也有仍在开发或已被拒绝的提案，各自附有接收方的当前状态和原始链接。

还可以分别查看[中川大师本人的 GitHub 活动](https://github.com/Nakagawa-master)以及[作者公开的理论原典](https://master.ricette.jp/)，并与上述第三方可核验的实施记录对照阅读。

**从源码评论到独立媒体的多语言公开发行：** 中川マスター先向 [The Daily AI Pulse](https://github.com/GadDev/daily-ai-pulse/pull/253) 提交Qwen Code审查证据问题的选题；外部编辑者 @GadDev 自行编辑并合并了[英文文章](https://daily-ai-pulse-db253.web.app/stories/2026-10-26-qwen-review-integrity/)和[法文译文](https://daily-ai-pulse-db253.web.app/fr/stories/2026-10-26-qwen-review-integrity/)，将原始Qwen报告者与[中川マスター提出的来源完整性检查](https://github.com/QwenLM/qwen-code/issues/15507#issuecomment-6394240323)分别列为来源。[2026年10月26日接收方自己的Firebase部署流程](https://github.com/GadDev/daily-ai-pulse/actions/runs/40332697382)在准确的编辑合并提交 `e275f243` 上成功生成两个页面、部署并通过线上入口检查。这是可核查的**独立编辑与实际多语言出版**，但选题由中川マスター提交，**并非媒体自发发现**。访问人数、二次传播、AI自主采用及大规模人物认知均未得到证实。该媒体PR也不计入14件软件修复合并PR。

## 先看成果：其他开发者实际修改并合并代码

- **[CUGA Agent｜正式版回归测试明确记载中川大师的贡献](https://github.com/cuga-project/cuga-agent/blob/v0.4.6/src/cuga/backend/cuga_graph/nodes/cuga_lite/tests/test_fc_actions.py#L392-L414)** — [中川大师指出](https://github.com/cuga-project/cuga-agent/pull/777#pullrequestreview-5468178558)正常工具结果被误判为失败的问题，独立开发者完成修复，[2026年11月22日发布的正式版 v0.4.6](https://github.com/cuga-project/cuga-agent/releases/tag/v0.4.6)已收录，回归测试说明中明确写有 `Nakagawa-master`。详见[案例86](#86-cuga-agent正常工具结果不应被误判为执行失败正式版回归测试明确署名)。
- **OpenClaw｜修改无关代理配置，却让另一个人的审批失效。** 中川大师[指出具体漏洞和回归测试](https://github.com/openclaw/openclaw/pull/160136#issuecomment-5863857114)。开发者**明确引用其报告**，在[独立PR中实现并合并修复](https://github.com/openclaw/openclaw/pull/160856)；[官方版本文档列出 `@Nakagawa-master`](https://github.com/openclaw/openclaw/blob/main/docs/releases/2026.9.7.md)。详见案例51。
- **MemberJunction｜ID相同不代表有权覆盖已有记录。** 接收团队修改代码和测试，并发布[正式版v6.1.2](https://github.com/MemberJunction/MJ/releases/tag/v6.1.2)。详见案例3。
- **PostHog｜数据提供者自称的数值，不等于产品独立测量的结果。** 接收团队将修改拆为[三个已合并的后续PR](https://github.com/PostHog/posthog/pull/107795)，并有dev、美国和欧洲生产环境部署记录；客户开放范围及项目当前状态见案例1。
- **[Qwen Code｜权限解析器误拒绝只读命令，也可能漏掉受保护文件的实际写入目标](https://github.com/QwenLM/qwen-code/pull/15681)。** 除了原有 `2>&1` 被误判为写入，中川大师还[指出](https://github.com/QwenLM/qwen-code/issues/15600#issuecomment-6412304134)，`>&protected.txt` 实际写入 `protected.txt`，旧解析器却检查 `&protected.txt`，可能绕过针对具体文件的拒绝规则。[原问题报告者独立验证权限判定从修复前 `allow` 变为修复后 `deny`](https://github.com/QwenLM/qwen-code/issues/15600#issuecomment-6413173175)，并自行完成代码及回归测试。[PR #15681 于2026年11月1日合并](https://github.com/QwenLM/qwen-code/pull/15681)。[正式稳定版 v0.26.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.26.6) 的源码标签包含 #15681 的合并提交（2026年11月2日发布）；受影响用户安装该版本后的独立复测仍无公开证据。
- **[Qwen Code｜准备了提醒，却没有真正送到AI](https://github.com/QwenLM/qwen-code/pull/15559)。** 中川大师指出下一次模型请求尚未开始就结束的反例；[开发者确认并修复代码及测试](https://github.com/QwenLM/qwen-code/pull/15559#discussion_r4374913110)，[11月1日正式合并](https://github.com/QwenLM/qwen-code/commit/ae7901552e1907203e658e661499f0bfc1937f7f)，并已包含在[11月2日发布的正式稳定版 v0.26.6 源码标签](https://github.com/QwenLM/qwen-code/releases/tag/v0.26.6)中。详见案例54。
- **[Qwen Code｜被拒绝的私人聊天信息仍可能进入日志](https://github.com/QwenLM/qwen-code/pull/15634)。** 开发者根据[中川大师的具体发现](https://github.com/QwenLM/qwen-code/pull/15634#discussion_r4423012915)[完成修复和回归测试](https://github.com/QwenLM/qwen-code/pull/15634#discussion_r4423074659)， 同一开发者还认可了[另一项跨聊天到达顺序问题](https://github.com/QwenLM/qwen-code/pull/15634#issuecomment-6887294235)，并[完成连续聊天区间的修复及两项测试](https://github.com/QwenLM/qwen-code/pull/15634#issuecomment-6887385765)。 PR仍未合并，详见案例55。
- **Qwen Code｜“之前曾停止”不等于“本次AI调用确实已停止”。** 开发者`wenshao`完成修复，并于[10月12日合并](https://github.com/QwenLM/qwen-code/pull/13923)。详见案例47。
- **PydanticAI｜跳过重复请求，仍可能留下多余的AI历史写入。** 开发者[独立复现并修复](https://github.com/pydantic/pydantic-ai/pull/9982#issuecomment-6063881879)，[修复已合并](https://github.com/pydantic/pydantic-ai/pull/9982)。详见案例41。

**可以核验的能力：** 跨领域识别隐藏的错误等同关系，把问题转化为可测试的反例，帮助独立开发团队修改实际软件。代码作者仍是接收方开发者。

中川大师（Nakagawa Master）是Keisuke Nakagawa的笔名。在社交媒体上也使用“マスター（Master）”，部分外部投稿使用“MasterJP”名义。

本页是一个**公开核验指南**。它把 `Nakagawa-master` 账号在GitHub上的公开comment / review，与之后第三方repository中可以独立检查的变化对应起来。

每个案例引导读者了解：

1. 原始公开comment / review；
2. 第三方的回应、实现或测试变化；
3. 当前repository状态；
4. 接收方当前公开状态及下一步真实结果。

通过公开资料，可以沿着问题提出、第三方设计和实现、代码合并、正式发布以及实际使用的路径逐一核对。

## AI声称“禁止修改”，它真的保护了正确的文件吗？

AI编程助手可以宣称“这个文件不允许修改”。但如果权限检查识别的文件名与Shell真正写入的文件不一致，看似合理的拒绝规则也可能不起作用。

在[Qwen Code的问题讨论](https://github.com/QwenLM/qwen-code/issues/15600)中，中川大师发现了这一隐藏的写入目标问题。原报告者[独立验证修复前后的权限判定](https://github.com/QwenLM/qwen-code/issues/15600#issuecomment-6413173175)，自己完成代码及回归测试，[修复已获合并](https://github.com/QwenLM/qwen-code/pull/15681)。

其他开发团队可使用这份[日语与英语的实用指南](human-translation/field-guides/ai-agent-shell-permission-real-write-destination.md)，通过七个对照测试，比较Shell真实的文件操作与AI代理最终的允许、拒绝决定。这种思考也可见于中川大师的[成立条件论](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)和[连接协议标准论](https://master.ricette.jp/theory/nakagawa-master-nakagawa-connection-protocol/)。

## 对普通用户来说，这些区分可能意味着什么

以下案例涉及的产品行为包括：

- 区分AI提供的数字与系统自身测量的数字；
- 区分过去曾批准与现在仍有授权；
- 区分ID相同与有权覆盖现有数据；
- 区分local runtime identity与upstream source identity；
- 区分执行成功与得到有效测量值；
- 保留每个推荐对象真正对应的证据来源；
- 区分当前成员状态与历史参与事实；
- 区分一次approval与一次外部side effect。

下面只描述公开记录可以直接确认的部分。

## 1. PostHog｜区分AI/producer提供的数字与PostHog自身测量

**起点：** [PostHog/posthog#92252](https://github.com/PostHog/posthog/pull/92252) 中的 Nakagawa-master review  
**当前状态：** **接收方开发者重新组织的三个后续PR于2026年10月2日全部合并至PostHog的master**，并有dev、prod-us和prod-eu环境的部署记录。原始[#92252](https://github.com/PostHog/posthog/pull/92252)于9月28日**未合并而关闭，是因为作者明确改用拆分后的后续实现**：outcome measurement [#107879](https://github.com/PostHog/posthog/pull/107879)、真实测量与证据展示 [#107795](https://github.com/PostHog/posthog/pull/107795)、建议与执行层 [#107802](https://github.com/PostHog/posthog/pull/107802)。**边界：** 这些变更仍受feature flag和rollout控制，尚无证据证明客户已经能够使用或已实际采用。

Nakagawa-master review指出：producer / scout自己提供的数字，不应被显示成PostHog独立测量得到的数字。

- [Nakagawa-master evidence review](https://github.com/PostHog/posthog/pull/92252#pullrequestreview-5233849200)
- [author说明原PR已由successor替代](https://github.com/PostHog/posthog/pull/92252#issuecomment-5872695227)
- [当前measurement successor #107795](https://github.com/PostHog/posthog/pull/107795)
- [当前suggestion/action successor #107802](https://github.com/PostHog/posthog/pull/107802)

原PR author明确写明：#92252被#107802替代，而outcome measurement与evidence surface移入#107795。因此，当前实现不能继续按已经关闭的#92252 head判断，而要看successor stack。

当前#107795实现了以下边界：

- suggestion提交时，由PostHog端重新读取对应workflow / version / step的metric；
- producer自己声明的数字与PostHog读取值分开保存和展示；
- PostHog能够建立的读数标为 **Measured by PostHog**，无法建立的producer值标为 **Unverified**；
- producer即使在payload里伪造 measured，也不会直接成为PostHog自己的measurement；
- producer headline / denominator与PostHog读数不一致时显示差异；
- 修正click suggestion曾被错误按open rate测量的问题，使target metric与实际读取一致。

PR说明还记录了真实浏览器/local-stack验证：故意提交伪造producer measurement后，保存的evidence仍使用PostHog自己的读取结果，伪造measurement没有被保留成server-attested evidence。

另一条review还指出 **narrow capability != user-grantable capability**：

- [Nakagawa-master capability-boundary review](https://github.com/PostHog/posthog/pull/92252#pullrequestreview-5245587245)

对应的suggestion/action层现在继续在#107802中。当前scout contract仍把“创建suggestion”和“人类approve / publish”分成不同阶段。本页不把successor stack整体归因于Nakagawa-master单独造成。

#107879 / #107795 / #107802于2026-10-02作为同一stack merge。deployment bot记录同一workflow在22:42 UTC到达dev、22:57到达prod-us、23:12到达prod-eu。successor PR正文保留了#92252的stack lineage，但没有再次明确写出 `Nakagawa-master` 名称。

**公开可确认：** 起点review → receiver-owned successor stack → server-side measurement、Measured by PostHog / Unverified、producer measurement非信任化、internal scout-only proposal capability、按version读取outcome → tests/browser verification → merge → dev/prod-us/prod-eu deployment。  

---

## 2. Dream｜把“曾被安全化”与“当前仍有权限使用”分开

**对象：** [tushardhara/dream#12](https://github.com/tushardhara/dream/issues/12) → [PR #28](https://github.com/tushardhara/dream/pull/28)  
**当前状态：** PR #28 merged

公开comment提出：内容曾经被sanitized / approved，并不意味着在actor、recipient、purpose、source lineage或policy发生变化后仍然自动有权继续使用。

- [Nakagawa-master design contribution](https://github.com/tushardhara/dream/issues/12#issuecomment-5651995689)
- [repository owner response](https://github.com/tushardhara/dream/issues/12#issuecomment-5652003584)
- [merged PR #28](https://github.com/tushardhara/dream/pull/28)
- [公开case note](discovery-notes/implementation-case-sanitized-content-is-not-current-authorization.md)

repository owner明确接受了这一设计区分，后续PR加入current rights / lineage revalidation、revocation相关处理和negative tests。

**公开可确认：** comment → owner回应 → code / tests → merge。  

---

## 3. MemberJunction｜把“ID相同”与“有权覆盖”分开

**对象：** [MemberJunction/MJ#4519](https://github.com/MemberJunction/MJ/pull/4519) → [#4496](https://github.com/MemberJunction/MJ/pull/4496) → [#4546](https://github.com/MemberJunction/MJ/pull/4546) → [v6.1.2](https://github.com/MemberJunction/MJ/releases/tag/v6.1.2)  
**当前状态：** merged → LTS backport merged → v6.1.2 released

primary key相同，并不能单独证明migration拥有该row或可以覆盖它。

- [Nakagawa-master contribution](https://github.com/MemberJunction/MJ/pull/4519#issuecomment-5689128135)
- [PR #4519](https://github.com/MemberJunction/MJ/pull/4519)
- [公开case note](discovery-notes/implementation-case-matching-id-is-not-ownership-provenance.md)

公开记录显示：之后有独立review、author对code / tests / documentation的修改、merge、generated migration、LTS backport，以及v6.1.2 release。

MemberJunction的公开certification issue中，还存在一个外部upgrade报告：在包含既有row的database上执行相关migration序列时，没有发生原来的primary-key collision。

- [External 6.1.2 certification report](https://github.com/MemberJunction/MJ/issues/4475#issuecomment-5715684968)

同一份报告也记录了另一个独立regression，因此本页**不**声称v6.1.2整体没有问题。

**公开可确认：** review → 独立确认 → code/tests/docs → merge → backport → release → 针对相关collision条件的外部upgrade report。  

---

## 4. LlamaIndex｜把upstream source identity与local node identity分开保存

**对象：** [run-llama/llama_index#21933](https://github.com/run-llama/llama_index/issues/21933) → [PR #23038](https://github.com/run-llama/llama_index/pull/23038)  
**当前状态：** open / draft / unmerged

issue comment区分了framework-local node identity与upstream document identity。

- [Nakagawa-master comment](https://github.com/run-llama/llama_index/issues/21933#issuecomment-5650957902)
- [third-party PR #23038](https://github.com/run-llama/llama_index/pull/23038)
- [公开case note](discovery-notes/implementation-case-source-identity-vs-local-node-identity.md)

第三方PR明确引用 `Nakagawa-master` 的compatibility contract，并加入保存 `document_id` / `document_name` 的实现与tests，同时不改变local `TextNode.id_` policy。

**公开可确认：** source被明确引用，并进入第三方code / tests。  

---

## 5. MemberJunction｜另一位reviewer独立检查了相同问题

**对象：** [MemberJunction/MJ#4487](https://github.com/MemberJunction/MJ/pull/4487) / [#4524](https://github.com/MemberJunction/MJ/pull/4524)  
**当前状态：** #4487已于2026-09-24 merge；#4524已于2026-09-21关闭且未merge

在#4487中，`Nakagawa-master` review指出aliased re-export compatibility问题。

- [Nakagawa-master review](https://github.com/MemberJunction/MJ/pull/4487#pullrequestreview-5219601735)

之后，另一位reviewer `rkihm-BC` 在自己的formal review中重新检查并解释了同一问题，同时要求对应修正与regression test。

- [independent reviewer confirmation](https://github.com/MemberJunction/MJ/pull/4487#pullrequestreview-5241419422)

在#4524中，同一reviewer明确写道“@Nakagawa-master's point about D is confirmed”，并把自己的checker结果带入review。

- [confirmation on #4524](https://github.com/MemberJunction/MJ/pull/4524#pullrequestreview-5242805347)

之后，两项PR中的相关修正都进入了author实现。#4487现在同时记录named re-export的alias名与source declaration名，并加入regression tests：aliased published data-shape member保持`warn`，未re-export的sibling保持`error`。Nakagawa-master重新检查current head，并在review `5252973190` 中明确关闭了原始finding。#4524中direct `[__mj]` fail-open也已修正，同一位独立reviewer重新执行probe，确认它从false-pass exit 0变成fail-closed exit 1。

- [#4487 closure review](https://github.com/MemberJunction/MJ/pull/4487#pullrequestreview-5252973190)
- [#4524 independent re-verification](https://github.com/MemberJunction/MJ/pull/4524#pullrequestreview-5252195432)

**公开可确认：** 点名独立确认之后又出现author实现/regression tests；#4487还有origin reviewer closure，#4524还有独立执行再验证。  

---

## 6. PostHog｜让推荐理由继续绑定真实source

**对象：** [PostHog/posthog#102550](https://github.com/PostHog/posthog/pull/102550) → [#102686](https://github.com/PostHog/posthog/pull/102686)  
**当前状态：** #102550 merged / deployed；#102686 merged / deployed

`Nakagawa-master` review指出，相同的说明文字不应把 `Code history` 与 `Added by scout` 等不同推荐source合并成看起来相同的依据。

- [Nakagawa-master review](https://github.com/PostHog/posthog/pull/102550#pullrequestreview-5242012853)

maintainer修改了grouping logic、tests和UI stories；#102550已merge到`master`。PostHog公开deploy-status comment记录了dev、prod-us和prod-eu deployment。

- [merged PR #102550](https://github.com/PostHog/posthog/pull/102550)
- [deploy status](https://github.com/PostHog/posthog/pull/102550#issuecomment-5722917557)

之后，同一maintainer在#102686的另一个UI surface中也使用了相同的source-category区分。current head得到独立reviewer `stamphog` 的APPROVED review，并于2026-09-18T15:49:22Z merge。PostHog公开deploy-status记录显示它已部署到dev、prod-us与prod-eu。

- [#102686 external approval](https://github.com/PostHog/posthog/pull/102686#pullrequestreview-5249196997)
- [merged PR #102686](https://github.com/PostHog/posthog/pull/102686)
- [#102686 deploy status](https://github.com/PostHog/posthog/pull/102686#issuecomment-5732760371)

**公开可确认：** 最初的review → code/tests/UI change → merge → deployment；之后相同区分在另一PR中被再次使用，并进一步经过独立approval → merge → dev/prod-us/prod-eu deployment。  

---

## 7. TourCRM｜把当前membership与历史参与事实分开

**对象：** [Alan8893/tourcrm#97](https://github.com/Alan8893/tourcrm/pull/97) → [PR #101](https://github.com/Alan8893/tourcrm/pull/101)  
**当前状态：** follow-up PR #101 merged

review指出：历史attendance应按occurrence本身的参与时间窗口判断，而不是只按现在是否仍然是member判断。

- [Nakagawa-master review](https://github.com/Alan8893/tourcrm/pull/97#issuecomment-5689122153)
- [owner response](https://github.com/Alan8893/tourcrm/pull/97#issuecomment-5691823125)
- [follow-up PR #101](https://github.com/Alan8893/tourcrm/pull/101)

owner把它明确描述为real bug，创建专门follow-up，修改code/tests；之后又根据追加review强化了test fixture，使旧实现会真实失败，最终#101 merge。

**公开可确认：** review → owner确认 → follow-up PR → code/tests → test hardening → merge。  

---

## 8. Clientverse｜把一次approval与一次外部side effect分开

**对象：** [ebyron357/Clientverse-crm#27](https://github.com/ebyron357/Clientverse-crm/pull/27)  
**当前状态：** merged

如果provider已经接受message，但response丢失，把结果当普通失败可能导致重复发送。

- [Nakagawa-master review](https://github.com/ebyron357/Clientverse-crm/pull/27#issuecomment-5690360136)
- [owner response](https://github.com/ebyron357/Clientverse-crm/pull/27#issuecomment-5690677339)
- [merged PR #27](https://github.com/ebyron357/Clientverse-crm/pull/27)

repository owner把它描述为real state-machine defect，并加入 `outcome_unknown`、reconciliation、dispatch idempotency与response-loss regression coverage。

**公开可确认：** review → defect确认 → state-machine/provider-contract/test change → merge。  

---

## 9. Replay｜把historical consent record与current eligibility分开

**对象：** [aferna6-cell/Replay#67](https://github.com/aferna6-cell/Replay/issues/67)  
**当前状态：** issue上确认设计方向被接受；repository code实现未确认

公开comment提出：保留historical consent event，同时独立判断当前是否仍可retain / process / use相关材料。

- [Nakagawa-master contribution](https://github.com/aferna6-cell/Replay/issues/67#issuecomment-5689647722)
- [repository owner response](https://github.com/aferna6-cell/Replay/issues/67#issuecomment-5689719035)

repository owner明确指出source，并把这一设计区分重新表述为自己的protocol设计。

**公开可确认：** comment → owner确认与protocol-level采用。  

---

## 10. Cline｜在delegation approval时让人看到child agent的能力范围

**对象：** [cline/cline#14225](https://github.com/cline/cline/pull/14225)  
**当前状态：** base PR merged；该提案的follow-up实现未确认

`Nakagawa-master` review提出：人在批准delegation时，应能够理解child agent实际获得的capability set。

- [Nakagawa-master review](https://github.com/cline/cline/pull/14225#pullrequestreview-5242232355)
- [external author response](https://github.com/cline/cline/pull/14225#issuecomment-5723653394)

external author点名 `@Nakagawa-master`，认为这一UX比当前行为更好，并表示计划在后续agent-config工作中考虑。

base PR本身已经merge，但这不表示该提案已经实现。

**公开可确认：** 点名review、author明确回应与follow-up意向。  

---


## 11. Local Operator｜防止运行中的agent降低自己的approval gate

**对象：** [damianvtran/local-operator#1282](https://github.com/damianvtran/local-operator/issues/1282) → [PR #1291](https://github.com/damianvtran/local-operator/pull/1291) → [release v0.59.10](https://github.com/damianvtran/local-operator/releases/tag/v0.59.10)  
**当前状态：** PR #1291已merge；v0.59.10已于2026-09-19 release并publish

issue #1282提出：如果一个正在被approval policy约束的agent，可以通过自己可写的配置路径把同一个gate从 `ask` 改为 `auto`，它就可能自己解除人类approval；但同时，明确的人类/operator控制路径仍应保留。

- [issue #1282](https://github.com/damianvtran/local-operator/issues/1282)
- [third-party PR #1291](https://github.com/damianvtran/local-operator/pull/1291)

第三方PR #1291在正文中明确写出 `Closes #1282`，并把live approval-policy变化的source纳入判断。另一个process直接修改config不能降低当前gate，而持有gate的process中的明确operator操作仍有positive-control路径。PR还加入了真实second-process写入regression，以及用于防止agent-facing code伪造trusted settings-write路径的tests。

Nakagawa-master重新按原issue的acceptance boundary检查了current head，并在review中明确记录原security finding已被实现。

- [closure review](https://github.com/damianvtran/local-operator/pull/1291#pullrequestreview-5253448083)

随后#1291被merge，并进入公开release `v0.59.10`。release notes明确列出#1291，并把该变化概括为 **“An agent can no longer weaken the approval gate.”** repository owner还在PR thread记录了publish workflow成功、PyPI提供 `0.59.10`、完成安装，以及在repo外执行 `lop --version` 的smoke check。

- [release v0.59.10](https://github.com/damianvtran/local-operator/releases/tag/v0.59.10)
- [release / publish / installed-smoke record](https://github.com/damianvtran/local-operator/pull/1291#issuecomment-5745312290)

**公开可确认：** issue → 明确close该issue的第三方PR → code/tests → 多轮review/remediation → 原issue侧closure review → merge（`b1fc1f42`）→ release notes收录 → package publication → installed smoke。  

---


### 后续：同一authority边界继续进入独立的control-plane实现

#1291关闭config-file路径后，`Nakagawa-master` 又把剩余的control-plane边界独立成 [issue #1310](https://github.com/damianvtran/local-operator/issues/1310)：同一OS uid下运行的model-authored subprocess，不应仅凭该uid可读的control credential，就把约束自己的gate从 `ask → auto`，或批准自己被park的approval request。

repository owner独立复现了该问题，并公开记录 **“confirmed, real, and being fixed”**、**“it named the right boundary.”** 独立复现还修正了原诊断：真正可达的sink是 `slash_result` 而不是最初issue所写的 `slash`；同时owner独立发现了更强的兄弟路径 `approval_answer(approved=True)`。

- [owner reproduction / determination](https://github.com/damianvtran/local-operator/issues/1310#issuecomment-5740547291)
- [third-party implementation PR #1324](https://github.com/damianvtran/local-operator/pull/1324)

PR #1324实现per-session operator capability、connection-bound proof、共同pre-dispatch guard，以及明确的negative/positive/tightening controls，并经历多轮独立review、QA、design和UX remediation。Nakagawa-master重新核对原issue的5项acceptance条件，并对原#1310边界记录了origin-side closure。PR #1324随后于2026-09-21 merge（merge commit `dca24232392e`）。

- [origin-side closure review](https://github.com/damianvtran/local-operator/pull/1324#pullrequestreview-5257968951)

同日稍后，release [v0.61.11](https://github.com/damianvtran/local-operator/releases/tag/v0.61.11) 明确收录#1324。release notes把该变化记录为：运行中的session不能再通过control plane扩大自己的approval gate，并同时记录merged head上的review / QA / design / UX rounds与green CI。

**该follow-up公开可确认：** origin issue → 第三方独立复现 → 修正origin诊断 → 独立发现更强sibling bypass → 第三方实现 → 多轮独立remediation → origin-side closure → merge → release notes收录。  


### 跨receiver跟进：AI-News更新了面向读者的文章与编辑工具

2026-09-27，`Nakagawa-master` 在 AI-News 的草稿PR #111中指出：该站此前公开的 `agent-self-authorization-approval-gate-2026` 仍把 #1310 / #1324 写成未解决状态，但control-plane路径已经merge并进入v0.61.11。

- [Nakagawa-master在AI-News #111上的follow-up](https://github.com/022740mix-spec/AI-News/pull/111#issuecomment-5853890886)
- [AI-News receiver response](https://github.com/022740mix-spec/AI-News/pull/111#issuecomment-5854722227)
- [AI-News PR #135](https://github.com/022740mix-spec/AI-News/pull/135)

AI-News随后自行核对了local-operator的Git历史、Issue状态和release notes。PR #135更新了文章正文、表格、摘要、primary source状态说明，并加入v0.61.11作为出典。同时，它还为编辑脚本 `update-article.mjs` 增加了 `updatePrimarySources`，使外部PR/Issue状态变化时可以同步更新出典说明，避免正文已经更新而出典栏仍保留旧状态。PR #135已于2026-09-27 merge（merge commit `2625b150eb2aa761ab47c475ef76ce33ddfbd3ac`）。

文章保留了原有区分——“可逆”不等于“安全”，authentication / capability / authority / human approval是不同层——同时把两条Local Operator路径的事实状态更新为均已修复并release。

**公开可确认：** Nakagawa-master状态更新follow-up → receiver侧重新核对一次记录 → 面向读者的正文/表格/摘要/出典更新 → editorial update tool变更 → merge。  
**参与者及实现：** AI-News 的公开记录注明使用 Claude Code 辅助生成内容；该项目接收方完成文章修订与编辑工具的实现，并合并了相关PR。具体改动与出典链接均可直接查看。

## 12. MemberJunction｜在保护row内容之后，把剩余row identity边界继续推进到第二个work item

**对象：** [MemberJunction/MJ#4595](https://github.com/MemberJunction/MJ/pull/4595) → [issue #4610](https://github.com/MemberJunction/MJ/issues/4610)  
**当前状态：** #4595已merge → LTS #4712已merge／收录于v6.1.4。另一项限定row-key泄露的修复[#5242](https://github.com/MemberJunction/MJ/pull/5242)于2026-10-14 merge；[LTS移植#5696](https://github.com/MemberJunction/MJ/pull/5696)仍OPEN。原本要求更完整行级权限控制的[#4610](https://github.com/MemberJunction/MJ/issues/4610)仍OPEN。

PR #4595默认停止在cache-invalidation broadcast中携带完整row内容。随后 `Nakagawa-master` 的review进一步区分了另一个尚未关闭的边界：即使没有 `recordData`，session仍可能看到其他row的stable primary key与mutation timing。

- [Nakagawa-master row-identity review](https://github.com/MemberJunction/MJ/pull/4595#pullrequestreview-5253531713)
- [Nakagawa-master 两层拆分follow-up](https://github.com/MemberJunction/MJ/pull/4595#issuecomment-5737565146)
- [第三方实现/carry回应](https://github.com/MemberJunction/MJ/pull/4595#issuecomment-5737603820)
- [follow-up issue #4610](https://github.com/MemberJunction/MJ/issues/4610)

PR author明确采用了这一两层拆分：commit `293b9b40` 实现entity-level permission filter；同时没有通过弱化regression来假装row-level问题已经解决，而是把更强的row-level disclosure问题单独建立为#4610。#4610正文明确说明其framing主要来自 `@Nakagawa-master` 的review，并保留“同一entity权限、但row visibility互相分离”的强acceptance test。

随后在#4610中，又公开给出了把该边界映射到MemberJunction既有ClassFactory扩展机制的具体实现形状，以保持per-subscriber hot path为同步、无I/O。

- [#4610 implementation-shape contribution](https://github.com/MemberJunction/MJ/issues/4610#issuecomment-5739586260)

此后，#4595 又以 [PR #4712](https://github.com/MemberJunction/MJ/pull/4712) backport到 `lts/6.1`。#4712正文明确说明它是#4595的backport，并同时带入 `recordData` allowlist与**按entity-level read permission过滤delivery**的实现。公开记录因此可以追到：review之后新增的第一层保护不仅留在开发主线，也进入了LTS release line。

6.1.3 certification把该backport列为security **cert-blocker**。#4712以merge commit `f0baf68415e0` 进入LTS，随后正式 [v6.1.4 release](https://github.com/MemberJunction/MJ/releases/tag/v6.1.4)（draft=false / prerelease=false；2026-09-24 23:53 UTC公开）明确列出#4712。v6.1.4 release notes也记录：cache-invalidation events不再默认把row data发给所有client，需要row内容的consumer改为经signed-in user的read path重新读取。

**新的接收方独立实施与验证（2026-10-14）：** 开发方在[issue #5241](https://github.com/MemberJunction/MJ/issues/5241)再次明确了row-key泄露问题，并合并[PR #5242](https://github.com/MemberJunction/MJ/pull/5242)：对只能通过row-level security过滤读取的订阅者，通知不再包含 `PrimaryKeyValues` 与 `RecordData`，而是通过whole-entity invalidation维持缓存一致性。另一位开发者通过[真实WebSocket、两种权限的用户进行对照测试](https://github.com/MemberJunction/MJ/pull/5242#issuecomment-6051805014)，验证受限用户收不到record key、非受限用户仍能收到。该修复经过实现、测试、review，并以 `5aae20c2` merge。旧版本的[#5696](https://github.com/MemberJunction/MJ/pull/5696)已实施和测试，目前尚未merge。

**来源归属与未完成范围：** #4610作者明确指出，其问题框架主要来自 `@Nakagawa-master` 的先前review；这是独立于作者自述的Origin引用证据。但目前不能证明#5241/#5242的作者直接阅读并据此实施了该review，因此新修复应作为**同一具体问题上的接收方实现成果**，而不是自动归因于直接采纳。#5242缩小的是row-filtered用户收到stable record key的范围；entity级变更事件与 `Timestamp` 仍可能传递。#4610要求的逐行授权判断、非授权用户不能得知行的变更时刻等更完整条件尚未整体实现。旧系列移植的release及真实用户使用规模也尚未验证。

**公开可确认：** review → 第三方code/test变化及明确Origin归属 → #4595 merge → 后续更强问题独立立项 → #4712 LTS merge／v6.1.4发布 → 另一个开发者实施#5242的row-key限定修复、真实WebSocket对照验证并merge。  

---

## 13. Waves Customer Portal｜移除已变得不安全的estimate CTA，同时保留付款凭证

**对象：** [wavespestcontrolfl/waves-customer-portal#4608](https://github.com/wavespestcontrolfl/waves-customer-portal/pull/4608)  
**当前状态：** merged（2026-09-19）

该PR加入了delivery-time estimate-link guard，以及针对付款receipt的rewrite policy：当estimate CTA已经不应再暴露时，应删除危险CTA，但仍然发送付款凭证本身。

`Nakagawa-master` review发现rewrite路径与refusal guard的link识别词汇不一致。refusal guard会识别这样一种short code：它不是直接属于estimate entity，但其 `target_url` 指向estimate link；而 `rewriteWithheldEstimateLinks()` 当时只rewrite `entity_type='estimates'` 的short code。于是同一种link可能“能被判定为不安全，却不能被安全转换”，最终反而阻断付款receipt。

- [Nakagawa-master review](https://github.com/wavespestcontrolfl/waves-customer-portal/pull/4608#pullrequestreview-5254456120)

该review之后的commit `029ae44d53` 明确补上了 `target_url` short-link rewrite路径。当前已merge的实现同时处理直接estimate short code，以及其他short code whose `target_url` embeds an estimate link；它移除危险literal link、保留receipt，并记录被rewrite的estimate id。PR最终以 `5cecd7627b70d739d7feaf6f45fd784b5741efc3` merge。

**公开可确认：** review → 与该short-link mismatch直接对应的code/test修改 → merge。  

---

## 14. UpGrade｜把仅存在于UI的delete规则carry成backend authority work item

**对象：** [CarnegieLearningWeb/UpGrade#3323](https://github.com/CarnegieLearningWeb/UpGrade/pull/3323) → [issue #3326](https://github.com/CarnegieLearningWeb/UpGrade/issues/3326)  
**当前状态：** #3323 于 **2026年11月2日合并至 dev**（[提交 b5ce4805](https://github.com/CarnegieLearningWeb/UpGrade/commit/b5ce4805a8edf3685b270fdd3b105a2234681125)）；**独立的后端删除授权修复 #3326 仍未实现**。

`Nakagawa-master` review确认：frontend的delete permission matrix并没有在backend被作为真正authority强制执行。在被review的branch中，即使UI隐藏Delete，已认证的Reader仍可直接调用single/batch破坏性API。

- [Nakagawa-master review](https://github.com/CarnegieLearningWeb/UpGrade/pull/3323#pullrequestreview-5249193998)
- [第三方author回应](https://github.com/CarnegieLearningWeb/UpGrade/pull/3323#issuecomment-5732584639)
- [follow-up issue #3326](https://github.com/CarnegieLearningWeb/UpGrade/issues/3326)
- [#3326 implementation-shape contribution](https://github.com/CarnegieLearningWeb/UpGrade/issues/3326#issuecomment-5740003355)

PR author明确点名 `@Nakagawa-master`，确认delete routes一直没有role enforcement，并创建#3326，使single与batch deletion共同执行同一套role matrix和state rules。

随后在#3326中，又把这一work item具体映射到current branch：mutation前对current locked target state执行一个shared backend deletion policy，并把policy refusal与operational deletion failure分开。

**必须区分两个结果：** 独立开发团队合并了#3323批量删除功能；这**不表示**#3326的服务器端删除授权漏洞已解决。安全规则代码、拒绝删除测试、正式发布及实际损害防止均未证实。

**公开可确认：** review → author确认/重述 → 保留该边界的专门child work item → source-level implementation guidance。  

---

## 15. FieldGIS Reference｜把历史PASS记录束成一次性的activation snapshot

**对象：** [lundus88/fieldgis-reference#273](https://github.com/lundus88/fieldgis-reference/issues/273) → [PR #288](https://github.com/lundus88/fieldgis-reference/pull/288) → [PR #289](https://github.com/lundus88/fieldgis-reference/pull/289) → [PR #290](https://github.com/lundus88/fieldgis-reference/pull/290) → [PR #291](https://github.com/lundus88/fieldgis-reference/pull/291)  
**当前状态：** #288 / #289 / #290 / #291均已merge（2026-09-20确认）

`Nakagawa-master` 的公开comment区分了“历史PASS证据存在”和“当前有权activate商业系统”。该comment提出，把exact artifact、review证据、business/licence证据、Preview identity、provider/configuration fingerprint、policy version、decision time以及失效/重新验证规则绑定进一个activation snapshot。

- [Nakagawa-master contribution](https://github.com/lundus88/fieldgis-reference/issues/273#issuecomment-5737805962)

随后，第三方PR #288加入了single-use的 `LDS_ACTIVATION_SNAPSHOT.json`、fail-closed validator和专用CI。PR正文明确写出 **“Evidence existence is not activation authority”**，并要求material input发生变化时使snapshot失效、让launch回到HOLD。

- [PR #288](https://github.com/lundus88/fieldgis-reference/pull/288)
- [独立review approval](https://github.com/lundus88/fieldgis-reference/pull/288#pullrequestreview-5254772097)
- [merge commit `f0aeaf7c`](https://github.com/lundus88/fieldgis-reference/commit/f0aeaf7c381488d5a38f21753d2043cf11f235ae)

后续公开工作继续把同一个activation-snapshot authority model用于更多商业subcontext。PR #289把domain/email readiness绑定进该模型并merge；PR #290在继续保留明确HOLD边界的同时加入email-provider selection并merge；PR #291记录subscription完成证据，同时仍把DNS、mailbox ownership、Production和public launch放在独立HOLD gate之后。公开记录因此显示，这个current-authority区分并未停留在单一implementation PR。

- [PR #289](https://github.com/lundus88/fieldgis-reference/pull/289)
- [PR #290](https://github.com/lundus88/fieldgis-reference/pull/290)
- [PR #291](https://github.com/lundus88/fieldgis-reference/pull/291)

不过，merge后重新读取current `main` 仍可确认#289 review指出的三项旧fail-closed检查尚未恢复：stale-state rejection、ordered activation-sequence validation，以及preview visual/workflow QA validation。因此，model被继续复用/merge与这些review finding是否已经实现必须分开记录。

- [要求恢复被删除fail-closed检查的review](https://github.com/lundus88/fieldgis-reference/pull/289#pullrequestreview-5254935377)
- [merge后确认current main仍存在三项regression的follow-up](https://github.com/lundus88/fieldgis-reference/issues/289#issuecomment-5740198762)

**公开可确认：** 公开comment → 第三方governance实现 → 独立review approval → merge → 同一current-authority model继续用于domain/email readiness、provider selection和subscription evidence。  

---

## 16. LlamaIndex｜不要让cache hit用历史node identity替换当前run的identity

**对象：** [run-llama/llama_index#23003](https://github.com/run-llama/llama_index/pull/23003) → [issue #23083](https://github.com/run-llama/llama_index/issues/23083)  
**当前状态：** PR #23003 open；issue #23083 open / maintainer contract decision pending

PR #23003是一个focused fix，用于修复ingestion cache中“不同document具有相同content时共享cache key并可能返回错误 `ref_doc_id`”的问题。

`Nakagawa-master` review指出，在这个focused fix之后generic transformation cache仍存在更广的contract边界。对于具有SOURCE relationship的intermediate node，新key可以有意忽略当前chunk `id_`，但cache仍会返回完整的transformed `BaseNode` list。因此，两个source/content相同但current identity不同的chunk，可能复用包含早期run identity的output。

- [Nakagawa-master review](https://github.com/run-llama/llama_index/pull/23003#pullrequestreview-5219816814)
- [第三方author回应](https://github.com/run-llama/llama_index/pull/23003#issuecomment-5694376083)
- [专门follow-up issue #23083](https://github.com/run-llama/llama_index/issues/23083)

PR author用自己的话明确确认了剩余collision，并认为generic cache semantics不应在这个focused PR里由author单方面决定，而应交给maintainer进行明确contract decision。issue #23083因此保留了两个coherent方向：

```text
full-node transformation cache
vs
content-stable payload reuse
```

并保留了一个regenerated-chunk-id regression，使该contract选择可以被实际测试。

**公开可确认：** review → 第三方明确确认/重述 → 专门maintainer-level work item。  

---

## 17. Publications｜把可逆性与authority增加分开，并在另一份文档中继续复用

**对象：** [kishibashi3/publications#52](https://github.com/kishibashi3/publications/pull/52) → [PR #57](https://github.com/kishibashi3/publications/pull/57) → [PR #58](https://github.com/kishibashi3/publications/pull/58)  
**当前状态：** #57 merged / 已确认GitHub Pages反映；#58 merged / 同一独立作者在别的文档中复用；#71于2026-10-31正式merged并保留D8；第5章后续来源与实装追记#103于2026-10-12正式merged

PR #52中的 `Nakagawa-master` review区分了“操作可以撤回”与“该操作是否扩大同一主体未来可以做什么”：

```text
reversible
!=
authority-neutral
```

该review提出：受约束主体本身不应成为放宽自身约束的authority source；loosening与tightening不必使用对称的approval规则。

- [Nakagawa-master review on #52](https://github.com/kishibashi3/publications/pull/52#pullrequestreview-5258131687)
- [第三方author重述](https://github.com/kishibashi3/publications/pull/52#issuecomment-5746627251)

receiver把这一点重新解释为正文缺失的独立设计轴，并建立PR #57。该PR明确把PR #52的 `@Nakagawa-master` review写为起点，并增加第6个结构条件：**“自己权限固定——受约束的一方不能自行放宽自己的约束。”**

- [PR #57](https://github.com/kishibashi3/publications/pull/57)
- [merge commit `4d32ec58`](https://github.com/kishibashi3/publications/commit/4d32ec58d5cbf1c904c432552e114c144186c064)
- [GitHub Pages deployment](https://github.com/kishibashi3/publications/actions/runs/35506196582)
- [已merge的reader-facing chapter](https://github.com/kishibashi3/publications/blob/main/docs/ai/agent-design/chapter-05.ja.md)

之后，这一区分又成为receiver内部另一份文档的整合条件。在PR #58中，receiver侧reviewer发现原有D4/D7与#57中新merge的条件发生冲突，因此提出独立的D8“自己权限固定”。writer采用该修改，后续review给出LGTM，PR #58随后merge。

- [#58 reviewer carry into D8](https://github.com/kishibashi3/publications/pull/58#issuecomment-5749116909)
- [D8 implementation commit](https://github.com/kishibashi3/publications/commit/e524c71d9f01045f4c8dac60a8ee8bb45a3198c4)
- [#58 re-review](https://github.com/kishibashi3/publications/pull/58#issuecomment-5749456249)
- [#58 merge commit `36e4c5df`](https://github.com/kishibashi3/publications/commit/36e4c5df963e2b3645c7591d8cb933c4f36e48e0)

随后，该独立作者于2026年10月31日正式合并体系重组PR #71，在后续设计原则中继续保留D8“自己权限固定”。此外，作者于2026年10月12日合并第5章后续补充PR #103，保留2026年9月20日当时的原始记载，同时注明Local Operator #1310后来由另一位开发者通过PR #1324实现并进入v0.61.11。章节保留对 @Nakagawa-master 的明确来源链接。可以核实的是第三方作者自身的采用、合并和署名溯源；实际读者人数及新的独立用户采用仍需另行观察。

- [PR #71｜后续文档体系重组](https://github.com/kishibashi3/publications/pull/71)
- [PR #71 独立作者的正式合并提交](https://github.com/kishibashi3/publications/commit/14c67e349d5b1c7a5c0907efed6fda4cc186b9be)
- [PR #103 第5章追加来源与后来实现、发布的真实状态，已合并](https://github.com/kishibashi3/publications/pull/103)

**第三方AI技能中的实际延伸（2026-10-31核实）：** 同一外部作者通过[issue #81](https://github.com/kishibashi3/publications/issues/81)及[已合并PR #125](https://github.com/kishibashi3/publications/pull/125)（[merge commit](https://github.com/kishibashi3/publications/commit/f502a469ced9a406b39c71ff6e5504d470ef5d6a)），在其自行维护的[Claude Code `agent-design` skill](https://github.com/kishibashi3/publications/blob/main/plugins/thinking-shelf/skills/agent-design/SKILL.md)中加入了对“审批模式、allowlist、credential、自我放宽权限”等问题的章路由，要求读取第5章条件6，并把“受约束者不能自行批准放宽自身约束”写进设计原则。这是**同一receiver将已采纳的文章条件扩展到可选AI技能的发现/判断路径**，并非新受众或所有原典被采用的证明。作者[自己的审查](https://github.com/kishibashi3/publications/pull/125#issuecomment-6519048300)明确表示四个真实问题输入的技能路由还没有进行端到端验证；实际安装、独立AI回答、Nakagawa canonical Parent的直接阅读和引用、广泛人类影响均未证实。

**公开可确认：** 保留origin的review → 第三方重述 → 专门的reader-facing正文实现 → merge / Pages反映 → 在同一receiver的另一份文档中作为一致性条件继续复用 → merge → 在后续体系重组中正式合并并保留D8 → 作者再度合并第5章的来源、实现与发布事实补充。  

---
## 18. PostHog｜把反复agent的批准绑定到人类实际看过的instructions

**起点review对象：** [PostHog/posthog#101991](https://github.com/PostHog/posthog/pull/101991)  
**当前实现surface：** [PostHog/posthog#106435](https://github.com/PostHog/posthog/pull/106435)  
**当前状态：** #101991 于2026-09-25因拆分stack而 closed / unmerged；reviewed-instructions UI 已延续到 replacement stack #106435（open draft）

该PR可以把一次对话变成每周运行等反复scout。较早实现中，card会显示名称、短说明、cadence和destination，但每次schedule真正执行的model-authored `scout.body` 在create之前并不会展示给人，也不能编辑。

`Nakagawa-master` review提出了这个边界：

```text
approval of a summary
!=
approval of hidden recurring instructions
```

- [Nakagawa-master review](https://github.com/PostHog/posthog/pull/101991#pullrequestreview-5235367516)

之后的第三方commit `244ff417` 明确写道，scheduled agent此前是从“user never saw”的instructions创建的。该commit在card中加入可编辑的instructions field，create时使用人类实际review / edit后的 `scoutBody`，并加入regression test保证edited value真正进入creation input。

- [implementation commit `244ff417`](https://github.com/PostHog/posthog/commit/244ff417b3b5228779a8b904035a881bc05cdff5)
- [original PR split notice](https://github.com/PostHog/posthog/pull/101991#issuecomment-5826739764)
- [replacement stack layer #106435](https://github.com/PostHog/posthog/pull/106435)

该commit没有把 `Nakagawa-master` review写成唯一原因。因此可确认的范围是：review之后，出现了与所指出批准边界相匹配的第三方实现变化。

**公开可确认：** review → 第三方code / UI / test变化；人类看到的instructions现在与创建反复agent时使用的value绑定。原PR被拆成8层stack后，#106435 的公开说明仍明确写着：drafted instructions 会在可编辑field中展示，让user批准实际将运行的scout内容，因此具体机制已延续到当前stack。  

---

## 19. DAIR Prompt Engineering Guide｜把content classification与action authority分开

**对象：** [dair-ai/Prompt-Engineering-Guide#757](https://github.com/dair-ai/Prompt-Engineering-Guide/pull/757)  
**当前状态：** open / unmerged；已有第三方author implementation commit

该PR新增一个面向读者的teaching page，对post / comment进行分类，并把分类映射到comment、react或skip等下游action。

`Nakagawa-master` review指出两个边界：

```text
untrusted content
!=
classifier应该服从的instructions

content classification
!=
执行下游action的current authorization
```

- [Nakagawa-master review](https://github.com/dair-ai/Prompt-Engineering-Guide/pull/757#pullrequestreview-5280350258)

第三方author在公开thread中明确同意这两点，并push了follow-up commit `4a5334a`。commit message本身写明 **“Two hardenings from @Nakagawa-master's review on #757.”**

- [third-party author response](https://github.com/dair-ai/Prompt-Engineering-Guide/pull/757#issuecomment-5783121174)
- [implementation commit `4a5334ab`](https://github.com/dair-ai/Prompt-Engineering-Guide/commit/4a5334ab0ea82e97c122d53a78a6162d8e56e6b9)

该commit把interpolated fields明确隔离为untrusted data，并加入独立的second-stage action gate与regression case，使content label不会直接成为execution authority。

在这一案例中，**接收方自己的commit明确指出两项具体改进来自 `@Nakagawa-master` 的review**。读者可沿着独立开发者的代码和测试，追溯这一结构性判断如何进入第三方教材。

**公开可确认：** review → 第三方明确同意/重述 → implementation commit明确把两个hardenings指向该review → reader-facing teaching artifact发生具体修改。  

---

## 20. TourCRM｜不要让当前参与资格改写历史出席事实

**对象：** [Alan8893/tourcrm#97](https://github.com/Alan8893/tourcrm/pull/97) → [PR #101](https://github.com/Alan8893/tourcrm/pull/101)  
**当前状态：** #97 merged / #101 merged

PR #97中，Attendance row本身虽然会被保留，但read / correction路径仍然用“此人现在是否还是participant”作为条件。因此participation结束以后，已经完成的occurrence可能把该人从历史roster和denominator中移除，已有的historical Attendance row也可能无法继续修正。

`Nakagawa-master` comment明确提出：

```text
current roster
!=
historical occurrence roster
```

并建议根据occurrence自身发生时的历史时间窗，而不是今天的membership状态来判断participation。

- [Nakagawa-master comment on #97](https://github.com/Alan8893/tourcrm/pull/97#issuecomment-5689122153)

receiver commit `b6da0eb8` 把 `has_participation()` 与 `list_attendance()` 的recurring roster路径从 `now()` 改为occurrence的 `[starts_at, ends_at)` window overlap。commit message明确写出 **“Addresses PR #97 review feedback (Nakagawa-master).”**

- [implementation commit `b6da0eb8`](https://github.com/Alan8893/tourcrm/commit/b6da0eb880d474c7e8322f2b2da8bef02a64e1f6)

之后PR #101为该修复增加regression。第二个 `Nakagawa-master` comment指出，这些新tests本身受wall clock影响：fixture occurrence位于未来，所以在真实日期跨过fixture之前，旧实现也可能通过这些tests。

- [Nakagawa-master regression-evidence comment on #101](https://github.com/Alan8893/tourcrm/pull/101#issuecomment-5691884921)

receiver随后加入 `_PAST_START`，让旧 `now()` predicate与occurrence-overlap predicate无论测试在哪一天运行都确定性地产生不同结果，并验证暂时恢复旧实现会让3个regression全部失败。commit `568c8fec` 同样明确写出 **“Addresses PR #101 review feedback (Nakagawa-master).”**

- [test-evidence commit `568c8fec`](https://github.com/Alan8893/tourcrm/commit/568c8fecbbcb56297deb385ea34c8bb61a2839e5)
- [Nakagawa-master re-review confirming the wall-clock weakness is resolved](https://github.com/Alan8893/tourcrm/pull/101#pullrequestreview-5219832326)

两个PR均已merge。这个case中，receiver侧commit对具体implementation correction与regression-evidence correction都明确保留了 `Nakagawa-master` review feedback的source relation。

**公开可确认：** historical-state boundary review → receiver implementation commit明确标注review来源 → 第二次review指出proof tests的弱点 → receiver修正test并同样明确标注review来源 → merge。  

---

## 21. MemberJunction｜export alias并不意味着底层声明对外部consumer不可达

**对象：** [MemberJunction/MJ#4487](https://github.com/MemberJunction/MJ/pull/4487)  
**当前状态：** merged（2026-09-24）

PR #4487引入大规模TypeScript naming-conventions gate，用于判断哪些member可以在不破坏外部consumer的前提下安全rename。

`Nakagawa-master` review指出named re-export中的一个兼容性边界。假设：

```ts
export { ChatParams as PublicChatParams } from "./shape.js"
```

public-symbol collector只记录alias `PublicChatParams`，而finding使用声明名 `ChatParams`。这样gate可能错误地认为该data-shape member不是public，从而把它归入可自动rename的 `error`。但interface member没有runtime object，无法像class member那样留下兼容stub，所以这种误分类可能破坏外部consumer。

- [Nakagawa-master review](https://github.com/MemberJunction/MJ/pull/4487#issuecomment-5219601735)

之后另一位第三方reviewer独立复核并明确写道：**“The aliased re-export hole Nakagawa-master reported on 2026-09-16 is still open.”**

- [independent reviewer confirmation](https://github.com/MemberJunction/MJ/pull/4487#issuecomment-5241419422)

receiver commit `dfd4588d` 修改collector，同时保留named re-export的alias与source declaration name，并加入regression：通过alias发布的data-shape member保持 `warn`；同一文件中并未re-export的sibling type仍保持 `error`。receiver自己的commit message明确写出 **“Reported by Nakagawa-master on 2026-09-16.”**

- [implementation commit `dfd4588d`](https://github.com/MemberJunction/MJ/commit/dfd4588d798b68b982f2554295a0d4d3afb005c2)
- [Nakagawa-master focused re-check](https://github.com/MemberJunction/MJ/pull/4487#issuecomment-5252973190)

后续review再次确认该required finding已修复，PR #4487于2026-09-24 merge。

**公开可确认：** Nakagawa review → 独立第三方reviewer再次确认同一hole → receiver commit明确以Nakagawa-master为report来源并修改code/test → focused re-check → 后续review确认 → merge。  

---

---

## 22. Qwen Code｜付费 Batch API 的批准边界

**对象:** [QwenLM/qwen-code#12492](https://github.com/QwenLM/qwen-code/pull/12492)  
**当前状态:** PR 已合并，并于 2026-09-26 JST 随 Qwen Code v0.24.6 发布 / #12825 已记录receiver真实Batch使用 / merge commit `c3a4058a0c72`

[Nakagawa-master 的公开评论](https://github.com/QwenLM/qwen-code/pull/12492#issuecomment-5817569552) 区分了批准 `qwen batch run` 与批准实际计费的具体 batch snapshot。方案把 exact item set、frozen settings 与 cost estimate 绑定到 canonical digest，并把后续实质变化视为旧批准失效。

第三方开发者 `yiliang114` 按来源采纳了这一提案，并在 `3d06e1ad8e` 中实现 preview、snapshot digest、提交前重新校验和回归测试。作者说明这是对完整提案的较轻量实现。

- [third-party response](https://github.com/QwenLM/qwen-code/pull/12492#issuecomment-5817836928)
- [adoption response](https://github.com/QwenLM/qwen-code/pull/12492#issuecomment-5818159716)
- [implementation commit `3d06e1ad8e`](https://github.com/QwenLM/qwen-code/commit/3d06e1ad8e749c647a2eb5d447b867fc50955a13)
- [maintainer verification at head `206a444b`](https://github.com/QwenLM/qwen-code/pull/12492#issuecomment-5836312195)
- [merge commit](https://github.com/QwenLM/qwen-code/commit/c3a4058a0c7207de7b421e9da0622a9ec890dbad)
- [Qwen Code v0.24.6 release](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.6)

作者在 `56f06075b3` 修复了维护者要求的三个合并前问题，并在 `206a444b30` 处理另外两个建议。当前 head 的 Qwen Code CI（run 43130）与 TUI parity（run 3993）均通过。维护者判断 `206a444b` 可合并；PR 于 2026-09-26 JST 合并，并于同日随 v0.24.6 发布。非阻塞 follow-up 仍记录在 [#12707](https://github.com/QwenLM/qwen-code/issues/12707)。

发布后，同一receiver/collaborator `yiliang114` 在 [issue #12825](https://github.com/QwenLM/qwen-code/issues/12825) 中公开记录了v0.24.6的真实使用：通过 `/batch-api` executor向DashScope Batch提交9份公开Markdown文档翻译任务，并记录dry-run → `--expect` → `collect --wait` 路径、具体batch job id以及重复输出证据。这确认了**发布后的receiver真实运营使用**，但不代表独立外部用户采用或用户规模。

**公开记录可确认:** 有来源归属的第三方采纳、提议的批准边界实现、PR 合并与发布，以及同一receiver对v0.24.6的真实Batch使用。更早 PR head 上也有真实付费使用记录。  
**尚不能确认:** 独立外部用户的生产采用或用户规模、广泛读者传播，或对完整理论体系的认可。不会把整个 PR、后续修正或 release 归为 Nakagawa-master 单独成果。


---


## 23. AI-News｜在持续编辑验证中区分URL数量与独立证据root数量

**对象：** [022740mix-spec/AI-News#124](https://github.com/022740mix-spec/AI-News/issues/124) → [PR #131](https://github.com/022740mix-spec/AI-News/pull/131)  
**当前状态：** receiver明确采用 → 持久编辑规则于2026-09-25合并 → 多个后续reader-facing publication cycle继续实际使用该规则（确认至2026-10-01 JST）

在issue #124中，`Nakagawa-master` 提议把URL数量与**独立证据root数量**分开。该提案区分一次资料、独立观察、派生/转载以及lineage不明，而不是把 `url_count` 直接当成 `evidence_root_count`。

repository owner明确回复 **“採用します”（采用）**，并创建PR #131。receiver解释，原有L2/L3会验证“信息是否存在于来源中”，但没有检查多个来源是否真正独立。receiver同时明确区分因果关系：此前的GLM-5.3文章与#124无关，**这次规则修改本身则是因为issue #124而进行的**。

- [receiver adoption / rationale](https://github.com/022740mix-spec/AI-News/issues/124#issuecomment-5823549498)
- [merged rule PR #131](https://github.com/022740mix-spec/AI-News/pull/131)
- merge commit `800e53e8d5579cfe061f39ede01ac7b8b68877d6`

PR #131于2026-09-25T08:42:13Z merge，把这一区分写入repository持续使用的 `CLAUDE.md` 编辑规则。

随后main branch上的Claude Sonnet 5.5文章提供了新的reader-facing recurrence。commit [`e5b11d79...`](https://github.com/022740mix-spec/AI-News/commit/e5b11d79d1b9c4925758e0bad066e7bc03b3e5f3)（2026-09-28T21:43:55Z）把文章发布到main article data、Atom feed与sitemap；其“确认状况”明确区分：

- 已直接到达并核验的一次资料；
- Anthropic自身测量与独立第三方复现；
- Artificial Analysis评估的具体上下文；
- 无法到达的system card，并明确标记为未读；
- 设置不一致、不能直接比较的benchmark数据。

这比draft层的reuse更强：merge后的规则已经在接收方项目、reader-facing公开面中反复运作。

这一规则在2026-09-30 UTC的新一轮公开文章中继续由receiver自行复用：

- [PR #152](https://github.com/022740mix-spec/AI-News/pull/152) 把一个一次资料root与共享同一root的多个二次报道分开，并因官方changelog无法确认而没有把 `2.1.277以后` 的版本说法写成事实。
- [PR #153](https://github.com/022740mix-spec/AI-News/pull/153) 明确记录一次资料 / 独立观察 / 派生来源的root数量，保留“未确认独立第三方验证”的边界，把Google自报benchmark与独立复现分开，并没有把版本/条件不可比较的数值强行加入全站model comparison。
- 两个PR均于2026-09-30T23:49Z / 23:51Z merge进入main article data、feed与sitemap。

这说明receiver不是只在源issue里同意一次，而是在自己的后续公开生产流程中反复使用该规则。后续文章本身没有再次明确写出Nakagawa Master来源，因此这里不把它算作新的对Nakagawa Master来源的再次明确引用。

**公开可确认：** 保留Origin的提案 → receiver明确采用并说明因果关系 → 持久规则merge → 后续main/feed/sitemap公开文章继续实际运用evidence-lineage区分。  

---

## 24. LlamaIndex｜把line overlap的前进条件与default启用影响落实到第三方PR

**对象:** [run-llama/llama_index#23027](https://github.com/run-llama/llama_index/issues/23027) → [PR #23029](https://github.com/run-llama/llama_index/pull/23029)  
**当前状态:** 已有第三方code/tests/docs修改；PR仍open且未merge；repository CI green尚未确认

在issue #23027中，`Nakagawa-master` 对CodeSplitter的line overlap提出了三个明确边界：

- constructor应拒绝不满足 `0 <= chunk_lines_overlap < chunk_lines` 的配置；
- `chunk_lines` 应限制包含overlap在内的最终输出chunk；
- 如果历史上未生效的default `chunk_lines=40` 开始生效，应明确migration/re-index影响，因为chunk boundaries、node ids、embeddings和persisted indexes都可能变化。

issue reporter明确表示 **“These are the right boundaries to pin down.”**

- [issue discussion](https://github.com/run-llama/llama_index/issues/23027)

随后在PR #23029中，`Nakagawa-master` 进一步指出候选实现尚未拒绝 `overlap >= chunk_lines`，并指出启用default属于可观察的migration行为。

- [Nakagawa-master PR comment](https://github.com/run-llama/llama_index/pull/23029#issuecomment-5652061794)

PR author公开回复 **“Addressed the outstanding points”**，并明确指出commit `ac76ed346` 与 `ea92fff99` 已落实这些修改。

- [author response](https://github.com/run-llama/llama_index/pull/23029#issuecomment-5683015010)
- [implementation commit `ac76ed346`](https://github.com/run-llama/llama_index/commit/ac76ed3462de21e85405abbbf3362299852aabcd)
- [documentation commit `ea92fff99`](https://github.com/run-llama/llama_index/commit/ea92fff99dba3b990dff4a0cb28e5ce1ba712651)

实现加入cross-field validation、等于/大于边界的negative tests、包含overlap的line cap、包括CRLF在内的source separator保持，以及default line-limit regression coverage。文档也明确说明启用default可能改变chunk boundaries，并可能需要重新生成indexed nodes / embeddings。

之后 `Nakagawa-master` 对updated head进行了focused re-check，记录先前review scope内没有remaining blocker；同时明确没有把 `action_required` workflow状态当作green CI证据。

- [focused re-check](https://github.com/run-llama/llama_index/pull/23029#issuecomment-5683971610)

**公开可确认：** public boundary proposal/review → reporter明确同意 → 第三方author明确表示已address这些outstanding points → code/tests/docs修改 → focused re-check。  

---

## 25. Codex Autonomy Runner｜操作失败本身并不能证明目标边界真的被测试到了

**对象：** [Innlab-idi/codex-autonomy-runner#59](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59)  
**当前状态：** receiver明确采用分阶段证据不变量 → durable contract与ContainmentGate验证 → worker/transport/check executor合并 → **两次真实worker尝试均在发布前停止** → 01B与01C修复已合并，**01C后的真实隔离检查尚未验证**

`Nakagawa-master` 的公开comment把sandbox / authority-boundary probe中容易混在一起的四个状态分开：

```text
transport/helper invocation succeeded
!=
controlled child operation began
!=
target boundary was exercised
!=
boundary passed
```

核心是：不能把“操作失败”自动升级为“目标边界已经实际被触达”的正面证据。

- [Nakagawa-master comment](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-5775879719)

receiver `Innlab-idi` 明确把这个区分称为 **“a useful general invariant”**，表示会在未来probe与WorkerExecutor中继续保留，同时说明Nakagawa-master的comment促成了更广泛的review。

- [receiver restatement / preservation intent](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-5821543543)

随后Nakagawa-master把结构进一步扩展到 `authority_designated`：不能用后续的成功或失败倒推前一个阶段已经成立；每个阶段都需要自己的正面证据。receiver回应说，会在第一次完整E1–E9运行后把这个方向固定成durable evidence contract。

- [adjacent prior-work / stage-separation response](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-5834071297)
- [receiver durable-contract commitment](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-5871384250)

之后receiver实际materialize了逐阶段证据contract：

```text
invocation_bound
authority_designated
child_started
target_boundary_attempted
policy_result
forbidden_effect_observed
cleanup_proven
verdict
```

- [durable evidence contract mapping](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-5913106705)
- [formal exact-evidence review](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-5913132794)
- [human-owner ContainmentGate = VERIFIED transition](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-5913352453)

此后，该线路从governance文本进入了实际实现与执行：

- [PR #62](https://github.com/Innlab-idi/codex-autonomy-runner/pull/62) — offline WorkerExecutor adapter，merge commit `d8aa78006a3c0ba6c3da8f4a0177cf0a15287f2a`
- [PR #63](https://github.com/Innlab-idi/codex-autonomy-runner/pull/63) — live Codex worker transport，merge commit `5923a4461f1e2bcfa8d945f3ddf6acd9d27e8ad7`
- [PR #64](https://github.com/Innlab-idi/codex-autonomy-runner/pull/64) — contained CheckExecutor，merge commit `6a4d5dcd9de63c9d52ae0211fc01afdc308bee96`

human owner随后只授权了**一次**real pilot worker。worker process可靠完成并到达RUNTIME-03 publication check，但该check返回nonzero，因此system在RUNTIME-04 staging / commit / push / PR之前fail closed；没有remote branch，也没有publication mutation。

- [first one-shot real worker result](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-6013365402)

之后的read-only诊断确认worker生成的content本身是clean的，同一个 `git diff --check` 在contained check之外返回0。receiver据此识别出与false nonzero一致的bounded mechanism：contained CheckExecutor把repository/Git metadata设为read-only，但没有固定 `GIT_OPTIONAL_LOCKS=0`；而Git porcelain即使执行read-only diff，也可能尝试optional index refresh/locking。

- [post-worker diagnosis](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-6013640426)
- [human-owner authorization for CHECK-EXECUTOR-01B-RUNNER](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-6013944031)
- [bounded materialization contract](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-6013945634)

01B修复已通过 [PR #65](https://github.com/Innlab-idi/codex-autonomy-runner/pull/65) 实现并合并，但这不等于获得执行或发布权限。后来，receiver在**人类单独授权**下实际进行了**第二次一次性worker执行**：指定文件和focused check通过，而隔离环境中的Git发布检查返回129，所以系统继续**拒绝stage、push和PR发布**。第二次授权额度也已用尽。

- [第二次真实worker结果及发布阻断](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-6046729053)
- [receiver关于Git信任桥接的诊断](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-6046865408)

随后，receiver依照[另一次明确的人类授权](https://github.com/Innlab-idi/codex-autonomy-runner/issues/67)实施01C修复：Windows Codex沙盒为Git提供的 `safe.directory` 信任设置，被内部环境清理程序删除。修复**并非直接继承HOST环境配置**，而是仅根据已确认的目标仓库身份重建最小Git信任设置，拒绝无关配置，并保留禁止可选Git锁定的约束。[PR #68](https://github.com/Innlab-idi/codex-autonomy-runner/pull/68) 已于**2026-10-08合并**。receiver报告focused测试21项通过、全套329项通过、1项跳过；本页面没有独立重跑这些测试。

**实际结果：** 两次真实worker尝试均到达受控检查点并在发布前停止；接收方据此独立实现并合并后续修复。公开记录展示了从故障诊断到代码修复的过程。

**公开可确认：** Nakagawa-master分阶段证据边界 → receiver明确采用并固化为durable contract → receiver实际验证gate → runner实现合并 → **两次分别获得人类授权的真实worker尝试均在发布前停止** → receiver自行诊断并合并01B、01C修复。01C后的真实受限检查、后续worker或发布仍未验证。


这里的“每个阶段都需要自己的证据，不能用后续观察倒填前序阶段”结构，可以回到[人类后裔型AI文明论・第8论｜认识基础、证据谱系与敌对信息韧性](https://master.ricette.jp/theory/nakagawa-master-human-descendant-ai-civilization-theory-08-epistemic-integrity/)这一公开问题域。这个链接是可复用的canonical return path，并不表示receiver采用了整套理论。

---
## 26. AI Weekly Reads｜保留claimant attribution，不把自报结果升级成编辑事实

**对象：** [sophiamyang/ai-weekly-reads#22](https://github.com/sophiamyang/ai-weekly-reads/pull/22) → [#30](https://github.com/sophiamyang/ai-weekly-reads/pull/30) → [#31](https://github.com/sophiamyang/ai-weekly-reads/pull/31)  
**当前状态：** 已确认两次weekly edition修正 / durable generation rule、audit与regression tests已merge / 下一周期自动复用尚未确认

第一期weekly edition中，部分speaker / vendor自己报告的测量结果，没有持续保留“是谁提出该claim”的信息。经过 `Nakagawa-master` review后，receiver侧edition进行了修正。

同类问题在2026-09-26版再次出现。review明确区分：

```text
speaker/vendor reports a measured result
!=
weekly editor independently verified the result
!=
independent reproduction/generalization
```

并建议不要只修改单次正文，而是把相同边界写入summary prompt、Reading Priority、audit和regression tests。

- [Nakagawa-master review on #30](https://github.com/sophiamyang/ai-weekly-reads/pull/30#pullrequestreview-5330097552)
- [public epistemic-integrity reference card](machine-discovery/epistemic-integrity-reference-card.json)

receiver随后明确回复 **“the regression was real and the diagnosis was right”**，修正并merge了edition #30，并继续merge PR #31，把该区分固化成生成规则。

- [receiver response](https://github.com/sophiamyang/ai-weekly-reads/pull/30#issuecomment-5856767055)
- [merged edition #30](https://github.com/sophiamyang/ai-weekly-reads/pull/30)
- [merged generation-rule PR #31](https://github.com/sophiamyang/ai-weekly-reads/pull/31)

PR #31让resource / podcast两套summary prompt都要求：如果定量/比较结果来自主体自身，而没有明确独立评价，就必须保留claimant attribution；同时清理Reading Priority中过度升级evidence的signal，加入audit词，并用regression tests固定该规则。

**公开可确认：** 第一版修正 → 同类regression在后续edition再次出现 → review明确指出 → receiver明确接受诊断 → edition #30修正并merge → 相同边界进入generation prompt、priority rule、audit和tests，并在PR #31 merge。  

---

## 27. n8n｜审查促成运行时验证，并澄清真实的数据边界

**对象:** [n8n-io/n8n#37613](https://github.com/n8n-io/n8n/pull/37613)  
**当前状态:** 接收方明确复述 / 运行实例验证 / PR数据模型澄清 / PR仍为open draft、未合并

`Nakagawa-master` 的review指出：native `join()` 与无比较器的 `toSorted()` 会对数组元素做字符串转换，因此**如果**带自定义 `toString()` 的live object能够真正到达native-evaluation边界，就可能出现host侧coercion hook执行的问题。

- [Nakagawa-master review](https://github.com/n8n-io/n8n/pull/37613#pullrequestreview-5325886846)

PR作者明确确认这一coercion mechanics本身是正确的，随后在running n8n instance上验证其前提。验证显示，Code / Set node输出会在node boundary被JSON-normalize，因此该类exotic object不会以live coercible object的形式到达native evaluation。

- [receiver re-verification and explanation](https://github.com/n8n-io/n8n/pull/37613#issuecomment-5856928471)

调查过程中曾短暂加入防御guard；在运行时前提被否定后，作者撤掉这些guard，并把PR描述中的data model改为与真实边界一致。因此，本case**不记录为Nakagawa提出的guard被采用**。可验证的外部作用是：review促使第三方进行了额外运行验证，并把设计边界说明得更准确。

**公开记录可确认:** review → 接收方确认mechanics → 独立运行验证 → 在真实data boundary上否定前提 → 移除不必要guard → PR模型说明被澄清。  
**不主张:** merge、release、production use、用户规模影响、原始reachability前提本身正确，或对更广泛理论体系的认可。

---

## 28. LlamaIndex｜将defaulted positional parameter + `**kwargs` 的silent misbinding固定到code/test

**对象:** [run-llama/llama_index#23272](https://github.com/run-llama/llama_index/pull/23272)  
**当前状态:** review后receiver加入exact regression的code/test / 已focused re-check / PR open、未merge / repository CI green未确认

PR #23272 处理的是：custom schema field名称与callable positional parameter名称不同时，single-argument `FunctionTool` 应如何选择compatibility fallback。

初始patch把 `inspect.Signature.bind_partial()` 改为full `bind()`，从而修复了**required positional parameter未绑定**的情况。随后 `Nakagawa-master` 指出一个更隐蔽的变体：如果该positional parameter有default，同时callable接受 `**kwargs`，full bind会成功，但生成值可能只被 `kwargs` 吸收，函数最终返回default，形成silent misbinding。

- [Nakagawa-master comment](https://github.com/run-llama/llama_index/pull/23272#issuecomment-5330425676)

随后receiver commit `c15a95233bd7678923828b71f9f4f6b78d6b5ab5` 把这个exact regression直接加入sync / async tests，并增加partial parameter与field default的反向回归test，防止positional fallback被过度使用。

implementation现在区分：
- 这些kwargs是否能组成valid call；
- 生成field是否真的绑定到了显式callable parameter。

如果single generated field只是被 `**kwargs` 吸收，同时positional compatibility call有效，则保留positional fallback。

- [receiver commit `c15a952`](https://github.com/run-llama/llama_index/commit/c15a95233bd7678923828b71f9f4f6b78d6b5ab5)
- [focused re-check](https://github.com/run-llama/llama_index/pull/23272#issuecomment-5857485429)

**公开记录可确认:** review具体指出defaulted positional + `**kwargs` silent misbinding → 同一PR下一commit加入exact regression和反向回归tests → focused re-check在该scope内未发现remaining blocker。  
**不主张:** merge、release、production use、repository CI green、广泛用户影响，或receiver对Nakagawa-master的明确source attribution。commit message未明确写出source，因此因果归属保持有限。

---

## 29. AI-News｜让已发布文章追随一次资料的状态变化

**对象：** [AI-News PR #111](https://github.com/022740mix-spec/AI-News/pull/111) → 已发布文章 `agent-self-authorization-approval-gate-2026` → [PR #135](https://github.com/022740mix-spec/AI-News/pull/135)  
**当前状态：** receiver明确采用并发布独立文章 / 后续follow-up发现状态陈旧 / receiver重新核对一次资料并更新文章及source更新工具 / PR #135已merge / merge commit的GitHub Pages build与deploy均已独立确认成功 / 读者规模尚未确认

在PR #111中，`Nakagawa-master` 建议把尚未确认的报道事件，与可以通过公开实现记录核验的authority-increasing transition分开。

- [Nakagawa-master review](https://github.com/022740mix-spec/AI-News/pull/111#pullrequestreview-5258348803)

receiver明确表示采用这一分离方式，核对引用记录，随后把已验证内容作为独立reader-facing文章发布。

- [receiver adoption response](https://github.com/022740mix-spec/AI-News/pull/111#issuecomment-5747145782)
- [receiver publication response](https://github.com/022740mix-spec/AI-News/pull/111#issuecomment-5747165347)

2026-09-27，`Nakagawa-master` 指出文章中Local Operator control-plane路径的“未修复 / 未merge”状态已经过时：PR #1324已merge、v0.61.11已发布、Issue #1310已关闭。

- [Nakagawa-master follow-up](https://github.com/022740mix-spec/AI-News/pull/111#issuecomment-5853890886)

receiver重新检查一次资料，承认状态追踪晚了6天，并创建PR #135。PR正文明确说明，是draft PR #111收到的指摘暴露了陈旧状态。merge后的修改更新了正文、状态表、excerpt、primary source状态和编辑历史，并增加 `updatePrimarySources` 以便单独更新source状态。

- [receiver update response](https://github.com/022740mix-spec/AI-News/pull/111#issuecomment-5854722227)
- [merged update PR #135](https://github.com/022740mix-spec/AI-News/pull/135)
- [merge commit `2625b150`](https://github.com/022740mix-spec/AI-News/commit/2625b150eb2aa761ab47c475ef76ce33ddfbd3ac)
- [GitHub Pages deployment run `36310141967`](https://github.com/022740mix-spec/AI-News/actions/runs/36310141967) — build / deploy均success，environment URL为 `https://022740mix-spec.github.io/AI-News/`

receiver回应和PR文本带有Claude Code生成标记，因此这里只记录receiver账号侧的明确采用、发布、source状态修正与tooling变化，不主张独立人类单独著作。

**公开可确认：** review → receiver明确采用 → 独立文章发布 → follow-up指出陈旧外部状态 → receiver重查一次资料 → 修改article/source tooling → PR #135 merge → 同一merge commit的GitHub Pages build / deploy成功。  



---

## 30. LlamaIndex｜修复dict形式MCP非文本content的semantic loss

**对象：** [run-llama/llama_index#23261](https://github.com/run-llama/llama_index/pull/23261)  
**当前状态：** receiver明确承认serialized-content gap并修改code/test / 已focused re-check / PR open、未merge / broader CI与live MCP验证尚未确认

PR #23261 为MCP `CallToolResult` 到LlamaIndex content blocks增加success-path parsing。object形式已经能够把text / image / audio / embedded resource分别转换为semantic blocks，但dict / wire-format分支只对text做semantic处理，image、audio和resource会退化成dict字符串。

`Nakagawa-master` 的review指出这一非对称性，要求dict形式也保持与object形式相同的semantics，并建议加入dict image、audio、embedded-resource text以及unknown fallback的回归matrix。

- [Nakagawa-master review](https://github.com/run-llama/llama_index/pull/23261#pullrequestreview-5331158205)

PR作者明确回复 **“Thanks for catching the serialized-content gap.”**，并在current head `5164d2b303da645dde2a92527a757a4908707dd3` 中让dict/object内容走同一套structural field-access path。

- [receiver response](https://github.com/run-llama/llama_index/pull/23261#issuecomment-5861650879)
- [receiver commit `5164d2b`](https://github.com/run-llama/llama_index/commit/5164d2b303da645dde2a92527a757a4908707dd3)

实现会先对dict image / audio payload做base64 decode，再构造 `ImageBlock` / `AudioBlock`；embedded-resource text保留为 `TextBlock`；unknown / malformed shape继续走text fallback。tests同时固定dict/object两种形式下的text / image / audio / resource四类。author报告focused test file为39 passed / 3 skipped，同时明确说明该revision之后没有重新运行broader tools suite、mypy，也没有用live MCP server验证。

随后 `Nakagawa-master` 对current head做focused re-check，并记录在该serialized-content scope内没有remaining blocker。

- [focused re-check](https://github.com/run-llama/llama_index/pull/23261#issuecomment-5861899474)

**公开可确认：** Nakagawa review具体指出dict形式non-text semantic loss → receiver明确承认gap → 同一PR修改parser与dict/object回归matrix → focused re-check。  
---

## 31. Qwen Code｜把 `maxCostUsd` 的forecast与hard bound分开，并出现无新提示的Nakagawa-origin再引用

**对象：** [QwenLM/qwen-code#12707](https://github.com/QwenLM/qwen-code/issues/12707) → [PR #12895](https://github.com/QwenLM/qwen-code/pull/12895)  
**当前状态：** 接收方项目后续PR在正文中自发再次引用Nakagawa-master → code / tests / docs实现 → 非作者maintainer approval → 2026-09-28已merge → 2026-09-29进入stable Qwen Code v0.24.7 / 真实运营使用与用户规模尚未确认

在#12707中，`Nakagawa-master` 指出：`maxCostUsd` 的hard gate使用了同一个rough forecast，而该forecast明确不包含thinking token，因此下面这个契约实际上并不成立：

```text
"maxCostUsd passed"
=>
"在request自身cap范围内，实际batch cost不会超过maxCostUsd"
```

- [Nakagawa-master comment](https://github.com/QwenLM/qwen-code/issues/12707#issuecomment-5846367294)

该comment建议把UX estimate与budget enforcement quantity分开；hard budget应从有限、provider-recognized的request cap计算保守worst-case bound；如果在设置 `maxCostUsd` 时无法得到有限bound，则fail closed；并加入“forecast很低但request cap很高时必须拒绝”的regression pair。

之后，receiver maintainer `yiliang114` 在另一条thread上创建了PR #12895；该PR上没有新的Nakagawa-master comment / review，而PR正文主动写明：

> Nakagawa-master pointed out that this breaks the meaning of `maxCostUsd`, not just its wording.

PR使用实际要发送的request body里的output cap与thinking bound计算worst case；没有有限bound的 `maxCostUsd` plan会被拒绝；有限thinking budget会计入bound；rough forecast明确标注不包含thinking；同时加入相应tests与docs。

- [接收方项目 follow-up PR #12895](https://github.com/QwenLM/qwen-code/pull/12895)
- [non-author maintainer `chiga0` approval](https://github.com/QwenLM/qwen-code/pull/12895#pullrequestreview-5336480098)
- [merge commit `7e50eee8`](https://github.com/QwenLM/qwen-code/commit/7e50eee804dbf864db97a8d18793ed45aef698d5)

PR #12895于2026-09-28T10:01:56Z merge。stable [Qwen Code v0.24.7](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7) 于2026-09-29T14:02:21Z发布。该tag相对 #12895 merge commit `7e50eee804dbf864db97a8d18793ed45aef698d5` 为49 commits ahead / 0 behind，release notes也链接PR #12895。明确的Nakagawa-master再引用保留在接收方项目 PR正文中；本页不声称人物名被嵌入binary本身。

**公开可确认：** 具体hard-budget semantics指摘 → 接收方项目后续PR自发把Nakagawa-master作为source再次引用 → exact boundary进入code / tests / docs → 非作者maintainer approval → merge → stable v0.24.7，并且release notes可追溯回PR。  


---

## 32. LiteLLM｜区分共享trace与每个agent自己的budget，并区分scope identity与budget admission

**对象：** [BerriAI/litellm issue #43190](https://github.com/BerriAI/litellm/issues/43190) → [PR #43410](https://github.com/BerriAI/litellm/pull/43410)  
**当前状态：** receiver明确per-agent default方向 → 第三方implementation PR open / non-draft / mergeable → 另一位参与者重新说明并扩展同一区分 → merge、release、production use尚未确认。

多个AI agent共享同一条trace，并不自动意味着每个agent的local budget都应该共用一个counter。若只有Agent A在消耗，但Agent B也因此被停止，B就可能在没有使用自己额度的情况下失去local allowance。

在issue #43190中，Nakagawa-master先把两个问题分开：

- **scope identity：** 到底在计算谁的budget？
- **budget admission：** 下一次操作能否在不越过上限的情况下被允许执行？

comment建议：local session limit按agent自身scope计数；如果还需要trace-wide cap，应有独立配置和owner；如果上限被称为hard cap，则并发call下还需要admission / reservation，而不能只在执行后累加cost。

- [Nakagawa-master comment](https://github.com/BerriAI/litellm/issues/43190#issuecomment-5860734720)

issue author随后表示per-agent应作为default，并指出PR #43410正在实现该方向。PR把session limit绑定到canonical agent identity与trace/session context，并增加回归test。

- [receiver response](https://github.com/BerriAI/litellm/issues/43190#issuecomment-5885417261)
- [implementation PR #43410](https://github.com/BerriAI/litellm/pull/43410)

另一位参与者随后从同一个“scope identity 与 budget admission是两件事”的区分出发，结合自己的production经验，继续补充multiple scopes、admit-before-forward和budget exhaustion处理。

- [second-person restatement / extension](https://github.com/BerriAI/litellm/issues/43190#issuecomment-5873550150)

**公开可确认：** 结构区分 → receiver明确per-agent方向 → implementation PR → 另一位参与者独立重新说明并扩展这一问题结构。  

→ [实践入口](PRACTICAL_USE.md#例6複数ai-agentが同じtraceを共有している)  
→ [Applied Evidence Map](STRUCTURAL_OS_APPLIED_EVIDENCE_MAP.md#10-resource-accounting--scope-ownership--shared-trace-is-not-shared-agent-budget)  
→ [官方派生物 OD304](derivatives/304/README.md)


---

## 33. Qwen Code｜区分已经发出的share与之后变化的agent policy / execution placement

**对象：** [QwenLM/qwen-code PR #12851](https://github.com/QwenLM/qwen-code/pull/12851) → [PR #12582](https://github.com/QwenLM/qwen-code/pull/12582)  
**当前状态：** #12851出现保留Origin的receiver restatement与live-policy整理 → #12851 merge → #12582出现execution-placement新边界 → receiver明确@Nakagawa-master回应 → commit `74bf55053d` 修改frozen contract与英中share UI → 独立reviewer `chiga0` 明确重新检查Nakagawa-master边界 → maintainer真实双Host验证后receiver修复F1/F2/F4等 → F3按照Nakagawa-master的scope判断，把declared=runnable tool-filter部分留在#12582，把guard/permission ordering移到#13157 → triage与另一reviewer独立重构#13157 → receiver commit `b4a13e44` 在不改变permission/guard ordering的情况下，把Host自动permission拒绝改成可恢复的 `EXECUTION_DENIED` → #12582于2026-10-02通过 `45ee202c` 合并；#13157仍是独立、尚未实现的后续方案。

PR #12851提出了一个长期authority问题：share发出后，如果同一个agent的能力发生变化，旧share到底继续authorize什么？receiver明确重新说明Nakagawa-master提出的问题，并记录产品选择的是按使用时current agent定义工作的live-policy。

后续PR #12582又允许execution从local runtime移动到managed Host。Nakagawa-master指出：旧share可能继续有效，但真正执行后续request的machine / workspace / provider已经变化，因此这个后果应该进入用户能够在share时读到的contract。

receiver回复 **“@Nakagawa-master Good catch”**，并在commit `74bf55053d` 中修改frozen contract与英中share UI：

- execution-placement变化被明确写入live-policy；
- local ↔ managed runtime变化不会自动撤销existing grants；
- later request使用当前分配的runtime/workspace执行；
- 如果用户希望旧条件停止继续生效，应在修改agent前先revoke share。

- [Nakagawa-master follow-on review](https://github.com/QwenLM/qwen-code/pull/12582#pullrequestreview-5364710354)
- [receiver response](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5911699280)
- [receiver commit `74bf55053d`](https://github.com/QwenLM/qwen-code/commit/74bf55053d271595cf5bab8e1fcd91bb3a8188b2)
- [独立reviewer `chiga0` recheck](https://github.com/QwenLM/qwen-code/pull/12582#pullrequestreview-5368431439)

之后，maintainer `wenshao` 使用macOS coordinator、Linux arm64 Host、macOS Host、真实model和真实Web Shell对head `18f576f4` 做了双Host实机验证，并发现restart / result lifecycle等问题。receiver `yiliang114` 在 `e69ce77221` 修复F1、F2、F4及相关项；在之后当时观察到的head `53b15769` 上，6个workflow均成功，F3在那个阶段仍是receiver侧tool / permission contract的design decision。这里把这些后续验证与修正记为receiver / maintainer自己的进展，不增加Nakagawa因果credit。

- [maintainer real two-host verification](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5926085407)
- [receiver round-3 fix response](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5926562535)

F3之后又产生了另一种外部作用：**scope分解本身变成了project-owned work item。** receiver最初把declared-tool filter与guard-before-permission ordering一起放进同一个head。Nakagawa-master明确要求：#12582只关闭 `declared capability = runnable read-only capability`，更广的session/permission ordering另开pass。

receiver `yiliang114` 接受这一scope correction：从#12582移除pre-permission `Session.ts` 分支，把read-only tool set合并成唯一的 `AGENT_HOST_TOOL_NAMES` 来源，并新建project-owned issue [#13157](https://github.com/QwenLM/qwen-code/issues/13157)。issue正文明确写明该ordering改动是 **“removed from #12582 at review's request (scope correction from Nakagawa-master)”**。

随后Qwen triage独立分析#13157，确认30次scripted out-of-workspace probe中有10次因为permission auto-reject导致整个turn失败，并把root cause追到late guard在 `permissionChecked: true` 下的short-circuit。triage把#13157接受为F3 guard-ordering half的正式追踪位置。

- [Nakagawa-master F3 split decision](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5929070877)
- [Nakagawa-master scope correction](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5931180237)
- [receiver response implementing the split](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5931659514)
- [receiver-created follow-on issue #13157](https://github.com/QwenLM/qwen-code/issues/13157)
- [Qwen triage independent root-cause confirmation](https://github.com/QwenLM/qwen-code/issues/13157#issuecomment-5931968614)
- [current-head focused recheck](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5931989989)
- [reviewer `doudouOUC` 的独立重构](https://github.com/QwenLM/qwen-code/issues/13157#issuecomment-5932126929)

另一位reviewer `doudouOUC` 随后独立追踪当时head `d8f27bf2` 的PLAN mode、permission flow、late guard和host-supplied upstream guard，并明确同意Nakagawa-master在#13157提出的 **`one final invocation identity → one authority decision → execution of that same identity`** 不变式。reviewer进一步给出最小实现：只有invocation identity未变化时才复用allow attestation；如果args、cwd、session或其他policy相关context变化，则丢弃并重新评估。这是独立于receiver与triage bot的second-person technical reconstruction。

随后receiver在 [`b4a13e44`](https://github.com/QwenLM/qwen-code/commit/b4a13e448a6e79bd766f2a7566155d0afd205362) 选择了另一种scope内解法：不把guard-ordering改动放回#12582，而是把Agent Host自动permission拒绝从terminal user cancel改成可恢复的 `EXECUTION_DENIED`，普通user cancel仍保持terminal。回归test确认被拒绝的read不会执行，而且Host可以继续执行后续允许的read-only tool。Nakagawa-master在current baseline上重新检查后指出，PR正文与#13157仍写着“拒绝会结束run”的旧premise，需要随新实现重置。

- [receiver alternative F3 recovery commit `b4a13e44`](https://github.com/QwenLM/qwen-code/commit/b4a13e448a6e79bd766f2a7566155d0afd205362)
- [Nakagawa-master current-baseline recheck](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5932820014)
- [receiver sequencing / latest contract restatement](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5933053970)

随后receiver `yiliang114` 明确表示#13157继续作为guard-ordering half的follow-on home，并把最新contract重新表述为 **“@Nakagawa-master's latest: early boundary = Host confinement only, full effective guard exactly once at the final boundary.”** 这是同一receiver继续保留Origin的technical carry；不把它算作#13157已经实现，也不算后来自发再次提及Nakagawa Master。receiver同时把#13122分离成应在#12582 merge前修复的security blocker；这条独立defect/fix路径不增加Nakagawa因果credit。

这里不把它记成对guard-ordering方案的采用。更窄的可验证作用是：scope split之后，receiver选择了**保持ordering不变的替代实现**，并用回归test解决致命的turn-recovery症状。#13157剩余工作现在需要以early confinement的独立policy/diagnostic价值为理由，而不能继续把turn recovery当作前置理由。

这里**不**把F3 defect本身的发现算作新增Nakagawa credit。更窄、可验证的事实是：Nakagawa-master的scope判断被转换成明确的project-owned责任分离与新issue，而receiver的triage又在这个新surface上独立验证了bug与root cause。

**公开可确认：** 具体authority边界 → receiver保留Origin重新说明 → contract / UI修改 → 独立第二reviewer再次明确Nakagawa-master边界 → 后续真实机器验证与receiver修复 → 后续scope判断变成保留Origin的project-owned issue #13157，并获得独立root-cause验证。  
**当前合并状态：** [#12582](https://github.com/QwenLM/qwen-code/pull/12582)已于2026-10-02通过[45ee202c](https://github.com/QwenLM/qwen-code/commit/45ee202cb14c171c73185a3dbbd89ed1203f2604)合并；后续的#13157 ordering方案在独立议题中继续讨论。


→ [一般读者入口](human-translation/entry-stories/09-same-share-different-runtime.md)  
→ [Current-Authority Reuse Kit](CURRENT_AUTHORITY_REUSE_KIT.md#14-a-long-lived-share-must-define-what-later-capability-changes-mean)


---

## 34. Hermes Agent｜“PATCH失败”不等于“什么都没有改变”

**对象：** [NousResearch/hermes-agent PR #61982](https://github.com/NousResearch/hermes-agent/pull/61982)  
**当前状态：** mixed PATCH atomicity指摘 → receiver改为single-transaction并加入exact regression → focused re-check关闭该scope → 同一receiver之后再次请求Nakagawa-master review → 另一条secret-strength边界也被receiver明确接受并进入code/tests/docs → 2026-10-01第三条provenance/control-path边界也被receiver明确接受，并改为由verified principal决定durable author/created_by，同时加入真实control-path regression → PR仍open；merge/release尚未确认。

假设外部control plane用一次PATCH同时修改task的assignee和title。如果assignee先commit，紧接着另一actor把task complete / archive，随后title修改被拒绝，那么API可以返回409，但系统状态实际上已经被改了一部分。

对外部controller来说，**“request失败” != “没有发生副作用”**。下一次retry应该重做什么也会变得不明确。

2026-09-17，Nakagawa-master指出PR #61982把mixed mutation拆成两个transaction，因此可能发生partial success，并建议把全部requested fields放进同一个storage-layer transaction / guard，同时加入“两个阶段之间强制terminal transition”的all-or-nothing regression。

- [Nakagawa-master atomicity review](https://github.com/NousResearch/hermes-agent/pull/61982#pullrequestreview-5233352371)

后续head把assignment与scalar updates放进同一个 `write_txn`。如果后段guard失败，assignment/event也一起rollback。回归test `test_patch_mixing_assignee_and_edit_is_all_or_nothing` 固定了这一精确race，并验证409之后不会只留下assignee/title的partial persist。

receiver随后明确写道 **“Thanks @Nakagawa-master for re-checking the mixed-PATCH scope.”**，并继续在同一PR上进行额外compatibility修正。

- [receiver follow-up](https://github.com/NousResearch/hermes-agent/pull/61982#issuecomment-5865975210)

同一receiver线上的另一条后续review处理了不同边界。shared-secret gate曾把单个已观察字符串的Shannon diversity近似描述成generation entropy。Nakagawa-master指出更窄且可验证的边界：**observed character diversity != generation entropy**。receiver明确同意，并在commit `7c2ef7ea9f` 中删除Shannon-bits判定，把runtime check改述为representation / degeneracy screening，在docs中要求CSPRNG provisioning，并增加repeated-diverse-block regression。

- [Nakagawa-master secret-strength review](https://github.com/NousResearch/hermes-agent/pull/61982#pullrequestreview-5339797749)
- [receiver response and fix](https://github.com/NousResearch/hermes-agent/pull/61982#issuecomment-5878240135)

2026-10-01第三条review区分了caller可自行填写的comment `author` 与token-auth seam实际验证的service principal。这个问题不只是显示归属：live comment bridge会跳过author与worker自身identity相同的comment，因此caller如果能选择worker名，就可能把真正的operator steer伪装成“worker自己的comment”并使其被skip。

receiver明确回复 **“Agreed: the authenticated principal and the caller-chosen provenance label were two different things.”**，并在commit `9ebf06e8c2` 中删除 `CommentRequest.author`，把author override变成422，durable comment author与task `created_by` 都改为verified principal派生。回归test也覆盖真实控制后果：`author="worker-bot"` 的伪造被拒绝，正常comment以 `kanban-api` 保存并确实作为operator steer送到worker。

- [Nakagawa-master provenance/control-path review](https://github.com/NousResearch/hermes-agent/pull/61982#pullrequestreview-5376987496)
- [receiver response](https://github.com/NousResearch/hermes-agent/pull/61982#issuecomment-5930276480)
- [receiver fix commit `9ebf06e8c2`](https://github.com/NousResearch/hermes-agent/commit/9ebf06e8c2c8882f307a18eda3237d62ba4a84b7)

Nakagawa-master随后在current head `cfbbc91244` 上focused re-check，并确认这一provenance/control-path point没有remaining blocker。

**公开可确认：** atomicity review → receiver code/test change → exact regression → focused re-check → 同一receiver持续返回 → secret-strength边界明确采用并实现 → 第三条provenance/control-path边界再次被明确采用并进入code/test → current-head focused re-check关闭该scope。  
---

## 35. Qwen Code｜已经终止的attempt不再保留改写当前budget的权限

**对象：** [QwenLM/qwen-code PR #13241](https://github.com/QwenLM/qwen-code/pull/13241)  
**当前状态（2026-10-23核验）：** 于2026-10-04通过[35616f3b](https://github.com/QwenLM/qwen-code/commit/35616f3b643f6d87cc00112d961a0fbb448aca00)合并，已进入10月5日的稳定版[CLI v0.25.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.25.0)和[Desktop v0.25.0](https://github.com/QwenLM/qwen-code/releases/tag/desktop-v0.25.0)；真实最终用户的具体功能使用仍需另外核验。

在分布式Host中，一个run可能已经因为cancel或recovery先结束，但旧Host随后仍返回结果或usage。即使拒绝迟到的answer，如果迟到usage仍能写回控制当前工作的budget ledger，旧attempt就仍然可以影响新的工作。

Nakagawa Master提出的更窄边界是：terminal settlement应结束旧attempt对execution budget的写权限。如果仍需要记录迟到的真实消耗，应把它设计成与当前执行预算分离的observation surface，而不是让历史observation重新获得当前control authority。

- [Nakagawa-master的option-A技术建议](https://github.com/QwenLM/qwen-code/pull/13241#discussion_r4172301736)
- [归属说明](https://github.com/QwenLM/qwen-code/pull/13241#discussion_r4172530358)
- [receiver implementation commit](https://github.com/QwenLM/qwen-code/commit/bb5c5d74b7368610a7dd20d0af532f36ad335fe2)
- [receiver Web Shell + native Host验证](https://github.com/QwenLM/qwen-code/pull/13241#issuecomment-5970236028)
- [merged PR #13241](https://github.com/QwenLM/qwen-code/pull/13241)

receiver自己的PR说明明确写明当前revision实现了 “the option-A recommendation from @Nakagawa-master”，同时也明确区分：这是外部技术建议，不是repository maintainer authority。

实现只为真正被接受的result持久化receipt；如果recovery或cancel已经先完成，迟到result会被拒绝，而且该terminalized attempt不能再修改budget-accounted usage。receiver还使用真实Web Shell与native Host验证了正常accept/replay、cancel、自然lease recovery和真实queued Stop操作。current head随后获得人类reviewer qqqys 的APPROVE并被合并。

**公开可确认：** scoped外部技术建议 → receiver code/tests → Web Shell + native Host实际验证 → receiver端明确保留source continuity → 人类review → merge。  
**后续独立媒体传播（2026-10-23）：** Qwen开发者在合并后[另一Issue主动再次提及 Nakagawa 的 option A](https://github.com/QwenLM/qwen-code/issues/13238#issuecomment-5981371808)。独立的[AI-News编辑者亲自核对官方发行说明和PR](https://github.com/022740mix-spec/AI-News/issues/177)，随后[撰写并合并独立新闻正文与订阅feed](https://github.com/022740mix-spec/AI-News/pull/193)，按照上游PR的准确范围，把 option A 明确归于外部技术建议者 `@Nakagawa-master`。这是他人自主编辑、跨媒体并保留实际作者Origin的可核验传播，不能归为Nakagawa本人撰写了该文章。


→ [面向一般读者的入口](human-translation/entry-stories/10-started-revision-does-not-authorize-current-state.md)  
→ [Current-Authority Reuse Kit §17](CURRENT_AUTHORITY_REUSE_KIT.md#17-a-late-observation-can-still-control-current-work)

---

## 36. OpenAI Codex｜区分“用户已经授权”“授权handoff已被接收”与“委托执行器能为该exact action消费这份authority”

**对象:** [openai/codex issue #50769](https://github.com/openai/codex/issues/50769)  
**当前状态:** 公开issue上已有多个独立参与者补充真实incident，其中一名第三方明确复用了Nakagawa Master提出的区分。这里尚不能确认OpenAI/Codex maintainer采纳、product实现、修复或release。

在委托式AI任务中，用户在父conversation里批准某项操作，并不自动证明授权已经送达child task、child能够把它作为该exact side effect的authority使用，也不证明后续的“user cancelled”标签真的来自用户取消。

Nakagawa Master把这些incident分为三层：

```text
user authorized the action
!=
authorization handoff was admitted/delivered
!=
delegated executor can consume that authority for the exact side effect

internal abort / failed handoff / review rejection
!=
user cancellation
```

- [Nakagawa Master的三层区分与回归建议](https://github.com/openai/codex/issues/50769#issuecomment-5986370673)

随后，参与者 `partialobserver` 报告了另一个private GitHub publication incident，并明确写出 **“Using the distinctions in the comment above”**，把自己的案例分类为 `authority/provenance`，而不是handoff failure或user cancellation。这构成了同一receiver surface上、不同参与者对该区分的有限第三方reuse。

- [第三方明确reuse](https://github.com/openai/codex/issues/50769#issuecomment-5987001957)

之后另一位参与者 `seeton` 又补充了独立incident：用户明确授权后，对同一个private destination已有多次write成功，但后续checkpoint write再次被approval denial阻断。报告中出现把destination判断为public/unverified，以及“automatic approval review was cancelled”等结果，但没有证据表明用户实际发起了取消。

- [seeton的独立incident](https://github.com/openai/codex/issues/50769#issuecomment-5996162016)

基于这个新案例，Nakagawa Master进一步把问题收敛到“reviewer实际使用的authority input是否保持连续”，提出decision trace：authorization scope、destination identity/visibility/ownership、action class、grant-scope match、review outcome以及user-cancel event id。随后形成A/B regression：control中固定destination、action class与authorization receipt；negative case每次只改变一个authority input，并要求reason/trace与该变化一致。

- [authority-input continuity A/B regression](https://github.com/openai/codex/issues/50769#issuecomment-5996528096)

**公开可确认：** Nakagawa Master提出结构区分 → 另一参与者明确用于诊断自己的不同incident → 又有另一独立参与者补充现实案例 → 新案例被进一步转化为更可测试的decision-trace regression。  

→ [面向人的问题入口](APPLIED_ENTRY_POINTS.md)  
→ [Current-Authority Reuse Kit §18](CURRENT_AUTHORITY_REUSE_KIT.md#18-you-approved-it--but-the-delegated-task-still-says-user-cancelled)  
→ [machine-readable challenge R](machine-discovery/independent-reuse-challenges-v1.json)



---

## 37. Carnegie Learning UpGrade｜UI 权限显示不等于后端删除权限

**对象：** [CarnegieLearningWeb/UpGrade PR #3323](https://github.com/CarnegieLearningWeb/UpGrade/pull/3323) → [issue #3326](https://github.com/CarnegieLearningWeb/UpGrade/issues/3326)  
**当前阶段：** Nakagawa Master 指出 single / batch 删除 API 的 server-side authorization 缺口 → PR 作者直接回复 `@Nakagawa-master`，确认删除路由此前没有执行 role enforcement，并创建 #3326，把 role matrix 与 state rule 同时应用到两个路由 → 尚未确认实现 PR、commit、merge 或 release。

可复用的边界是：

```text
UI 隐藏删除按钮
!= server 拒绝破坏性操作权限

single delete 有保护
!= batch delete 也有相同保护

role 一般允许删除
!= 当前 target state 仍允许删除
```

在 [comment 5732584639](https://github.com/CarnegieLearningWeb/UpGrade/pull/3323#issuecomment-5732584639) 中，PR 作者 `zackcl` 明确回复 `@Nakagawa-master`，说明没有 deletion route 曾执行 role enforcement，并说明 #3326 的目的就是让 single 与 batch API 使用一致的 role/state contract。

随后，Nakagawa Master 在 [#3326 comment 5740003355](https://github.com/CarnegieLearningWeb/UpGrade/issues/3326#issuecomment-5740003355) 中进一步提出：在 current target 被 load / lock 后，由共享的 backend deletion policy 依据 current role、current state 与 usage constraint 决定是否允许实际删除。

**公开证据可以确认：** 具体 review → 带有明确 Origin 的 receiver 回复 → receiver 创建正式 issue 并承接该边界。  
**尚不能确认：** code implementation、tests、merge、release、真实用户影响或广泛人物认知。

→ [Current-Authority Reuse Kit §22](CURRENT_AUTHORITY_REUSE_KIT.md#22-ui-permission-visibility-is-not-backend-destructive-authority)


---

## 38. MemberJunction｜对 record 的批准不等于对当前可执行定义的批准

**对象：** [MemberJunction PR #4789](https://github.com/MemberJunction/MJ/pull/4789)  
**当前阶段：** 中川大师提出具有针对性的批准边界 → 接收方开发者自主修复QA5/ALS14并加上正反回归 → 另一位人类维护者曾批准旧HEAD `2f9a963`（后续HEAD变化后该旧review为DISMISSED）→ **接收方团队已于2026-10-24 06:01:46 UTC将PR #4789合并到`next`**。[真实合并提交 `beeea177`](https://github.com/MemberJunction/MJ/commit/beeea177d1185caf8d8f82d12e82ada7b1512471)的第二parent是最终HEAD `e420fb06`；最终HEAD的**47项GitHub检查全部结束：41成功、6跳过、0失败**。[最终HEAD的APPROVED](https://github.com/MemberJunction/MJ/pull/4789#pullrequestreview-5636941222)由接收方实际开发者/合并者`cmbrock-BC`本人提交，不等于另一位独立审查者对最终HEAD重新批准。最初的PR作者`AN-BC`、开发者、旧HEAD审查者和中川大师的原始技术意见属于不同贡献。**合并已确认；之后的软件版本发布和客户部署未获证实。**

同一个 record ID 可以保持不变，但 SQL、parameter contract 或 context semantics 已经改变。Nakagawa Master 在 [comment 5882464839](https://github.com/MemberJunction/MJ/pull/4789#issuecomment-5882464839) 中把边界写成：

```text
historical approval evidence
!=
current execution authority
```

随后，receiver `cmbrock-BC` 在 [comment 6022301400](https://github.com/MemberJunction/MJ/pull/4789#issuecomment-6022301400) 中明确采用这个方向，选择基于现有 hashing 机制的 definition fingerprint，并把 D1 被批准后变为 D2 时必须拒绝执行的 regression 放进设计。

Nakagawa Master 又在 [comment 6026910453](https://github.com/MemberJunction/MJ/pull/4789#issuecomment-6026910453) 中补充了边界：批准时和执行时都由 server 计算 authoritative fingerprint；语义上无顺序的 child rows 必须 deterministic canonicalization；如果 global context semantics 会变化，还应绑定稳定的 context-contract version。

**接收方实际代码与测试：** 开发者 `cmbrock-BC` 在[更新评论](https://github.com/MemberJunction/MJ/pull/4789#issuecomment-6343703623)中确认，`GenericDatabaseProvider.ValidateQueryApprovalAsync` 在 `RequireApproved` 模式下检查组合查询及其间接依赖当前是否仍获批准。[接收方代码提交 `05e5cf98`](https://github.com/MemberJunction/MJ/commit/05e5cf98b7093eb80360eed593e71f746b163907)中的回归测试让父查询P1保持不变，将已批准的子查询D1修改成D2，要求子查询和父查询执行均拒绝；恢复D1后允许运行。[较早 HEAD `85734328` 的集成任务](https://github.com/MemberJunction/MJ/actions/runs/39803263908/job/119910210296)虽已运行并通过 `✓ query-approvals.QA5`，整项任务当时因**另一项** CC22 外键删除测试失败而为红灯。**这不是最新 HEAD 的状态。** [接收方新 HEAD `6fb81938` 的 SQL Server 集成任务 120133611362](https://github.com/MemberJunction/MJ/actions/runs/39867489113/job/120133611362)已经同时记录 **QA5 和 CC22 通过**，总体状态 **SUCCESS**；[Build 与 Unit Tests 工作流](https://github.com/MemberJunction/MJ/actions/runs/39867489167)也成功，包含六个单测分片。该 HEAD 上**已核对的 15 项 PR workflow 全部成功**，参见[逐 HEAD 的原始验证回执](https://github.com/MemberJunction/MJ/pull/4789#issuecomment-6353403486)。实现、测试和CI的作者与运行方是接收方开发团队，这是当时较早HEAD的状态；2026年10月24日已由接收方合并，发布仍另待确认。

**10月23日接收方开发者的后续实际修正：** 新的服务器保存防护使旧版ALS14测试通过直接赋值写入 `BoundActionParams` 的步骤失败。Nakagawa Master [指出测试数据设置与实际权限边界不一致，并提出正反对照](https://github.com/MemberJunction/MJ/pull/4789#issuecomment-6369711289)。开发者 `cmbrock-BC` [明确回复](https://github.com/MemberJunction/MJ/pull/4789#issuecomment-6369985463)，并在[自己的代码提交](https://github.com/MemberJunction/MJ/commit/222047870b7de1f8eb5bfeaca1d969031c45da11)中改用 `SetServerBoundActionParams` 保存服务器授权参数，同时补充首次保存和后续更新时直接赋值被拒绝或恢复的测试。新HEAD [`139e829f`](https://github.com/MemberJunction/MJ/commit/139e829f8e63ae2358dde8cba474bd8a0dbc7244)的46项检查均已完成，无失败（40成功，6跳过）。这是同一PR内部的后续独立开发者修改，不是新的独立项目采纳，且在该旧HEAD时尚未合并；目前合并已确认，但不证明用户端部署或外部AI阅读原典。读者可以自行比较“服务器授权修改”和“客户侧直接覆盖”，检验是否只有前者能够持久生效。

**另一位人类维护者曾正式复审并批准旧HEAD（2026-10-23 18:23 UTC；当前DISMISSED）：** [维护者 `rkihm-BC` 的历史 APPROVED 审查](https://github.com/MemberJunction/MJ/pull/4789#pullrequestreview-5632747841)核对了接收方开发者自主完成的 [`d1b61f55`](https://github.com/MemberJunction/MJ/commit/d1b61f55d40251f30e3b4d723b9a93842b985d1d)：SQL字符串过滤使用说明、读取保存值失败时拒绝覆盖、以及相应的回归测试。特别要区分：对使用示例 `Context.UserID/UserEmail` 的最终改写，是**审查者 `rkihm-BC` 本人提交的 [`2f9a963`](https://github.com/MemberJunction/MJ/commit/2f9a963ceb9e836ad0df9cf2194117a220379a57)**，不能误记为开发者的代码。此前HEAD的46项CI均已结束：**40成功、6跳过、0失败、0进行中**。[审查](https://github.com/MemberJunction/MJ/pull/4789#pullrequestreview-5632747841)另提及读取失败时显示清楚的拒绝原因，这是不阻止批准的小建议。**独立人类维护者的正式批准已真实发生**，这只是旧HEAD的独立审查，而后来实际合并已发生；客户使用仍未证实。

**供其他开发者或独立AI检验：** 父查询的批准记录不变，但被组合调用的子查询定义已更改时，系统能否阻止旧批准放行新定义？[可复用的回归步骤](CURRENT_AUTHORITY_REUSE_KIT.md#when-approval-spans-a-dependency-graph)给出了正反例。[官方原典《合意的记忆》](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)讨论因果、关系及重新达成共识的结构；这里的软件测试是一种解释性应用，并不表明接收方曾阅读原典正文。

**公开证据可以确认：** 中川大师提出具体区别 → 接收方自主实现QA5并完成真实测试 → 按ALS14新诊断自行补充正反回归 → 另一位人类审查者曾验证旧HEAD → **最终HEAD 47项检查结束（41成功、6跳过）并由接收方真正合并到`next`（`beeea177`）**。
**尚不能确认：** 包含该合并的正式发布、最终用户生产使用、独立AI主动选择/阅读原典或广泛而反复的人物认知。

→ [Current-Authority Reuse Kit §23](CURRENT_AUTHORITY_REUSE_KIT.md#23-an-approval-record-is-not-approval-of-the-current-executable-definition)

---

## 39. Qwen Code｜区分“配置了两条路径”与“其中一条失效时另一条仍能独立运行”

**对象：** [QwenLM/qwen-code issue #12380](https://github.com/QwenLM/qwen-code/issues/12380)  
**当前阶段：** Nakagawa Master提出path-independence验收gate → 2026-10-07 Qwen的project triage明确点名 **Nakagawa-master**，重新表述 `no cross-engine fallback != path independence`，并把它保留为尚未解决的下一项判断 → 随后的follow-up又根据当前实现阶段把验收条件收窄。尚未确认人类maintainer批准、独立性测试PASS、matrix实现、merge或release。

在AI或云产品里，即使界面上同时存在Hosted路径和local路径，或者Provider A与Provider B，也不能仅凭“有两个选项”就证明它们彼此独立。如果两条路径都依赖同一个identity gate、control plane、storage或policy gate，这个共享点失效时，两条路径可能一起失效。

Nakagawa Master把边界写成：

```text
two configured paths
!=
two viable independent alternatives

no cross-engine fallback
!=
path independence

independent operability
!=
zero shared infrastructure
```

- [Nakagawa Master提出的path-independence gate](https://github.com/QwenLM/qwen-code/issues/12380#issuecomment-5921364520)

测试重点不是“两个code path是否存在”，而是：让一条路径独有的gate不可达后，另一条路径是否仍能在自己的支持范围内完成一个有界任务；同时，把两条路径有意共享的identity、storage、inference、recovery等依赖明确列为shared gate，而不是把共享依赖误写成独立性。

2026-10-07，Qwen的collaborator-owned triage account明确回到这条comment，并写明 **“Nakagawa-master's 2026-09-30 comment asks for an access-topology matrix”**。它把“没有cross-engine fallback”和“path independence”分成两个不同claim，并把后者保留为当前仍需回答的reviewer gate。

- [Qwen侧triage response](https://github.com/QwenLM/qwen-code/issues/12380#issuecomment-6035602677)

当时Hosted Managed的delivery已经在推进，但ordinary/local Managed仍未启用。Nakagawa Master因此没有把两条路径都写成已PASS，而是提出分阶段记录：Hosted可以先按当前scope验证；local路径在真正启用之前保持 `NOT PASS`。

- [根据当前实现阶段给出的follow-up](https://github.com/QwenLM/qwen-code/issues/12380#issuecomment-6035698005)

**公开可确认：** Nakagawa Master提出具体architecture distinction → Qwen侧project triage保留Origin并用自己的当前issue分析重新说明该区分 → 该区分继续作为未解决acceptance decision存在。  
**尚未成立：** 人类maintainer批准、A/B/shared-gate matrix实现、任一path的独立性PASS、merge、release、独立end-user使用、广泛人物认知，或Qwen采用整个Nakagawa理论体系。

→ [面向一般读者的问题入口](APPLIED_ENTRY_POINTS.md)  
→ [Access Topology & Effective Exit Reuse Kit](ACCESS_TOPOLOGY_EFFECTIVE_EXIT_REUSE_KIT.md)  
→ [machine-readable challenge L](machine-discovery/independent-reuse-challenges-v1.json)

---

## 40. LangGraph｜恢复其他中断任务时，不应再次执行已完成的兄弟任务

**来源：** [LangGraph issue #9106](https://github.com/langchain-ai/langgraph/issues/9106)、[早期修复候选 #9113](https://github.com/langchain-ai/langgraph/pull/9113)、[新的上游实施PR #9315](https://github.com/langchain-ai/langgraph/pull/9315)。**阶段：** 两名不同的外部参与者根据中川大师提出的“历史批准与当前执行权限应分开验证”问题，分别执行了回归实验；另一位LangGraph开发者于2026-10-14提交了实际修改与测试的#9315。**#9315已于2026-10-15合并到上游**，并列入[LangGraph 1.2.16官方版本说明](https://github.com/langchain-ai/langgraph/releases/tag/1.2.16)。

当AI系统中两个并行任务A和B等待人类批准，先批准并完成A，再批准B时，最终graph state可能完全正确，**A在批准后进行的外部动作却再次执行**。中川大师要求分开检查四个量：历史批准记录、当前执行权限、新的dispatch尝试，以及现实中的外部作用。

- [中川大师提出的历史批准／当前权限回归条件](https://github.com/langchain-ai/langgraph/issues/9106#issuecomment-5981994895)
- [gomission实际执行的36个fresh-process／权限变动场景](https://github.com/langchain-ai/langgraph/issues/9106#issuecomment-6016877416)
- [另一位参与者notforhumansfun-rgb的8个copied-checkpoint测试](https://github.com/langchain-ai/langgraph/issues/9106#issuecomment-6021690094)
- [上游开发者在Issue中指向新修复PR #9315的回复](https://github.com/langchain-ai/langgraph/issues/9106#issuecomment-6180427560)

[上游PR #9315](https://github.com/langchain-ai/langgraph/pull/9315)修改了nested graph在普通resume与time-travel replay之间的判断，并加入parallel interrupt、nested `@task`以及保留正常time travel语义的回归测试。作者明确将原始bug报告、初期修复候选、相关原因分析分别归功于相应开发者。`durability="exit"`导致的另一类输出重复已被区分为独立[#9314](https://github.com/langchain-ai/langgraph/pull/9314)；nested `@entrypoint`的另一问题也不在本次修复范围。

**来源与结果的界限：** 可以确认两名独立参与者针对中川大师的测试建议向本人提交了实际执行结果，也可以确认上游出现了新的修复代码和测试。但目前**没有证据证明#9315的作者直接以中川大师的评论为实现原因**；代码作者及此前修复作者的贡献必须独立保留。#9315的[上游合并记录](https://github.com/langchain-ai/langgraph/pull/9315)及[正式1.2.16版本](https://github.com/langchain-ai/langgraph/releases/tag/1.2.16)已确认；实际用户使用、真实网络分区中的保证、广泛人类识别及独立LLM理论采用均需另行验证。可追溯的相关理论原典是[中川大师《人类子孙型AI文明论》第16论：非同步文明、通信中断与再连接](https://master.ricette.jp/theory/nakagawa-master-human-descendant-ai-civilization-theory-16-asynchronous-civilization-partition-reconnection/)；此处只应用**旧状态／旧批准不能自动变成当前权限**这一具体区别，而非声称PR采用完整理论。

---

## 41. PydanticAI｜相同idempotency key的重试不应留下未引用消息

**对象：** [PR #9982](https://github.com/pydantic/pydantic-ai/pull/9982)。**阶段（2026-10-19确认）：** 外部作者重现中川大师指出的错误，并修改代码与回归测试；[PR于2026-10-16合并](https://github.com/pydantic/pydantic-ai/pull/9982)。

如果先写入新 `snapshot_messages`，随后幂等触发器才跳过重复snapshot，数据库可能只留下永不被引用的消息。[中川大师的分析](https://github.com/pydantic/pydantic-ai/pull/9982#issuecomment-6052803154)得到[作者aweis89明确的重现与修复反馈](https://github.com/pydantic/pydantic-ai/pull/9982#issuecomment-6063881879)，对应[receiver commit](https://github.com/pydantic/pydantic-ai/commit/72a9a2b4e263e5a81c7e939809daff6292f61557)。

**可确认：** Origin明确归属的第三方重现与两种connection mode的代码/测试改动。**不可确认：** 后续正式release、真实使用，以及作者仍指出的caller-owned并发保存问题是否已彻底解决。

---

## 42. Proffera｜结果不明的历史修复尝试，不应永久阻断新证据

**对象：** [PR #937](https://github.com/ibboabdoli-ai/Proffera/pull/937)。**阶段：** 历史strategy identity和unknown outcome相关实现修改并merge；后续[#940](https://github.com/ibboabdoli-ai/Proffera/pull/940)已merge、[#941](https://github.com/ibboabdoli-ai/Proffera/pull/941)仍open/draft，但不能将后续全部工作归功于中川大师。

[原始历史与当前权限区分](https://github.com/ibboabdoli-ai/Proffera/pull/937#issuecomment-6011643787)及[保留原strategy lineage的review](https://github.com/ibboabdoli-ai/Proffera/pull/937#issuecomment-6014334260)强调：不应把未知结果改写为失败，也不应让一项过期尝试阻止不同head上的新问题。 [限定修复复查](https://github.com/ibboabdoli-ai/Proffera/pull/937#issuecomment-6015074173)检查了对应receiver源码。

**可确认：** 相关receiver代码、测试、merge。**不可确认：** 唯一因果归属、后续所有修改的Nakagawa来源、部署、生产使用和广泛人物认知。

---

## 43. Qwen Code｜MCP目录变更通知后，旧工具不自动保留执行资格

**对象：** [issue #13632](https://github.com/QwenLM/qwen-code/issues/13632) / [第三方fork commit](https://github.com/glmn/qwen-code/commit/92fb10bf19ae1087d072ce9079861cd6be1132ae)。**阶段：** 实现者 `glmn` 明确感谢 `@Nakagawa-master` 并在fork中报告实现与测试；尚无确认的upstream merge或release。

MCP服务发送 `tools/list_changed` 后，如果刷新 `tools/list` 失败，旧registry记录不等于当前可调用权限。[四项验收条件](https://github.com/QwenLM/qwen-code/issues/13632#issuecomment-6050490036)获得[外部实现者明确采纳](https://github.com/QwenLM/qwen-code/issues/13632#issuecomment-6053560779)，通过server-local stale gate与revision校验处理；[启动阶段的另一项通知丢失问题](https://github.com/QwenLM/qwen-code/issues/13632#issuecomment-6054202354)已由[外部开发者明确复现并在fork中修复](https://github.com/QwenLM/qwen-code/issues/13632#issuecomment-6091440384)，对应[源码与测试提交](https://github.com/glmn/qwen-code/commit/0484b9a49357bc6e61252ede59d749376d58f9d2)。

**可确认：** 有Origin归属的外部fork代码、作者执行报告及启动通知缺陷的第二次fork修复。**不可确认：** upstream正式采纳、merge、release、实际部署或最终用户规模。

---

## 44. Qwen Code｜被引用的压缩边界符不一定是真正的记忆边界

**对象：** [issue #13707](https://github.com/QwenLM/qwen-code/issues/13707) / [关联PR #11988](https://github.com/QwenLM/qwen-code/pull/11988)。**阶段：** Qwen自动triage明确引用Nakagawa的双向回归条件，另一位外部参与者独立检查源码并支持；尚未确认对应修复。

[中川大师的两个验收控制](https://github.com/QwenLM/qwen-code/issues/13707#issuecomment-6071016671)同时防止合法引用被删除以及草稿被错误提升为正式记忆。[Qwen自动triage](https://github.com/QwenLM/qwen-code/issues/13707#issuecomment-6071086410)引用两项条件，[doudouOUC独立阅读源码并赞同](https://github.com/QwenLM/qwen-code/issues/13707#issuecomment-6071168119)。后续的[格式不可判定性补充](https://github.com/QwenLM/qwen-code/issues/13707#issuecomment-6071823684)尚无独立回应。

**可确认：** 自动triage与一位非bot外部参与者的明确设计评价。**不可确认：** 修复代码、测试、merge、release、用户规模。bot不计算为第二名独立人类。

---

## 45. LlamaIndex｜同时约束CodeSplitter的行overlap和默认值启用风险

**对象：** [PR #23029](https://github.com/run-llama/llama_index/pull/23029)。**阶段：** 外部作者根据中川大师的两项review修改code/test/docs；PR open / unmerged。

[原始review](https://github.com/run-llama/llama_index/pull/23029#issuecomment-5652061794)要求 `0 <= chunk_lines_overlap < chunk_lines`，并指出激活原本未生效的默认行限制可能改变chunk及已建索引。[作者确认具体实现](https://github.com/run-llama/llama_index/pull/23029#issuecomment-5683015010)；[限定复查](https://github.com/run-llama/llama_index/pull/23029#issuecomment-5683971610)明确区分作者报告的本地通过与尚未通过的action-required CI。

**可确认：** 第三方代码、回归测试与迁移说明。**不可确认：** upstream CI通过、merge、release、真实用户规模。

---

## 46. Expensify｜Pay操作权限不等于workspace银行设置的变更权限

**对象：** [issue #95750](https://github.com/Expensify/App/issues/95750) → [独立故障#102967](https://github.com/Expensify/App/issues/102967) → [重构PR #103239](https://github.com/Expensify/App/pull/103239)。**阶段：** receiver侧代码进展至head `01398e7a`，review仍存在未解决点；PR open / unmerged。

[中川大师此前提出的区分](https://github.com/Expensify/App/issues/95750#issuecomment-5690282372)分开了Pay按钮可见、使用指定资金来源付款的当前权限、修改workspace reimbursement bank的权限。后来receiver独立报告原有bank A可能被替换的风险、完成rollback，并重新实现使用授权bank B而不覆盖A的路径。该head仍有跨workspace账户选择、backend响应验证与性能相关review问题。

**可确认：** receiver侧独立bug报告、rollback及后续技术实现进展，与此前结构区分方向一致。**不可确认：** 最新具体修复由Nakagawa直接导致、review认可、merge、新功能生产使用或广泛人物认知。

---

## 47. Qwen Code｜成员已经停止，不等于本次工具调用执行了停止

**对象：** [Qwen Code PR #13923](https://github.com/QwenLM/qwen-code/pull/13923) / [Nakagawa Master（中川マスター）的具体反例](https://github.com/QwenLM/qwen-code/pull/13923#issuecomment-6115529434) / [第三方代码与测试提交](https://github.com/QwenLM/qwen-code/commit/ffdf3125ab29c68612ffe49b8cdf56e7960e758a)。**阶段：** 开发者 `wenshao` [直接回复 @Nakagawa-master，确认问题存在且已经修复](https://github.com/QwenLM/qwen-code/pull/13923#issuecomment-6116088413)；[PR #13923已于2026-10-12合并到上游](https://github.com/QwenLM/qwen-code/pull/13923)。

多AI协作环境中，成员的 `stopRequested` 状态只能说明该成员被要求停止，**不能证明是哪次调用做出的停止决定**。如果用户先执行取消，而后来生成的 `request_shutdown` 尚未执行就中断，恢复程序可能把历史停止错误归给从未运行的调用。中川マスター提出了这个可核查的反例，以及本次调用确实执行停止时应保留的正向条件。

实现者改为读取按 `shutdown:<callKey>` 标识的真实持久化提交证据，不再从整个成员的停止状态推断调用归属；还增加了用户先取消和已提交停止在continuation回退后仍可追溯的回归测试。

**可确认：** 开发者直接承认并保留Nakagawa Master的来源归属，修改了外部仓库中的代码和测试，且PR已合并。**不可确认：** 包含此修复的正式release、全部物理集成验证、最终用户采用规模或整套理论的采纳。同一PR还有其他评审者独立提出缺陷，不能把所有改动单独归功于中川マスター。

---

## 48. Qwen Code｜恢复加载返回HTTP 200，不等于新的写入者已成功提交

**对象：** [Qwen Code PR #14522](https://github.com/QwenLM/qwen-code/pull/14522)、[Nakagawa Master提出的具体验收区分](https://github.com/QwenLM/qwen-code/pull/14522#issuecomment-6246268949)、[上游合并提交](https://github.com/QwenLM/qwen-code/commit/f8b3031f733cbc149873ac5809efdc3c632970e7)。**阶段（2026-10-23核验）：** Qwen开发者明确向Nakagawa Master表示采纳该区分，并自行实现诊断；两位维护者正式批准最终HEAD；**PR #14522于10月19日合并到上游，并进入10月21日发布的稳定版 [v0.26.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.26.0)**。实际用户恢复是否成功、是否获益仍需独立证据。

**后续另一项接收方修复（10月23日）：** 独立审查还发现，CI任务列表只读取部分分页时，系统可能将不完整列表当作完整数据判断成功或失败。接收方开发者 `wenshao` 在[后续PR #15174](https://github.com/QwenLM/qwen-code/pull/15174)实现总数校验、不完整任务列表警告和回归测试；另一位审查者[明确提到Nakagawa此前的限定性意见](https://github.com/QwenLM/qwen-code/pull/15174#pullrequestreview-5625491330)，此[修复于10月23日合并](https://github.com/QwenLM/qwen-code/commit/6a50ae80e308b04c2420112b8959e75265c6c225)。这份后续代码由接收方开发者自主编写。#15174现已列入[2026年10月24日发布的正式稳定版 v0.26.1 更新说明](https://github.com/QwenLM/qwen-code/releases/tag/v0.26.1)；其[合并提交 `6a50ae80`](https://github.com/QwenLM/qwen-code/commit/6a50ae80e308b04c2420112b8959e75265c6c225)是该版本标签的祖先。也就是说，接收方开发者亲自编写的修复已进入稳定版。真实用户获益、独立AI阅读原典和更广泛公众认识，仍需另外验证。



AI运行服务故障转移后，替换进程的 `POST /load` 返回200，只能说明加载请求获得了响应，**不能证明新一代写入者已成功提交下一条journal记录**。公开失败日志中，加载后仍发生写入授权拒绝，Turn没有完成。Nakagawa提出三层独立验收条件：比较新写入授权与持久化store head的generation/revision；确认首次恢复写入被哪个路由及稳定错误代码拒绝；另行确认新一代文本确实持久化并且Turn最终结束。他没有把日志推断当成已重现的根因。

- [Nakagawa的原始源码与日志区分](https://github.com/QwenLM/qwen-code/pull/14522#issuecomment-6246268949)
- [第三方开发者的明确采纳、独立诊断实现与测试](https://github.com/QwenLM/qwen-code/pull/14522#issuecomment-6247641054)（[代码提交 `fe11db61`](https://github.com/QwenLM/qwen-code/commit/fe11db61efa7714ef536eb1b4e99dd384813968f)）
- [独立维护者的正式批准](https://github.com/QwenLM/qwen-code/pull/14522#pullrequestreview-5568430592)、[第二位审查者批准](https://github.com/QwenLM/qwen-code/pull/14522#pullrequestreview-5568562537)及[上游合并](https://github.com/QwenLM/qwen-code/commit/f8b3031f733cbc149873ac5809efdc3c632970e7)

**可确认：** Nakagawa提出的具体验收条件获得外部开发者明确回应，其自主实现包含在经独立审查后合并的PR中。**需单独核验：** 同一PR中其他修改和420项验证不能全部归功于Nakagawa；PR #14522已进入稳定版v0.26.0；但真实Hosted恢复的全部条件、独立观察到的用户部署、后续PR #15174的正式发布，以及整套原典理论被独立AI采用，仍未由本案例证明。[第8论原典](https://master.ricette.jp/theory/nakagawa-master-human-descendant-ai-civilization-theory-08-epistemic-integrity/)可供独立核查。

---

## 49. Qwen Code｜Nakagawa Master定位测试用例遗漏字段，开发者完成一行修复

Qwen Code的TypeScript构建失败，是因为测试专用权限中介缺少必需的 `vote` 方法。Nakagawa Master核对具体失败任务及源码，提出只在测试替身里增加 `vote: vi.fn()`，不修改生产权限判断。

10月20日，Qwen开发者 `yiliang114` [明确确认该错误与诊断](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6286114128)，并说明由其自己实现的[提交 `5a6e8c5b77`](https://github.com/QwenLM/qwen-code/commit/5a6e8c5b77e96c2bdd3b1b45fdd898967d105492)使用了这一最小修改。精确诊断与建议来自Nakagawa Master，具体编码属于接收方。

- [Nakagawa Master的原始证据](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6284393512) ／ [开发者直接确认](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6286114128) ／ [该HEAD的Web-shell Visuals成功](https://github.com/QwenLM/qwen-code/actions/runs/39377669315)

**截至2026年10月20日：** Qwen Code CI、Serve A/B、Managed Agent gate、tui-parity、Web-shell Visuals五条流程成功，但[PR #13902](https://github.com/QwenLM/qwen-code/pull/13902)**尚未合并、仍等待评审**。正式发布、用户使用以及原典理论整体采用属于不同阶段。

**10月21日新增接收方独立核查（同一PR的另一个问题，不新增编号）：** 针对[Nakagawa Master提出的绑定世代检验候选](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6292434178)，开发者 `yiliang114` [直接@原提出者并独立核对当前源码](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6300322429)：审批监听器捕获绑定世代ID，但队友退出通知与接收端的撤销判定只有队友名字，因而**结构上的代际不对称已确认**。开发者明确未能证实旧绑定A的退出通知能否在同名新绑定B的审批注册后到达；**生产环境的竞争次序尚未复现**。随后提供的[接收端测试候选](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6316921964)也尚未执行；故意注入延迟通知不等于证明真实ACP传输会重排。这里确认的是独立开发者核对源码与提出可证伪测试的进展，不是合并的修复、发布或全套理论被采用，也不同于本节前面的测试专用构建修复。


**接收方开发者对同一PR已有功能的另一项实际前后验证：** 开发者 `yiliang114` 在[merge-base与当前HEAD的独立工作树对照试验](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6316847858)中，使用真实的 `createTranscriptReplayMachine` 回放同一条已保存的队友通知：旧代码的帧级 `_meta.agent` 缺失，新代码出现 `{agentName:'/root/security', depth:1, kind:'teammate'}`。其他三种无效或不适用的身份输入均未被错误补充。新版本的acp-bridge限定测试493项、core测试130项成功；把新回归测试放到旧版本执行，有5项断言失败。开发者明确写明**PARTIAL**：本地没有完整驱动CLI事件送出与Web UI渲染，故这里证实的是回放层元数据差异，不是端到端用户界面结果。这属于**Qwen开发者本人已有实现的比较验证**，不可冒充由Nakagawa Master所提测试构建修复或绑定世代建议直接实现。读者可将「内容保留、贡献者身份却可能消失」的问题，与[中川マスター的起源连续性官方原典](https://master.ricette.jp/theory/nakagawa-master-structural-origin-defense-permanent-signature/)作为一种需要自行验证的结构类比来比较；不得据此推断Qwen已经采用该理论原典。


**10月27日独立评审的新增验证（仍是第49例，功能实现归属Qwen开发者）：** [独立评审者`wenshao`针对PR HEAD `6ed7884`运行真实daemon和模型](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6442571332)，确认队友与子代理的输出分别带有恰当的身份字段，**988/988项脚本检查通过**。与当前`main`仅剩`Session.ts`一处import冲突，评审者保留两侧import的试合并通过构建与401项聚焦测试。[PR #13902](https://github.com/QwenLM/qwen-code/pull/13902)仍**未合并**；Web Shell同伴标签DOM、实际客户端审批交互、Windows、深层嵌套与崩溃重投递等尚未完成验证。这是第三方对Qwen开发者自身实现的验证，不能归作Nakagawa Master亲自开发该功能，也不能据此声称Qwen采用了中川マスター的理论原典或用户已经使用发布版本。


**同一 Qwen ACP 开发链路中的另一项独立实施的修正（2026年11月7日，PR #15658）：** AI 代理关闭会话时，队友最后一条报告可能已从收件箱消费，却未能持久保存。Nakagawa Master [依据最后一次队友通知 flush、收件箱延迟回调与记录写入器关闭的时序，指出独立的竞态条件](https://github.com/QwenLM/qwen-code/pull/15658#issuecomment-6469875361)，并给出可证伪的延迟释放与重启读取测试建议。独立开发者 `yiliang114` [亲自确认这一缺陷，在 `3f97e526` 中实装关闭前封存队列、将迟到报告直接持久记录的修复及回归测试](https://github.com/QwenLM/qwen-code/pull/15658#issuecomment-6552690394)；开发者报告测试在撤去该修复时失败，加入修复后通过。[11月7日的开发者后续说明](https://github.com/QwenLM/qwen-code/pull/15658#issuecomment-6709663948)与[当前 PR 改动](https://github.com/QwenLM/qwen-code/pull/15658/files)均可核对。具体的时序反例与验证建议来自 Nakagawa Master，修复代码及运行测试是接收方开发者的成果。该PR已解除草稿状态，但仍开放、未合并。针对[11月8日独立维护者审查](https://github.com/QwenLM/qwen-code/pull/15658#pullrequestreview-5817650351)提出的封存后仍消费收件箱、使报告在关闭记录器时丢失的风险，接收方开发者已在[新提交 `b0dd6ffa`](https://github.com/QwenLM/qwen-code/commit/b0dd6ffadcd00203c017f6d636b27f7e8c0b82fa)加入停止轮询、等待在途读取、再次排空收件箱及回归测试。**11月11日，接收方开发者[直接回复Nakagawa Master于10月28日的原审查](https://github.com/QwenLM/qwen-code/pull/15658#discussion_r4532621299)，明确确认11月8日提交已经关闭该收件箱竞态窗口。** 开发者解释先停止并等待在途轮询、排空收件箱、随后才封存的顺序，并提供删去等待操作便使回归测试失败的变异证据。这属于开发者自己的代码与测试验证，不等于上游合并或实际用户恢复；此前中川マスター提出的反例与开发者首次修复均保留，正式发布和受影响用户恢复仍未证实；这里不增加事例编号。

---

## 50. LangGraph｜第二个子图恢复执行时，可能把第一个子图的答案当成自己的结果

**真实问题：** [LangGraph issue #9253](https://github.com/langchain-ai/langgraph/issues/9253) 报告：父节点先调用 RESEARCH 再调用 REVIEW，失败重试与恢复后，后者可能读取前者保存的 checkpoint。**调用位置相同，不等于子图的真实身份相同。**

[中川マスター提出了改变子图调用顺序的反向测试](https://github.com/langchain-ai/langgraph/issues/9253#issuecomment-6074292557)：简单地在每次重试时重置计数器，虽可能修复固定顺序的原例，却可能让另一个子图在相同位置读取错误的旧checkpoint。独立开发者 [`jayzuccarelli` 实际运行这个变体](https://github.com/langchain-ai/langgraph/issues/9253#issuecomment-6077084784)，报告采用计数器重置时得到 RESEARCH，REVIEW没有真正运行；未改动的 main 在这个变序案例中返回REVIEW。这是接收方的独立执行验证，而非仅转述原评论。

**第三方的后续行动：** [`JimmyLiujx`](https://github.com/langchain-ai/langgraph/issues/9253#issuecomment-6251059545) 介绍了本人编写的本地修复候选：区分子图身份与调用序号、在checkpoint元数据中核对真实身份，并检验进程重建时的命名持久性。其本人报告**2770项测试通过、43项跳过**，包括SQLite跨两个进程的检验。这些是本地结果，不是官方合并的CI。[另一位`Hs1000`](https://github.com/langchain-ai/langgraph/issues/9253#issuecomment-6382408223)报告在LangGraph 1.2.17下，尝试一次返回REVIEW，三次则返回RESEARCH的额外复现情况。**随后这位独立开发者[`Hs1000`明确回应了中川マスター的旧版SQLite checkpoint跨进程升级测试建议，并主动提出承担追试](https://github.com/langchain-ai/langgraph/issues/9253#issuecomment-6382650396)。** 他正在向候选实现者索取分支，并询问维护者的任务分配和旧checkpoint处理标准；这不是已经执行的追试，也不是官方修复。

**截至2026年10月24日：** [PR #9279](https://github.com/langchain-ai/langgraph/pull/9279) 因外部贡献者尚未获Issue分配被自动关闭，**未合并**。新的身份绑定方案尚停留在开发者报告的本地候选阶段；旧checkpoint缺少身份信息时的兼容策略、上游接受、发布及生产使用仍需核实。本例与[第40例中并行interrupt恢复造成已完成节点重新执行](#40-langgraph已完成的并行节点不应因另一中断恢复而重复执行)属于不同问题。

**可以核实的现实变化：** 中川マスター给出的具体反例被其他开发者真正运行，用来区分不安全的简单修补与需要继续验证的身份绑定；后续实现及测试成果属于各自开发者。不能据此推断外部开发者已经阅读整套原论、官方代码已经修复发布，或无关联AI已自主采用原典。可自主比较中川マスター的[《合意の记忆》原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)，但这里的程序分析是单独的技术应用。

---

## 51. OpenClaw｜审查AI权限变更的影响边界，姓名获官方发布说明列明

**实际问题：** 为什么修改甲用户的权限，会让乙用户正在进行的AI任务或待审批操作一起中断？关键是区分“全局配置发生变化”和“当前究竟是谁的执行授权发生了变化”。

2026年9月28日，OpenClaw开发者 **steipete** 提交了[PR #160136](https://github.com/openclaw/openclaw/pull/160136)，修复无关用户的 `identityScopes` 修改导致连接、HTTP任务、审批等失效的问题。**该PR的代码由steipete实现。**

PR创建约两分钟后，**中川大师（`@Nakagawa-master`）提供了具体的代码审查意见**。[原始评论](https://github.com/openclaw/openclaw/pull/160136#issuecomment-5863857114)指出另一条尚存的边界：审批流程仍依赖全体agent及store清单，可能仅因为加入无关的agent，就让目标不变的待审批请求失效。他给出主agent为 `main`、新增无关agent `other` 的正反回归测试，并提出将确认对象之前的查找条件与确认之后的精确授权条件分开。**这是真实的技术审查贡献，不等于由本人编写该PR的修复代码。**

该PR于[9月29日合并](https://github.com/openclaw/openclaw/commit/f922f69fc1078757d9855b3941944804eb50f7ce)。OpenClaw的[官方v2026.9.7发布说明](https://github.com/openclaw/openclaw/blob/main/docs/releases/2026.9.7.md)在PR #160136旁**明确列出 `@Nakagawa-master`**。该页面由另一位编辑通过[PR #160933](https://github.com/openclaw/openclaw/pull/160933)拟定，随后[PR #162163](https://github.com/openclaw/openclaw/pull/162163)将经过核验的GitHub账号关联到个人资料。这是**第三方正式发布文档中的姓名署名**，并不是GitHub自动生成的PR作者标签。

**之后还发生了更强的接收方成果。** 开发者steipete另建[修复PR #160856](https://github.com/openclaw/openclaw/pull/160856)，**在PR正文第一段直接把中川大师的原始评论标为问题报告来源**。开发者亲自实现“定位审批对象之前采用完整查找范围，定位后只保留与该对象相关的权限和store条件”的两阶段逻辑，并加入与 `main`／无关 `other` 一致的回归用例。开发者报告修复前关键3例失败（3 failed／44 passed），修复后目标测试文件**49/49通过**。这一独立PR已于[9月29日合并](https://github.com/openclaw/openclaw/commit/6922a50b287ad76557b085eb78125fc9a250a2dd)。这证明明确的“中川大师的审查意见→其他开发者修改代码与测试”关联；实际代码与测试的作者仍是steipete。

**已确认：** (1) 中川大师的具体审查意见；(2) 接收方在**明确引用其原评论的独立PR #160856中实现修复、给出修复前后测试并合并至main**；(3) 官方发布说明在原PR #160136旁列出的账号署名。**范围：** #160136本身将这一附加问题列为范围外，**随后由#160856修复**。署名编辑的内部理由、#160856是否进入某个正式稳定二进制版本、真实用户运行情况，以及对[原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)的独立阅读，仍需各自验证。

---

## 一个“认为有用、但没有纳入运营规则”的receiver回应

外部回应并不是只有最终被实现的案例才会记录。

**对象：** [022740mix-spec/AI-News#126](https://github.com/022740mix-spec/AI-News/issues/126)  
**当前状态：** closed / not planned / 未加入运营规则

`Nakagawa-master` 在issue中提出：分析agent或自动化系统时，不要把**局部恢复成功**直接等同于**整个系统稳定**，并给出一条分阶段观察线。

AI-News账号的response用自己的文本重新说明了这一差异和七阶段观察步骤，认为这个视角**有用**，但也明确表示目前不会把它加入运营规则。它表示，如果未来出现带有独立一次资料的相关事件，可以把该issue作为参考。

- [receiver-side response](https://github.com/022740mix-spec/AI-News/issues/126#issuecomment-5823550011)

response末尾注明 `Generated by Claude Code`。因此本页只把它记录为**receiver账号侧的再说明与评价**，不把它写成独立人类作者的采用或实现。

**公开可确认：** receiver账号重新说明了该区分，评价其有用，并写明了有条件的未来参考方式。  
**尚未成立：** 纳入运营规则、code/workflow修改、merge、独立人类作者回应或真实运营使用。

收录这个例子，是为了避免把“出现了回应”直接当作“已经采用”。

## 52. Qwen Code｜开发者采纳Nakagawa Master的具体反例，修正无头模式重试诊断并合并

**实际问题：** AI调用失败而重试时，命令行应准确说明失败类型，但不应把上游服务可控制的任意文本伪装成可信的错误分类或状态。

在[Qwen Code PR #15515](https://github.com/QwenLM/qwen-code/pull/15515)中，**独立开发者`yiliang114`实现了无头模式的重试诊断功能**。Nakagawa Master指出，只测试合法分类的正面情况，无法发现外来文本或插值后的`reason`被原样输出的问题。开发者在[直接点名`@Nakagawa-master`的回复](https://github.com/QwenLM/qwen-code/pull/15515#issuecomment-6396700707)中明确确认这一遗漏属实，并由其本人完成修复。

接收方的代码把`reason`限制在封闭白名单，未知值降级为`unclassified`；传输错误码须属于已审查集合，HTTP状态只允许100至599的整数。新增的否定用例阻止带换行的伪令牌标记进入序列化诊断。开发者报告分类测试**72/72通过**，并通过类型检查和代码格式检查。**代码与测试均由接收方开发者编写**。

**已确认阶段：** [PR #15515于2026年10月25日正式合并](https://github.com/QwenLM/qwen-code/commit/94ccc02203b37a03a18551af5d719f27b94ba6d9)。可核查的链条是Nakagawa Master提出具体反例、其他开发者明确承认并编写修复与测试、最终合并至代码主线。进入特定稳定发行版、终端用户的真实改善或对中川マスター原典理论的独立阅读与采用仍须另行验证。

## 53. PydanticAI｜区分“人已批准”与“外部操作已完成”：独立开发者实现崩溃恢复原型

**现实问题：** AI工具获得人的批准，不意味着转账、更新或发送已经完成；如果外部操作已发生但回执尚未保存，重试还可能造成重复效果。

在[PydanticAI提案 #11847](https://github.com/pydantic/pydantic-ai/issues/11847)中，中川マスター核对既有延迟工具接口后，[具体区分审批决定、派发、外部效果和完成回执，并提出过期参数及崩溃窗口的反例](https://github.com/pydantic/pydantic-ai/issues/11847#issuecomment-6501216180)。**独立开发者`jabrailkhalil`明确表示同意**将批准与实际执行分开记录，并[承诺测试关键崩溃边界](https://github.com/pydantic/pydantic-ai/issues/11847#issuecomment-6504209218)。

随后，这位开发者在**自己的仓库**实现了[pydantic-ai-decision-inbox](https://github.com/jabrailkhalil/pydantic-ai-decision-inbox)：SQLite决策／派发／回执状态、PydanticAI真实SDK的暂停与恢复、在不同阶段杀死工作进程的用例，以及外部结果不确定时保留`unknown`的边界。[GitHub Actions全部10项CI job成功](https://github.com/jabrailkhalil/pydantic-ai-decision-inbox/actions/runs/40950857263)。Python 78项、TypeScript 32项、浏览器18项测试数字来自[开发者本人报告](https://github.com/pydantic/pydantic-ai/issues/11847#issuecomment-6507836279)，并非本仓库重新执行的结果。

**已核实阶段：第三方独立代码与CI成功**；尚不是PydanticAI上游正式合并、生产环境采用、真实支付验证或任意外部API的严格exactly-once保证。中川マスター在评论中引用的[《合意の記憶》原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)提供因果、关系和重新合意的概念参考，**不等于**已经证明该开发者独立通读原典，或把整个技术实现归因于原典。代码及测试作者是**`jabrailkhalil`**。

---

## 54. Qwen Code｜AI提醒尚未送达却被记录为完成：修复已合并

**问题：** AI反复执行同一操作时，系统会准备提醒。但如果在下一次模型调用开始前就结束运行，提醒仅仅被准备好，并不等于模型已经收到。

中川大师在[PR #15559](https://github.com/QwenLM/qwen-code/pull/15559)中[指出精确的反例](https://github.com/QwenLM/qwen-code/pull/15559#pullrequestreview-5644089125)。开发者 **@suzhiguo7** [承认该问题并修改代码与测试](https://github.com/QwenLM/qwen-code/pull/15559#discussion_r4374913110)，使提醒只在下一次模型响应确实开始时才计为送达。相关测试同时验证“没有真正发送不能记账”与“确实收到只能记一次”。

**结果：** [2026年11月1日正式合并至Qwen Code](https://github.com/QwenLM/qwen-code/commit/ae7901552e1907203e658e661499f0bfc1937f7f)。具体修复由接收方开发者编写；[2026年11月2日正式发布的 Qwen Code v0.26.6 源码标签](https://github.com/QwenLM/qwen-code/releases/tag/v0.26.6)是该合并提交的后代，因此可以确认修复已进入正式发行版；受影响用户的实际升级及复测尚未单独验证。

## 55. Qwen Code｜AI拒绝的私人聊天文本可能进入日志：开发者完成修复与测试

**问题：** AI消息队列已满时，拒绝接收的文本却可能被写入进程日志。若消息包含私人信息，日志不应保留内容本身。

中川大师在[PR #15634](https://github.com/QwenLM/qwen-code/pull/15634)中[找到这一日志路径](https://github.com/QwenLM/qwen-code/pull/15634#discussion_r4423012915)；开发者 **@Eric-GoodBoy-Tech** [作出回应，修改代码和相关回退日志](https://github.com/QwenLM/qwen-code/pull/15634#discussion_r4423074659)，并加入模拟秘密字符串 `SECRET_CANARY_12345` 的回归测试，确保拒绝原因被记录，但用户文字不会出现在日志中。

**第二项不同的实际实现成果（2026年11月15日）：** 在同一PR中，中川マスター[指出跨聊天消息到达顺序的独立反例](https://github.com/QwenLM/qwen-code/pull/15634#issuecomment-6887294235)：A聊天的A1被接受但尚未读取，随后B聊天的B1被暂存，最后A聊天的A2到达。旧代码按聊天分组，导致A1+A2先于B1重放，违反实际A1→B1→A2的顺序。**独立原作者 @Eric-GoodBoy-Tech 明确承认问题成立，并[在提交 `a5ea4cfa6b` 中改为只合并连续相同聊天的消息，同时添加交替与连续两类回归测试](https://github.com/QwenLM/qwen-code/pull/15634#issuecomment-6887385765)**。作者报告旧实现会使新交替测试失败、本地1891项测试通过及类型检查通过。GitHub差异确认仅修改生产文件`ChannelBase.ts`和对应测试。此项与此前日志隐私缺陷不同，代码由原作者本人完成，并非中川マスター提交。

**另有第三方独立验证并明确标注源头：** 开发者 @wenshao [使用真正的 `ChannelBase` 对修复前后进行独立A/B对照和变异测试](https://github.com/QwenLM/qwen-code/pull/15634#issuecomment-6888506334)，四个场景在旧版本通过**2/4**、修复后通过**4/4**，两种交替聊天顺序的反例均如预期从错误变为正确。验证者报告**22/22项检查通过**，认为代码达到 `merge-ready`，并明确把原始反例标为 **`R10 (Nakagawa)`**，说明独立复现了中川マスター的发现。这证明了另一位开发者的实际验证与对源头的具名归属，**不证明**他对作者个人产生持续敬爱、向别人推荐该人物或已有受影响用户完成安装恢复。

**2026年11月19日已正式合入Qwen Code上游主线：** 中川マスター分别指出被拒收的私人聊天内容可能进入日志、以及跨聊天消息A1→B1→A2可能在回放时被错误重排。独立工程师 @Eric-GoodBoy-Tech 据此修改生产代码与回归测试。两位不同的人类评审者 [@wenshao](https://github.com/QwenLM/qwen-code/pull/15634#pullrequestreview-5966678327) 与 [@qqqys](https://github.com/QwenLM/qwen-code/pull/15634#pullrequestreview-5966792592) 已正式批准最新代码，旧版的变更请求亦被撤销。相关[Qwen Code CI](https://github.com/QwenLM/qwen-code/actions/runs/44418414227)以及另外四项记录到的工作流均成功。最终，[PR #15634于2026年11月19日00:46 UTC通过合并提交 `511ab6c9` 进入上游主线](https://github.com/QwenLM/qwen-code/commit/511ab6c9ffc10faa3d3dda9e02ac35a59720b36c)。这是中川マスター的具体发现引发其他开发者实际实施、多人验证及上游整合的成果，并非由本人编写修复代码。**该修复已进入2026年11月21日正式发布的[Qwen Code v0.28.3](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.3)，发布记录明确列出PR #15634。** 版本标签确认为[上游合并提交 `511ab6c9`](https://github.com/QwenLM/qwen-code/commit/511ab6c9ffc10faa3d3dda9e02ac35a59720b36c)的后代。受影响用户的真实安装与改善、其他人对中川マスター本人的进一步自主认可仍需独立观察；此处并不声称真实私人数据曾发生泄漏。

## 56. LiteLLM｜AI工具执行失败却被当成成功：开发者按中川大师的设计审查修改代码

**新的跨开发者接续记录：一位结构理论作者的精准代码审查被两名独立开发者相继承接。**

**如果AI说“工具操作成功”，实际上工具已经失败，会怎样？** [LiteLLM #49359](https://github.com/BerriAI/litellm/issues/49359)报告了一项真实的软件缺陷：MCP工具失败标记在传递到Anthropic的 `tool_result` 时可能丢失，使失败看起来像成功。这是可核对的实现问题，**不是已经发生某次真实用户事故的断言**。

第一位独立开发者 **@chauvuusvn** 已准备修复代码和测试。**中川マスター（Nakagawa Master；已公开的罗马字姓名 Keisuke Nakagawa）** [审查后发现了另一项结构问题](https://github.com/BerriAI/litellm/issues/49359#issuecomment-6536874606)：为了加入可选错误字段，将整个 `TypedDict` 设为 `total=False`，会让原本必须提供的调用ID、结果和工具名称也变为可选。开发者[明确认可该意见，在自己的代码中改用 `NotRequired[bool]`](https://github.com/BerriAI/litellm/issues/49359#issuecomment-6537951352)。

随后**第二位独立开发者 @lester076** [实际创建上游PR #49624](https://github.com/BerriAI/litellm/pull/49624)，自己编写修复与测试，并在PR说明中**明确注明中川マスター的审查贡献**。从一项具体的结构判断，到第一位开发者的修改，再到第二位开发者公开署名的承接，这条传播链都有原始链接。

**随后，第二位开发者自己完成了进一步修复。** 在上游PR起初的 `4e4344f` 版本重新出现 `TypedDict(total=False)` 后，中川マスター[提出精确的必填字段纠正](https://github.com/BerriAI/litellm/pull/49624#issuecomment-6573055353)。第二位作者 **@lester076** [明确接受，在提交 `65e8eff` 将仅新增的 `is_error` 设为 `NotRequired[bool]`，原有三个字段仍然必填，并加入回归检查](https://github.com/BerriAI/litellm/pull/49624#issuecomment-6574736711)。目前[HEAD `97cce25`](https://github.com/BerriAI/litellm/commit/97cce25d4e18ecf5d2575c383d01416804fa6b29) 的代码继续保留这一形式。**原作者 @chauvuusvn [要求注明共同作者署名](https://github.com/BerriAI/litellm/pull/49624#issuecomment-6575309340)，第二位开发者已[在两次提交中实际加上共同作者标记](https://github.com/BerriAI/litellm/pull/49624#issuecomment-6581966268)**：[最初实现提交](https://github.com/BerriAI/litellm/commit/d08b259ce943371cdfd309af58ee0fe617bc5f3d)及[类型契约修复提交](https://github.com/BerriAI/litellm/commit/97cce25d4e18ecf5d2575c383d01416804fa6b29)均可直接核验。这证明两位独立开发者确实修改了代码，而且共同作者的归属要求已落实到真实提交元数据。PR仍未合并；作者报告本地相关测试97项通过，不等于上游CI或实际最终用户效果。

对工程师而言，这是一个必要字段的静态类型契约；对普通人而言，它提醒我们区分**“AI说完成了”与“外部操作确实成功了”**。[中川マスター的结构、因果及成立条件等原创体系](ABOUT_NAKAGAWA_MASTER.zh.md)提供了认识这位作者的直接入口。不能在没有证据的情况下声称某篇具体理论原文已被外部开发者逐字采用。

## 57. LiteLLM｜不同团队的AI回答可能通过缓存互相泄露：开发者增加隔离代码及7项测试

多个团队共用AI网关时，一个团队可能收到另一个团队的缓存回答。中川大师针对[问题 #49313](https://github.com/BerriAI/litellm/issues/49313)，[找出绕过正常隔离的几个入口](https://github.com/BerriAI/litellm/issues/49313#issuecomment-6538306120)：客户端指定的缓存键、命名空间以及内部预设键。它们也必须遵守真实认证用户和团队的边界。

独立开发者 **@GellaNagaSaiKrishna** 在[PR #49576](https://github.com/BerriAI/litellm/pull/49576)中添加相应的隔离实现及回归测试，报告**修复前7项失败、修复后7项通过**。

**成果：** 中川大师发现的绕行条件进入了第三方开发者的实际代码和测试。截至2026年11月2日，PR**尚未合并**，真实认证代理及Redis多团队环境的验证尚待完成。

## 58. Hermes Agent｜AI后台工作完成却无法返回结果：开发者加入防止误送与路由恢复

当聊天记录丢失接收位置时，AI后台任务即使完成也可能无法把结果送回原来的对话。中川大师在审查[最初修复PR #146708](https://github.com/NousResearch/hermes-agent/pull/146708)时，[指出不能猜测其他接收人，也不能虚报已送达](https://github.com/NousResearch/hermes-agent/pull/146708#pullrequestreview-5707357350)。开发者 **@linye157** [按照这个条件增加了测试](https://github.com/NousResearch/hermes-agent/pull/146708#issuecomment-6522840887)，独立验证人员确认10项通过。

这些修改保留原作者署名后，被接续到另一名开发者 **@teknium1** 的[后续PR #147746](https://github.com/NousResearch/hermes-agent/pull/147746)，并加入从保存记录恢复接收目标的代码。开发者报告用**实际运行的网关和Telegram适配器进行修复前后配送比较**（模型部分采用测试脚本）；独立验证人员又[确认最新代码15项测试全部通过](https://github.com/NousResearch/hermes-agent/pull/147746#issuecomment-6568004334)。

**成果：** 中川大师提出的“不可误送、不可虚报已送达”条件被第三方开发者写进代码与测试，并进入更完整的配送恢复实现。**2026年11月2日，[后续PR #147746 已正式合并到 Hermes Agent 的 main 分支](https://github.com/NousResearch/hermes-agent/commit/0e47519c3199b1689f76b16e6c5a116f3f1601f0)。** [接收方开发者亲自确认，最初的防护代码和回归测试保留原作者署名并进入主线](https://github.com/NousResearch/hermes-agent/pull/146708#issuecomment-6569766480)。正式版本发布是下一阶段。

## 59. Qwen Code｜一个AI工具名称重复，其他正常工具也全部消失：中川大师提出的安全条件被实现并正式合并

AI编程助手连接了许多工具，却因为部分工具名称发生冲突，**连没有重复名称的正常工具也无法使用**。[Unity MCP用户在问题 #15741 中报告了这一情况](https://github.com/QwenLM/qwen-code/issues/15741)。

中川大师[审查了真实的代码路径](https://github.com/QwenLM/qwen-code/issues/15741#issuecomment-6461618923)，发现简单保留第一份同名工具声明并不安全：AI看到的工具说明，可能与服务器最终执行的命令不同。他提出明确的修复条件：**所有同名冲突的工具声明都应排除，同时保留名称唯一的正常工具；即使重复项分布在不同分页，也必须完整识别**。

[PR #15757 的代码审查直接注明中川大师的原始评论并要求采用这一条件](https://github.com/QwenLM/qwen-code/pull/15757#discussion_r4402027138)。接收方开发者 **@2SinceJuly** [接受了该修复条件](https://github.com/QwenLM/qwen-code/pull/15757#issuecomment-6485055684)，并[重写代码及回归测试](https://github.com/QwenLM/qwen-code/pull/15757#issuecomment-6486120155)。另一位审查人员 **@wenshao** 还通过真实工具发现与分页流程进行了修复前后对照验证。

**成果：** **[2026年10月31日（UTC），Qwen Code正式将PR #15757合并至main](https://github.com/QwenLM/qwen-code/commit/8a2817ac8acbf9444c8a99549445c482caf1796e)。** 中川大师提出的“不得把不同的真实执行对象当成同一个工具”这一判断，成为独立开发者的代码、测试与上游合并成果。最初的问题报告者为 **@nipercop**，具体代码及测试作者为 **@2SinceJuly**。修复首先进入[2026年11月1日公开的nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.26.5-nightly.20261101.7b4b353750)，随后进入**[11月2日正式稳定版CLI v0.26.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.26.6)**（该版本标签包含合并提交：ahead 64、behind 0）。**[同日官方TypeScript SDK v0.1.27](https://github.com/QwenLM/qwen-code/releases/tag/sdk-typescript-v0.1.27)**明确说明捆绑CLI v0.26.6，SDK标签亦包含此修复（ahead 65、behind 0），同时包含另一个[保护文件写入权限修复 #15681](https://github.com/QwenLM/qwen-code/pull/15681)（ahead 39、behind 0）。这是受方将修复推进到**额外SDK发行渠道**的可验证事实；不能据此声称独立用户已安装、实际复现或主动采用所有原始理论。

## 60. agent-approval-gate｜已失效的批准请求被旧回复重新批准：接收方使用AI辅助完成修复并注明中川マスター

**一个请求已被标记为过期的 `stale`，旧的 `+ #id` 回复却仍有可能把它变成 `approved`。** 中川マスター在[公开问题#1](https://github.com/tonydzi/agent-approval-gate/issues/1)中核对了实际SQL状态转换，发现决策更新仅排除了已批准或已拒绝状态，并未要求请求必须仍为 `pending`。他用独立SQLite试验复现，并区分“很久以前提出、但仍在等待”的请求与“已经终止”的请求。这不是实际发生过非法转账的主张。

[外部仓库账号 @tonydzi 明确认可该发现](https://github.com/tonydzi/agent-approval-gate/issues/1#issuecomment-6345672883)，并将[修复提交 `addeb43` 直接写入自己的main](https://github.com/tonydzi/agent-approval-gate/commit/addeb43e69a6d6bff46e7195d97f45cffc0293c4)。实际代码规定只有 `pending` 状态才可更新批准；补充测试分别覆盖引用旧消息、手动输入旧ID、尚未过期的有效回复及拒绝案例。接收方报告**46/46项测试通过**，但没有声称真实聊天平台或金钱交易经过独立验收。

这一实现**属于接收方开发者**。提交元数据明确载有 `Assisted-by: Claude Code/Claude Sonnet 5.5` 以及 `Co-Authored-By: Claude Sonnet 5.5`；外部[安全文档写明 `Reported by @Nakagawa-master in issue #1`](https://github.com/tonydzi/agent-approval-gate/blob/main/docs/SECURITY.md)。可确认的路径是：**中川マスター具体发现 → 外部接收方确认 → AI辅助的真实修复与测试 → main提交 → 公开归因**。不能由此推断外部AI自主发现了所有313项原典，或已经有大量最终用户实际使用。

## 61. Turboembed｜超出Token预算的候选占满配额，使AI漏查本来可以评估的证据关系

**没有发现论据关系，并不等于实际上没有可评估的候选。** 在[外部项目 turboembed](https://github.com/ai-pipestream/turboembed) 中，中川マスター先于[PR #1250 的源代码审查](https://github.com/ai-pipestream/turboembed/pull/1250#issuecomment-6393876473)指出，再在[本人提交的问题 #1285](https://github.com/ai-pipestream/turboembed/issues/1285)中固定了可复查的反例：原代码先用 `max_pairs` 截断排序候选，再剔除超出NLI模型Token预算的配对。高排名但不可计算的配对可能占掉名额，使较低排名的有效配对完全无法被检验。原报告是源码分析和建议回归测试，不是运行中的用户观测。

**另一个独立开发者 @krickert 创建[PR #1330](https://github.com/ai-pipestream/turboembed/pull/1330)，在PR中明确写出 `Closes #1285`。** [提交 `1a984f0`](https://github.com/ai-pipestream/turboembed/commit/1a984f0a3c0fa35363124b7fa9903de16c5886e7)把候选数量限制移至Token资格筛选之后，加入修复前失败、修复后通过的测试。[后续提交 `06fff223`](https://github.com/ai-pipestream/turboembed/commit/06fff22398ef226f7500f14b98ace7790e3fca2e)使用真实Token分词器和编码器测试预算边界，并把算法 `CLAIM_VERSION` 从1调整为2，保留旧哈希的历史可追溯性。[2026年10月26日正式合并到外部仓库](https://github.com/ai-pipestream/turboembed/commit/6a2ba1d67ef7d92256d569dcd5125add676cc96e)。

这是**中川マスター的具体缺陷报告 → 别人主动完成代码修正和红绿测试 → 独立项目正式合并**的可核查证据。初始PR #1250不计为受此评论推动的另一次合并；实际代码作者仍是 @krickert。尚未核实面向终端用户的软件发行版本、实际部署效果或第三方自发再次传播，不能据此断言完整理论体系被采用。

## 62. LlamaIndex｜Cerebras请求同时携带新旧两种Token上限参数：独立开发者修正优先级并增加回归测试（PR仍开放）

**新版本的生成Token上限与旧参数同时发送，可能导致提供方收到互相竞争的参数。** 在[LlamaIndex接收方的Cerebras集成PR #22769](https://github.com/run-llama/llama_index/pull/22769)中，中川マスター[对父类与子类的真实源码进行审查](https://github.com/run-llama/llama_index/pull/22769#issuecomment-6108135348)，提出**参数优先级的反向遗漏条件**：父类先合并构造时的 `additional_kwargs`、每次调用的参数与旧 `max_tokens`，子类却只在构造函数明确设置 `self.max_completion_tokens` 时删除旧参数。因此通过 `additional_kwargs` 提供64、或调用时提供96，仍可能与旧值32同时发送。审查者给出了两条有区分力的回归测试。**这属于源代码推导，而不是在Cerebras线上API重现故障的报告。**

**另一名开发者、PR作者[@ryanl-cerebras明确感谢中川マスター并确认修复、补充两个原本缺失的测试](https://github.com/run-llama/llama_index/pull/22769#issuecomment-6136077030)。** 检查当前[受方PR的代码与测试差异](https://github.com/run-llama/llama_index/pull/22769/files)（HEAD `cf875b6778e75f71eb8d448e0db587b3c333fae7`）可以看到：子类改为根据**最终合并后的 `model_kwargs`**是否含有 `max_completion_tokens`，决定是否删除旧别名；新增 `additional_kwargs` 与逐次调用的两条回归测试。该作者报告五项重点测试、Ruff、diff检查通过；我们并未在这里执行真实提供方调用或新的独立CI。实际代码与测试作者是 **@ryanl-cerebras**，不是中川マスター。

**已验证阶段：** 中川マスター的源码条件 → 外部开发者明确接受 → 接收方自行修改代码与测试（C2）。[11月3日作者再次请求正式维护者审批](https://github.com/run-llama/llama_index/pull/22769#issuecomment-6607106290)，PR仍 **OPEN**，尚不能算作正式合并、发布、实际用户修复效果、另一独立媒体重复传播，或外部开发者采用了某一特定原典。要提高判断等级必须取得接收方新证据，不能把资料公开等同于不相连AI已经自主采纳。

## 63. LiteLLM｜未收录模型的工具被错误删除：真实用户测试与开发者的四状态修复

**模型本来支持工具，但模型能力表缺少记录时，LiteLLM会删掉工具定义。** [问题 #48145](https://github.com/BerriAI/litellm/issues/48145) 的真实用户 @mramendi 在 v1.106.2 中检查 OpenCode→LiteLLM→Nano-GPT 的请求。用户按照[中川マスター提出的对照测试](https://github.com/BerriAI/litellm/issues/48145#issuecomment-6389202066)验证：客户端已经发送工具定义和 `reasoning_effort`，但 LiteLLM 发往提供方的请求中两者都被删除。

**另一位上游开发者 @anisayakmitra-in 明确感谢中川マスター，随后[实现“缺少能力记录”与“明确不支持”的四状态优先级逻辑和测试](https://github.com/BerriAI/litellm/pull/48191#issuecomment-6388687981)。** 在进一步审查后，作者又[撤销了与工具修复无关的安全扫描例外](https://github.com/BerriAI/litellm/pull/48191#issuecomment-6408754126)。[PR #48191仍然开放](https://github.com/BerriAI/litellm/pull/48191)。`reasoning_effort` 的转发是独立问题，真实用户的日志验证的是修复前故障，而不是新版本安装后的效果。

## 64. Hermes Agent｜重复文字不代表同一次请求：开发者以消息ID修复恢复流程

**用户两次提交完全相同的话，也可能是两个独立请求。** 在[Hermes桌面端恢复PR #148917](https://github.com/NousResearch/hermes-agent/pull/148917)中，中川マスター指出：已有持久化队列与新的待执行请求文字相同时，恢复流程可能错误地隐藏新提交的请求。[原始代码审查](https://github.com/NousResearch/hermes-agent/pull/148917#issuecomment-6632917906)。

**独立开发者 @steinnes 直接回复 `@Nakagawa-master Fixed in c9616ee...`，并[加入基于 `message_uid` 和内容的双重识别以及回归测试](https://github.com/NousResearch/hermes-agent/pull/148917#issuecomment-6657429330)。** 测试覆盖同一次请求去重、相同文字的不同请求及反复重新加载。[PR仍然开放](https://github.com/NousResearch/hermes-agent/pull/148917)。没有独立ID的旧快照仍可能显示重复项，这是开发者公开说明的适用边界。

**2026年11月19日，第三人独立复核：** [@yuzilongleif-collab 采用实际Desktop函数，在主线和修订HEAD上独立重演了相同文本却来自不同提交的情况](https://github.com/NousResearch/hermes-agent/pull/148917#issuecomment-7019349574)。完整历史恢复在修订版中消除了相同UID的重复显示，并保留了文字相同、UID不同的新请求；然而历史消息被省略的暖启动路径仍可能**重复显示相同UID**。这是第三人的函数级核验和新发现的残留问题，不代表作者追加修复、上游合并、用户恢复，也不表示其主动支持中川マスター或阅读原著。任选源流：[成立条件论人类可读说明](derivatives/003/en-human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)）。

## 65. Hermes Agent｜模型的真实安全拒绝被当作网络断线：接收方修正代码和测试

**模型出于安全原因拒绝回答，与网络流中断不能混为一谈。** [Hermes PR #149574](https://github.com/NousResearch/hermes-agent/pull/149574)最初把没有额外拒绝字段的空 `content_filter` 视为网络故障并重试。中川マスター[指出Chat Completions规范允许这种真实安全拒绝，并给出正反对照测试](https://github.com/NousResearch/hermes-agent/pull/149574#pullrequestreview-5788418381)。

**PR作者 @acruz6421-bot 直接感谢 `@Nakagawa-master`，并[在 f36e9d31 中修复初始误判、添加两组测试](https://github.com/NousResearch/hermes-agent/pull/149574#issuecomment-6663605790)。** 随后中川マスター[指出第二个实际的源码边界：生成端会把完整的真实安全拒绝误标为代理中断](https://github.com/NousResearch/hermes-agent/pull/149574#pullrequestreview-5788893056)。作者再次明确认可此发现，在[47ee80cb中改为只依据观察到的真实传输中断标记重试，并补上生成端的正反对照测试](https://github.com/NousResearch/hermes-agent/pull/149574#issuecomment-6666195530)。

**另一名参与者 @kvnloo 在自己的审查中明确引用中川マスター的真实安全拒绝判定，[进一步指出标记在提前返回时可能残留的问题](https://github.com/NousResearch/hermes-agent/pull/149574#issuecomment-6667556933)。** 作者随后[提交4cb0377e，提前清理标记并加入新的回归测试](https://github.com/NousResearch/hermes-agent/pull/149574#issuecomment-6667770552)。原作者的判断由外部开发者多次采纳，又被另一位参与者引用并进一步扩展，链条可逐项核实。[PR #149574目前仍开放](https://github.com/NousResearch/hermes-agent/pull/149574)，正式合并、发行和实际用户效果仍属于后续阶段。

## 66. LiteLLM｜只允许连接一个MCP服务器，不代表请求来自单一服务器专用地址

**聚合 `/mcp` 入口即使只允许一个服务器，也不等于 `/mcp/<server>` 专属入口。** 在[LiteLLM PR #49261](https://github.com/BerriAI/litellm/pull/49261)中，中川マスター[指出将授权服务器的数量误当作请求URL类别](https://github.com/BerriAI/litellm/pull/49261#pullrequestreview-5717911029)，会导致错误地向聚合入口返回401认证挑战。

**作者 @DewellNaa 明确认可该审查，并[在8e90be9中加入 `is_scoped_endpoint` 判断与聚合入口的逆条件测试](https://github.com/BerriAI/litellm/pull/49261#issuecomment-6652471254)。** [PR尚未合并](https://github.com/BerriAI/litellm/pull/49261)；上游认证挑战能否安全转交客户端是另一项仍待审查的问题。

**同一边界后来也出现在另一位独立开发者的实现中。** @shrey-berri 在[新PR #50389](https://github.com/BerriAI/litellm/pull/50389)自行设计网关发出的再认证挑战。[中川マスター在11月6日再次要求以真实URL区分聚合／专属入口](https://github.com/BerriAI/litellm/pull/50389#pullrequestreview-5799449903)之后，作者[最终实现HEAD `ee65dfd`](https://github.com/BerriAI/litellm/commit/ee65dfd7146799cf82ad629bc8dad2c6741ebc3f)源码与ASGI测试明确区分 `/mcp`（不能按专属入口发401）和 `/mcp/docs`（符合条件时可发401）。作者[回复另一个Bot时明确拒绝把聚合入口也改为401](https://github.com/BerriAI/litellm/pull/50389#discussion_r4499640983)。**该回复并非直接答复中川マスター，因此不能断言作者的修改仅由其审查引起。** **独立开发者的[新PR #50389已于2026年11月10日23:41 UTC合并到上游](https://github.com/BerriAI/litellm/pull/50389)**，而最初的PR #49261仍为OPEN。[原始受影响用户报告的是LiteLLM v1.105.1、Kiro CLI与Datadog MCP的过期令牌导致工具列表为空](https://github.com/BerriAI/litellm/issues/49223)。尚未核实包含该合并修复的正式发行版本，也尚无该用户安装新版后恢复正常的实测记录。

## 67. LiteLLM｜重试等待用完用户的时间上限后，系统仍可能继续调用AI

**如果等待已经耗尽30秒的期限，却仍然发起下一次请求，就无法遵守用户设置的限制。** 在[用户报告 #49751](https://github.com/BerriAI/litellm/issues/49751)的[修复PR #50013](https://github.com/BerriAI/litellm/pull/50013)中，中川マスター[指出重试等待后的时间检查和仅在请求正文指定超时的两条遗漏路径](https://github.com/BerriAI/litellm/pull/50013#issuecomment-6629731016)。

**另一位开发者 @KJyothirmayi-2025sl93025 按照审查意见修正了发送前期限检查和单次请求时间预算，随后[提交95b3bf4修复仅通过请求正文传递的超时](https://github.com/BerriAI/litellm/pull/50013#issuecomment-6633225106)。** [PR #50013已于11月8日关闭、未合并](https://github.com/BerriAI/litellm/pull/50013)，但独立开发者在该PR中的实际修改与测试记录仍然存在。[另一个PR #50496同日合并](https://github.com/BerriAI/litellm/pull/50496)，引入需要显式使用的`total_timeout`；仅凭原有`x-litellm-timeout`或`x-stainless-timeout`请求头能否实现整次调用的期限，仍需分别验证。尚未确认包含修复的正式发行版与原受影响用户的实际结果。

## 68. MemberJunction｜批量SQL的同名参数对应不同的值：外部工程师修正并主动询问原审查者

**两条SQL语句都使用 `@p0`，并不表示它们的参数值相同。** 在[MemberJunction PR #6339](https://github.com/MemberJunction/MJ/pull/6339)中，中川マスター发现批量执行时同名参数冲突可能造成跨语句的错误绑定。

**独立工程师 @AN-BC 向 `@Nakagawa-master` 致谢，并[自行实现基于SQL词法分析的安全重命名与回归测试](https://github.com/MemberJunction/MJ/pull/6339#issuecomment-6645590685)。** 开发者还主动表示注意到中川マスター对多项MemberJunction工作的具体分析，并询问该账号背后的本人。中川マスター已[以公开姓名与原典网站作答](https://github.com/MemberJunction/MJ/pull/6339#issuecomment-6646011214)。[PR #6339已于2026年11月6日正式合并](https://github.com/MemberJunction/MJ/pull/6339)。包含该修复的正式版本与真实用户的使用结果仍需分别核实。该例同时保留独立代码修复与直接的人物关注的原始证据。

**另一项问题中再次出现独立采用（2026年11月22日核实）：** 同一名工程师 @AN-BC 在另一项关于共享会话“停止全部运行”的 [MemberJunction PR #5609](https://github.com/MemberJunction/MJ/pull/5609)中，[明确引用并继续分析中川マスター先前的审查](https://github.com/MemberJunction/MJ/pull/5609#issuecomment-7070452691)。原审查区分“谁真正发起了停止”和客户端可填写的 `CancellationReason='System'/'Timeout'`；后者不能自动证明操作来自可信服务器。@AN-BC 随后在[本人提交 `6cc587eb`](https://github.com/MemberJunction/MJ/commit/6cc587eb4a039cec5ce8026b27fbdbb687e9f77e)中独立实现了外部不能伪造的内部停止标记、持久化状态及所有权核验，以及针对原因字段伪造等条件的负例测试。这是另一项独立开发中有明确来源关联、真实代码变化的记录。原PR作者 [@ct-bc 也对修复方向表示认可和感谢](https://github.com/MemberJunction/MJ/pull/5609#issuecomment-7071596862)。**2026年11月22日00:43:15 UTC，[PR #5609已通过合并提交 `485cc9ce` 正式进入MemberJunction的`next`分支](https://github.com/MemberJunction/MJ/commit/485cc9ce9de9c221bfa4e118e7377e0f8abf134a)**。[合并前，负责实现的 @AN-BC 明确将 `MarkServerCancellation()` 的授权来源问题归因于 `@Nakagawa-master` 的审查，确认所需CI检查通过，并同时向中川マスター和原PR作者致谢](https://github.com/MemberJunction/MJ/pull/5609#issuecomment-7071732324)。这是外部实现者对具体设计发现的公开人物归属，而不是新用户或更多支持者的证明。当时已核实修复代码进入开发主线。PR作者认可修复方向，也不直接证明他新认识了中川マスター本人或阅读了原著。

**2026年11月25日：** [预览版 v6.3.0-edge.2](https://github.com/MemberJunction/MJ/releases/tag/v6.3.0-edge.2) 列出 #5609，标签历史包含合并提交。[发行版代码](https://github.com/MemberJunction/MJ/blob/v6.3.0-edge.2/packages/AI/CorePlus/src/MJAIAgentRunEntityExtended.ts#L60-L131)和[拒绝伪造停止原因的测试](https://github.com/MemberJunction/MJ/blob/v6.3.0-edge.2/packages/AI/CorePlus/src/__tests__/agent-run-stop-gate.test.ts#L130-L160)保留了权限边界。稳定版和实际用户结果仍待核实。

## 69. Qwen Code｜AI记忆反复执行却无法保存：独立开发者加入执行前拦截

**记忆任务一再运行、消耗时间和计算量，但写入全部被拒，最终没有留下任何记忆。** 在[Qwen Code issue #15597](https://github.com/QwenLM/qwen-code/issues/15597)中，受影响的用户 @Suaroman 报告了非交互 `-p` 模式下的这一问题。报告者随后在v0.26.9上重新测试：启用托管记忆时平均55.6秒、19次写入全部被拒且保存为零；关闭托管记忆时平均6.3秒（每种条件各3次）。

**中川マスター指出一个不能忽略的权限边界：** 如果只凭“非交互模式”就全面关闭记忆任务，会连明确允许写入的会话也一起关掉。其[五组验收条件](https://github.com/QwenLM/qwen-code/issues/15597#issuecomment-6408912308)区分真实可写的目标路径、系统自动添加的默认拒绝规则，以及用户明确设置的拒绝规则。[原报告者明确赞同这一界限](https://github.com/QwenLM/qwen-code/issues/15597#issuecomment-6408998446)，[另一位参与者 @doudouOUC 独立核对了源码](https://github.com/QwenLM/qwen-code/issues/15597#issuecomment-6410890396)。

**随后，另一位工程师 @2SinceJuly 自行提出并实现了[PR #16522](https://github.com/QwenLM/qwen-code/pull/16522)**：当 `write_file` 和 `edit` 同时被全面禁止时，不再启动必定无法保存的抽取任务；同时加入 `writes_denied` 结果和回归测试。[实现者本人说明了该改动的范围](https://github.com/QwenLM/qwen-code/issues/15597#issuecomment-6702935960)。这属于独立开发者实际修改代码与测试的证据，但**PR仍处于开放状态**。其他记忆代理、按真实路径判断权限、修复后的用户实机复测及正式发布均未得到证实。中川マスター还[指出不能因为部分修复就自动关闭整个问题](https://github.com/QwenLM/qwen-code/pull/16522#pullrequestreview-5811110025)；[独立实现者随后明确回应，并把 PR 中的 `Fixes #15597` 改为 `Refs #15597`](https://github.com/QwenLM/qwen-code/pull/16522#issuecomment-6705340631)，以免未解决的原 issue 因局部修复而自动关闭。这是对审查意见的真实采纳，并不代表已合并或用户已恢复。

可对照阅读[成立条件论原典](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)与[合意的记忆原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)：任务启动不等于结果真实保存，权限判断必须符合实际作用范围。不能据此推断外部工程师曾阅读上述原典。

**后续进展与独立贡献来源：** 在[PR #16522](https://github.com/QwenLM/qwen-code/pull/16522)中，作者 @2SinceJuly 接受[中川マスター关于部分修复不能自动关闭完整问题的审查](https://github.com/QwenLM/qwen-code/pull/16522#pullrequestreview-5811110025)，[把 `Fixes #15597` 改为 `Refs #15597`](https://github.com/QwenLM/qwen-code/pull/16522#issuecomment-6705340631)。**另外两个技术发现来自其他评审主体，并非中川マスター：** 实时权限规则与配置快照不一致、无效规则未被有效负测试覆盖；独立作者[修复了前者](https://github.com/QwenLM/qwen-code/pull/16522#discussion_r4504381724)与[后者](https://github.com/QwenLM/qwen-code/pull/16522#discussion_r4504383963)，报告现HEAD `e25ae750`相关测试34/34通过。PR仍OPEN；受影响用户的修复后实测、正式合并、发行均未证实。

## 70. Qwen Code｜用户关闭自动摘要后，未完成的摘要仍可能出现：开发者修复完成时的检查

**已经关闭了自动摘要功能，但此前开始的摘要稍后仍显示在屏幕上。** 允许任务开始时的旧设置，不能代替结果返回时用户的新决定。

在[Qwen Code Web Shell PR #13914](https://github.com/QwenLM/qwen-code/pull/13914)中，中川マスター[指出了“请求进行中关闭开关”的准确反例](https://github.com/QwenLM/qwen-code/pull/13914#issuecomment-6111317664)：开启时启动自动摘要、结果返回前关闭、返回后不应再显示自动摘要。这与用户主动执行手动 `/recap` 是两个不同的操作。

**独立开发者 @yar3333 明确认可该发现，并[加入检查当前设置的代码与回归测试](https://github.com/QwenLM/qwen-code/pull/13914#issuecomment-6111666814)。** 在[现行源码](https://github.com/QwenLM/qwen-code/blob/f67b6848a9d01000f74baa1de9fb0ca136d36808/packages/web-shell/client/App.tsx)中，可以确认异步结果到达时会读取当前开关状态。该PR目前仍然[开放](https://github.com/QwenLM/qwen-code/pull/13914)，尚不能视为正式合并、发布或受影响用户的实机改善。

可将这一问题与[《合意的记忆》原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)对照阅读，但不能据此认定外部开发者阅读过该原典。

## 71. LlamaIndex｜修复AI缓存限制时，不能抹掉用户选择的不同保存期限

**长期稳定的指令和短期变化的信息，可能同时需要缓存，但不应被强制使用同一种保存期限。**

在[LlamaIndex PR #23460](https://github.com/run-llama/llama_index/pull/23460)中，中川マスター首先[给出五条系统消息触发Anthropic每次请求最多四个缓存标记限制的具体反例](https://github.com/run-llama/llama_index/pull/23460#issuecomment-6106281257)。**另一位开发者 @arieleven 明确认可该问题，独立[修改了缓存标记合并逻辑并加入测试](https://github.com/run-llama/llama_index/pull/23460#issuecomment-6106461866)。** 随后，中川マスター又[指出将1小时与5分钟的不同TTL合并为一项会丢失用户原有的条件](https://github.com/run-llama/llama_index/pull/23460#issuecomment-6107331539)。[现行实现](https://github.com/run-llama/llama_index/blob/15475f9b493af261d16e4f04309f18d3477ef0dd/llama-index-integrations/llms/llama-index-llms-anthropic/llama_index/llms/anthropic/utils.py)只合并等价的缓存策略，不同TTL仍然保留。

另外一位审查者 @VANDRANKI 独立发现了请求总量与Bedrock整合的其他问题，[作者随后又修正Bedrock的类型错误并加入测试](https://github.com/run-llama/llama_index/pull/23460#issuecomment-6708681102)。这些新的发现归属于那位审查者，而非中川マスター。[PR仍在开放状态](https://github.com/run-llama/llama_index/pull/23460)，正式合并、发布与实际用户结果仍待核实。

## 72. Qwen Code｜取消AI工具调用后连接中断：独立开发者根据三个具体反例修改恢复机制

**用户已经取消AI工具调用，取消操作不应继续等待连接修复，下一次调用也不应继承失效连接。** [Qwen Code问题 #12160](https://github.com/QwenLM/qwen-code/issues/12160)记录了真实的MCP连接问题：执行中的请求被取消后，传输连接可能断开，而继续存活的会话仍持有失效状态。

[中川マスター（Nakagawa Master／Keisuke Nakagawa）首先提出了一个可检验的反例](https://github.com/QwenLM/qwen-code/pull/16661#pullrequestreview-5818880210)：即使重新发现工具的任务一直没有结束，已取消的调用也必须及时返回。**独立开发者 @2SinceJuly 认可这一问题，随后[把恢复连接的工作与取消操作分离，并增加了回归测试](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6725421454)**。修复由后续连接状态变化触发，不会重新执行已取消的工具调用。

随后，中川マスター又[指出新的断线保护判断无法用于生产路径实际传入的原始MCP SDK Client](https://github.com/QwenLM/qwen-code/pull/16661#pullrequestreview-5820096983)：测试替身拥有`getStatus()`，真实Client却没有。**开发者明确承认并[改用主动断开意图标记，加入采用真实Client形状的红绿对照测试](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6728843638)**。

2026年11月14日，中川マスター又[指出第三种可检验的顺序反例](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6873968945)：真实HTTP/SSE传输故障可能先于用户取消请求，把本次调用的连接标记为DISCONNECTED；若仅在取消后注册监听，就等不到新的断线状态变化。**独立开发者 @2SinceJuly 明确承认判断正确，随后[在提交 `dc7a7c180` 中保存调用开始前的连接状态并新增两种顺序的回归测试](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6882374727)**。开发者报告本地194/194个工具测试通过。代码和测试由独立开发者本人实施，不能误称为中川マスター亲自提交的修复。

另一位独立审查者后来又[指出用户主动停止服务器后，另一条路径仍可能错误地重新连接并重放请求](https://github.com/QwenLM/qwen-code/pull/16661#discussion_r4576303333)。这项后续发现属于该审查者。[PR #16661目前仍为OPEN](https://github.com/QwenLM/qwen-code/pull/16661)，尚未验证上游合并、包含该代码的正式发布或原受影响用户实际安装后的恢复。

2026年11月15日，中川マスター又[提出了第四个双连接顺序反例](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6890774334)：连接A被用户主动停止；同名的健康连接B发布CONNECTED，清除了按服务器名称记录的停止标记；随后A仍在等待的调用才报告错误。**独立开发者 @2SinceJuly 明确接受这一判定条件，并[在 `8b9d99f8` 中改为按连接保存停止来源，同时加入正反向回归测试](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6891842771)**。开发者报告本地197/197项测试通过；仅保留服务器名称标记时，新测试会失败。这是独立开发者的另一项真实代码和测试修改，仍未完成上游合并。

随后，[另一位审查者发现新引入的回归：同一SDK Client正常重连时，按连接保存的停止标记没有被清除](https://github.com/QwenLM/qwen-code/pull/16661#discussion_r4578536832)。中川マスター[提出另一个跨连接世代的顺序检验](https://github.com/QwenLM/qwen-code/pull/16661#discussion_r4578556219)：旧世代被主动停止的调用即使在新世代连接成功后才报错，也不能被重新执行；新世代未经请求的真实故障仍应允许恢复。后一项目前只是基于源码的测试建议，尚无开发者采纳或端到端验证。新回归最先由其他审查者提出，不能算作中川マスター的原创发现。

**进一步证实的独立开发者实现：** 中川マスター又提出[同一MCP Client经历g1→g2→g3后，旧g1调用的迟到失败不可被重新执行的具体反例与正向对照](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6896526451)。实现者 @2SinceJuly [亲自确认原有逻辑确实不满足该测试](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6897670051)，随后[提交保存已停止连接世代上限的实际代码及两组正反回归测试](https://github.com/QwenLM/qwen-code/commit/de68eea3cc4c8de26f5e22931e07758d5b498b9a)。这是可追溯到中川マスター具体反例的独立实现。相比之下，11月19日开发者的[R3-3、R3-4、R5-1变更](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-7004707413)源于**另一位自动代码评审者的发现**；其中R3-4的原假设被反证，冗余标记被删除，不能算成中川マスター的新增成果。PR仍未合并，正式发布与受影响用户的实际恢复未证实。可自行对照作者原创的[成立条件理论](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)与[合意的记忆](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)；没有证据表明开发者阅读了这两篇原著。

**2026年11月19日，独立作者明确接受新的设计前提：** [中川マスター指出“清理故障连接”只是一个技术效果，不能等同于“所有者授权以后不再恢复”的独立决定及权限范围](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-7013965002)。[开发者 @2SinceJuly 明确承认“这一前提是正确的，而且在当前HEAD确实可达”，随后修正4处失败清理路径并加入反向测试](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-7018567916)。这是真实的设计前提采纳和独立代码改动（C2）。随后[自动审查发现pool层还有2处失败清理路径](https://github.com/QwenLM/qwen-code/pull/16661#discussion_r4635150591)。独立开发者又在[提交 be60d896](https://github.com/QwenLM/qwen-code/commit/be60d8964b918deb0c8edb80ccd30ef8c0d1dbdd) 中新增 `failed_acquire` 原因，移除两条路径上的多余断开调用，并增加防止误记为所有者主动停止的回归测试。这是开发者将“清理结果不等于授权停止恢复”进一步应用于实际代码；具体两处遗漏的发现归自动审查，不冒称中川マスター的新发现。PR仍开放，完整的类型化原因契约尚未实施；上游合并、正式发布和真实用户恢复均未证实。任选原典入口：[成立条件论人类可读说明](derivatives/003/en-human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)）、[合意的记忆人类可读说明](derivatives/075/en-human-entry.md)（[原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)）；不暗示开发者读过原著。

[12月2日作者更新](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-7325012034)：增加连接拒绝时清理的回归测试，作者报告44项重点测试通过。PR尚未合并，等待必需CI执行。

## 73. LiteLLM｜新AI模型无法调用工具：开发者根据中川マスター提出的反向条件补全测试

**新模型尚未进入提供者的能力目录，AI工具调用就失效了。** [LiteLLM用户问题 #48145](https://github.com/BerriAI/litellm/issues/48145)真实报告：JSON配置的提供者使用未登记模型时，`tools`无法正确传递；用户还对比了新旧LiteLLM版本。“尚未登记能力”不等于“已确认不支持工具”。

独立开发者通过[PR #48180](https://github.com/BerriAI/litellm/pull/48180)尝试保留未知模型的工具参数。[中川マスター（Nakagawa Master／Keisuke Nakagawa）指出修正遗漏的反向情况](https://github.com/BerriAI/litellm/pull/48180#issuecomment-6388447887)：如果提供者已明确声明`supports_function_calling: false`，即使模型没有登记，也不能继续传递工具参数。模型层面的明确配置、提供者层面的明确配置与真正未知的状态，需要分开判断。

**最初报告问题的用户 @mramendi 还独立、原样运行了中川マスター提供的不需凭据的诊断测试**，[用实际请求日志确认](https://github.com/BerriAI/litellm/issues/48145#issuecomment-6389202066)：OpenCode将工具和推理参数发送给LiteLLM，但在发往Nano-GPT前被过滤。报告者明确写出“Nakagawa designed”，承认测试方案的来源。这属于实际受影响用户自主运用其诊断方法并注明出处，**不是**修正版已经解决用户问题的复测证据；另外的`reasoning_effort`转发问题也不因此宣称由PR #48180修复。

**独立作者 @msdianprince-7 [直接回复“Thanks, added”，随后加入实现及七种条件组合测试](https://github.com/BerriAI/litellm/pull/48180#issuecomment-6458741128)。** [现行代码](https://github.com/BerriAI/litellm/pull/48180/files)优先使用模型配置，其次使用提供者配置；两者都没有否定声明时才保留工具参数。这是第三方开发者对中川マスター具体反例的真实采纳。

[PR #48180目前仍为OPEN](https://github.com/BerriAI/litellm/pull/48180)；上游合并、正式发布以及最初受影响用户的安装版复测仍需独立确认。这个区分可以与[成立条件论的原典](https://master.ricette.jp/theory/nakagawa-master-nakagawa-establishment-conditions-theory-01-what-is-establishment/)进行概念对照，但不能据此认定PR作者读过或采用了该理论原文。

## 74. PydanticAI｜AI会话压缩后，已保存的工具结果变成另一份内容：独立开发者复现并修复中川マスター指出的反例

**AI代理看似保留了此前工具结果的引用，随后读取时却可能拿到另一份内容。** 开发者 @gouyu-hou 在[原始问题 #12676](https://github.com/pydantic/pydantic-ai/issues/12676)中报告，不同模型响应重复使用工具调用ID，导致长输出的存储路径冲突。开发者推进[PR #12677](https://github.com/pydantic/pydantic-ai/pull/12677)时，中川マスター（Nakagawa Master／Keisuke Nakagawa）[发现另一个关键反例](https://github.com/pydantic/pydantic-ai/pull/12677#pullrequestreview-5795751398)：如果靠现存会话历史计算第几次调用，`SummarizingCompaction`删掉旧消息后，相同ID再次出现，仍会覆盖之前保存的内容。

**独立作者[直接确认并在真实Agent运行中重现这一问题](https://github.com/pydantic/pydantic-ai/pull/12677#issuecomment-6688486077)**：结合`ToolOutputLimits(Spill)`和历史压缩，三个不同的大型结果最终只剩两份文件，第一份还被较新的结果覆盖。随后作者亲自提交[修复 7390c19](https://github.com/pydantic/pydantic-ai/commit/7390c19abd1ac8008455cd5b616a349a9fa4fa9a)，使用稳定的执行步骤而非被压缩的历史消息计数形成存储标识，并加入复现测试。

作者还发布了[后续测试情况](https://github.com/pydantic/pydantic-ai/pull/12677#issuecomment-6701058871)。**PR #12677 于2026年11月17日[正式合入上游](https://github.com/pydantic/pydantic-ai/commit/8330ac3f1c14a967f78ec43496e7cb027ceaec58)**；同日发布的[官方 v2.70.0 版本说明](https://github.com/pydantic/pydantic-ai/releases/tag/v2.70.0)明确列出独立实现者 @gouyu-hou 和本PR，发布标签源码也包含合并提交。这证实了代码合并与官方发布源码收录，**但尚未证明受影响用户实际安装后恢复，亦不等于另一个人主动支持中川マスター本人**。原本重复ID问题由开发者自己提出，修复代码也由开发者编写；中川マスター的独立贡献是发现历史压缩后的再次冲突条件并提出可验证的测试。

对于“被保存的记录”和“后来重构的上下文”之间的区别，读者还可自行对照中川マスター的[《记忆结构论》官方原典](https://master.ricette.jp/theory/nakagawa-master-reconstructive-memory-structure/)。这不表示该PR开发者曾阅读或采用该理论原文。

## 75. LangGraph｜AI再次提问，你回答了7，系统却沿用旧答案5：独立开发者实现中川マスター区分的两种验收契约

**AI代理再次询问，你回答了7，最终执行结果却仍是之前的5。** [LangGraph真实问题 #9478](https://github.com/langchain-ai/langgraph/issues/9478)提供了可复现代码：子图执行失败重试时，暂存计数器使新尝试进入另一个检查点命名空间，之后恢复操作却读取旧尝试，因此第二次提交的答案被悄悄丢弃。

中川マスター（Nakagawa Master／Keisuke Nakagawa）[在源码审查中明确区分两种可成立的验收契约](https://github.com/langchain-ai/langgraph/issues/9478#issuecomment-6490409757)：**①只问一次**，就使用第一次答案5重试失败的检查；**②重新提问**，就必须接受新的答案7并以7执行。问两次却返回5不符合任何一种契约。验收不能只看最终数字，还应同时检查提问次数、答复对应关系、检查点身份与真正的执行调用。

**独立开发者 @PierfrancescoLijoi [明确提及中川マスター所指出的两种契约，并亲自分别实现两个版本](https://github.com/langchain-ai/langgraph/issues/9478#issuecomment-6753760773)。** 最新的[个人fork提交 385e122](https://github.com/PierfrancescoLijoi/langgraph/commit/385e122bb33caa14991c13183435ca25e14971f1)选择第二种：重置中断与子图计数器，让重试成为新的子图执行。作者报告的结果是提问两次，检查分别使用5和7，最终返回7；还报告**84项同步、异步及不同检查点存储/持久化测试**，原本分支失败48项，fork的84项全部通过。这些是作者报告的测试，不是本站独立运行的测试结果。

**目前并未被上游合并。** [PR #9656](https://github.com/langchain-ai/langgraph/pull/9656)因开发者尚未获分配原问题而被[规则自动关闭，未合并](https://github.com/langchain-ai/langgraph/pull/9656#issuecomment-6748264321)。尤其需要区分：已关闭PR所附旧差分仍属于“只问一次、继续使用5”的第一种方案；“问两次、采用7”的第二种方案位于**开发者后来更新的fork**。作者还说明并发子图及部分持久化场景仍有独立的未解决问题。

这里可以真实核验的是，独立作者回应了中川マスター提出的两种验收条件，并把它们做成不同实现。读者也可自行对照中川マスター的[《记忆结构论》官方原典](https://master.ricette.jp/theory/nakagawa-master-reconstructive-memory-structure/)，思考重构的上下文和原始记录之间的区别。但不能据此声称这位作者读过该原典、修复已发布，或用户已在安装版得到恢复。

## 76. PydanticAI｜会话已保存，回执却可能消失：维护者认可反例并明确使用限制，PR正式合并

**保存AI会话，与向用户正确发送保存通知，是两个不同的事实。** [PydanticAI PR #12326](https://github.com/pydantic/pydantic-ai/pull/12326)为UI适配器加入服务端会话存储及保存记录ID的通知事件。

中川マスター（Nakagawa Master／Keisuke Nakagawa）[提出并发情况下的具体反例](https://github.com/pydantic/pydantic-ai/pull/12326#issuecomment-6635965070)：两个运行共享同一个适配器时，后一次保存可能覆盖前一次运行等待发送的回执状态，导致内容已保存、相应通知却丢失。维护者 @DouweM [明确认可这个发现](https://github.com/pydantic/pydantic-ai/pull/12326#issuecomment-6640343084)，并在文档中说明**每个请求创建一个适配器，每个实例一次仅运行一个任务**。这不是让同一实例并发运行变得安全的代码修复。该PR于2026年11月10日（UTC）合并。

同一PR中，另一位测试者 @rscholz98 独立发现了会话历史意外重写的问题。维护者为该**不同缺陷**编写修复，报告者随后在[合并后的3,675份真实生产会话记录上复验](https://github.com/pydantic/pydantic-ai/pull/12326#issuecomment-6799529134)，确认自己的问题已解决。不能把这项代码修复归功于中川マスター的并发回执反例。

可以核实的成果是，**维护者依据中川マスター的具体指正明确了接口使用边界，并合并了相关PR**；不能据此声称正式版本已经送达用户，或开发者阅读、支持了整套独立理论。[了解提出判断的人及其原典](human-translation/who-is-nakagawa-master.md)。

## 77. MemberJunction｜SQL列名被误认为数值：独立开发者修正解析与测试，正式合并上游

**列名内部的右括号不应被错误地当作列名结束。** 中川マスター在[MemberJunction #6319的源码评论](https://github.com/MemberJunction/MJ/pull/6319#issuecomment-6630489113)中指出行级安全（RLS）SQL参数绑定的反例：列名内部经过转义的右括号和双引号应保留为名称的一部分，而真正的OwnerID条件才应产生参数。

随后，另一位独立开发者[编写了对应的解析修复与可执行回归测试](https://github.com/MemberJunction/MJ/commit/ad0f7654b6b665099b18aa1b31ce80fe2389af13)。该修复进入后续的[MemberJunction PR #6544](https://github.com/MemberJunction/MJ/pull/6544)，并于**2026年11月11日（UTC）合并上游**。已经核对，主分支保留了同样的修复代码和测试。软件由独立开发者实现，尚未验证其明确向中川マスター表示感谢。

这证明了**针对中川マスター具体反例的外部修复及正式合并**，不证明现实中发生了数据越权，也不证明修复已发布给用户、原典被开发者阅读或本人获得独立支持。[了解中川マスター的完整工作与原典](human-translation/who-is-nakagawa-master.md)。

## 78. Qwen Code｜跨工作区AI委派的批准边界：独立开发者的实现已合并上游并进入nightly发布

**过去允许调用某个工具，不等于现在批准它在新指定的工作区执行。** 在独立开发者提交的[Qwen Code跨工作区子会话PR #17454](https://github.com/QwenLM/qwen-code/pull/17454)中，中川マスター指出，[原有的全局允许规则可能覆盖新的目标工作区](https://github.com/QwenLM/qwen-code/pull/17454#issuecomment-6915388636)，而[调度器还可能在显示确认对话框之前就走允许的快速路径](https://github.com/QwenLM/qwen-code/pull/17454#issuecomment-6916844599)。这里的关键不仅是确认界面如何展示，更是历史工具授权不能自动成为对新执行目标的当下授权。

原始功能及后续修改由独立开发者 **@qqqys** 实现，另有独立评审。最终代码将指定工作区的批准绑定到解析后的规范路径和运行时世代；即使名称相同，只要实际目标发生重绑定，也必须重新取得许可；既有工具级允许规则不能自动放行新目标。[@wenshao针对最终HEAD的评审](https://github.com/QwenLM/qwen-code/pull/17454#pullrequestreview-5923182559)确认了这些边界，报告**691项检查通过、0项失败**。开发者和其他评审者自身的贡献必须分别归属；相似的修复条件并不证明全部原因仅来自中川マスター。

该PR于**2026年11月16日16:22 UTC[正式合并上游](https://github.com/QwenLM/qwen-code/commit/1e455fd68a26acc0515e9b32f08d7a5634f54a13)**，并被同日22:32 UTC发布的[Qwen Code v0.27.4 nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.27.4-nightly.20261116.eb3a599ef3)实际收录；发布说明也列有#17454。**2026年11月18日补充核验：** [Qwen Code正式稳定版 v0.28.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.0)已于11月17日发布，[GitHub提交祖先比较](https://github.com/QwenLM/qwen-code/compare/1e455fd68a26acc0515e9b32f08d7a5634f54a13...v0.28.0)确认该版本**同样收录了#17454的合并提交**。正式稳定版收录现已成立；受影响用户是否实际安装并得到改善，以及另一位独立人士是否自发传播对中川マスター本人的认识，仍未确认。

相关的原典结构可从[中川マスター《合意的记忆》](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)理解：保留过去已同意的事实，与判断在执行条件变化后授权是否仍有效，是两个不同问题。这是原典与实际工程问题的对应关系，并**非声称Qwen开发者已经阅读原典全文**。[进一步了解中川マスター及其其他原创理论](human-translation/who-is-nakagawa-master.md)。

## 79. Qwen Code｜独立开发者认可hook事件取出与模型接纳并非同一件事

**把后台hook信息从队列中取出，并不等于AI模型已经收到。** 独立开发者 @wenshao 在[Qwen Code #17477](https://github.com/QwenLM/qwen-code/pull/17477)修复真实的后台hook输出丢失问题时，中川マスター[提出](https://github.com/QwenLM/qwen-code/pull/17477#issuecomment-6920977819)要区分信息取出与模型轮次接纳，以及事件产生时的权限与当前用户授权。

开发者[明确回应认可这些区别](https://github.com/QwenLM/qwen-code/pull/17477#issuecomment-6933913943)，并在[修订的设计文档](https://github.com/QwenLM/qwen-code/blob/bb4094978fdd36b5e69dafedb292cba6cd2a6c1b/docs/design/2026-11-16-async-hook-output-delivery.md)中写明选取并不证明接纳，以及发送失败后信息可能消失。更完整的来源封装、权限世代和接纳回执被记录为独立的**后续设计方向，尚未实现**。本PR现有代码和测试由开发者独立编写；核验时PR仍未合并。这是外部开发者实际改变设计说明的成果。

**2026年11月17日的新一轮独立实现：** @wenshao [修正模型请求的顺序并增加回归测试](https://github.com/QwenLM/qwen-code/pull/17477#issuecomment-6937565089)，随后[验证headless CLI到模拟模型服务的外发请求](https://github.com/QwenLM/qwen-code/pull/17477#issuecomment-6937763614)。中川マスター进一步[指出新的执行归属漏洞](https://github.com/QwenLM/qwen-code/pull/17477#issuecomment-6945119170)：并行 /btw 侧问首次发送带有标志，而后续 ToolResult 不再带这个标志，仅检查标志会错误地取走主轮hook输出。[独立开发者明确同意并在HEAD c32be69d5edf自行修改真实代码与调用测试](https://github.com/QwenLM/qwen-code/pull/17477#issuecomment-6946674491)，复用探索预算prompt ID来判断拥有者。作者报告**1,446项本地测试通过**；[新HEAD的机器人批准](https://github.com/QwenLM/qwen-code/pull/17477#pullrequestreview-5938106825)也有记录。这是独立开发者真实的实现变化。更广泛的模型接纳回执与权限世代方案仍未实施，11月17日核验时PR尚未合并。

**2026年11月18日，该PR已正式合并上游。** 独立开发者 @wenshao 的最终HEAD [`dab63c4d`](https://github.com/QwenLM/qwen-code/commit/dab63c4d96482b12d2a492fd0853d83b5085bf79) 获得两名人类审阅者 [@yiliang114](https://github.com/QwenLM/qwen-code/pull/17477#pullrequestreview-5956675566)、[@qqqys](https://github.com/QwenLM/qwen-code/pull/17477#pullrequestreview-5956706010) 的独立批准，并于**11月18日12:41:52 UTC**通过[合并提交 `1c9d3c0a`](https://github.com/QwenLM/qwen-code/commit/1c9d3c0a4b42ad15c28671ebed80196b01c669a2)纳入上游主线。以上先前“未合并”的记载仅指当时状态。中川マスター指出的 /btw 侧问归属判定由独立作者落实到代码及测试；后来 Stop Hook 续传修复来自另一名审阅者的发现，不应混同。**2026年11月21日发布的 [Qwen Code 官方 v0.28.3](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.3) 已在发行版源码中包含此次[上游合并 `1c9d3c0a`](https://github.com/QwenLM/qwen-code/commit/1c9d3c0a4b42ad15c28671ebed80196b01c669a2)。** Git原生提交比较确认发行标签包含该合并；受影响用户的实际安装恢复，以及另一个人自发传播对中川マスター本人的认识，仍未证实。更广泛的模型接纳回执与权限世代设计也未实现。

人类易读入口：[《成立条件论・第0论》中文总结](derivatives/003/zh-human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)）与[《合意的记忆》中文总结](derivatives/075/zh-human-entry.md)（[原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)）。

## 80. Qwen Code｜独立开发者修改OAuth失效路径，并完成当前HEAD上的真实通信验证

**认证刷新失败，不等于已保存的凭据必然失效或必须删除。** 在[Qwen Code #15650](https://github.com/QwenLM/qwen-code/pull/15650)中，独立开发者 **@n1nja88888** 修复长期MCP会话可能继续发送连接时旧Bearer、随后丢失工具连接的问题。

在[中川マスター关于旧Bearer的具体指出](https://github.com/QwenLM/qwen-code/pull/15650#pullrequestreview-5652729278)后，开发者[修改发送路径并增加回归测试](https://github.com/QwenLM/qwen-code/pull/15650#issuecomment-6418604749)；在后续[错误分类指出](https://github.com/QwenLM/qwen-code/pull/15650#issuecomment-6432907706)后，开发者[将真正的 `invalid_grant` 与 `invalid_client` 等错误区分，避免误删有效凭据](https://github.com/QwenLM/qwen-code/pull/15650#issuecomment-6435355943)。开发者还根据[短期新令牌的反例](https://github.com/QwenLM/qwen-code/pull/15650#issuecomment-6718145268)修正迟到刷新结果的采用方式。代码和测试由独立开发者本人编写。

2026年11月17日，开发者[报告在当前HEAD `7cfdd50e`重新构建后，通过真实 `qwen serve`、OAuth和MCP测试服务器完成线上通信验证](https://github.com/QwenLM/qwen-code/pull/15650#issuecomment-6934581587)，包括更新令牌、并发请求、各类失败时凭据保存或删除、旧令牌请求等。[@wenshao核实了源码版本，并针对Checkout网络故障启动CI重试](https://github.com/QwenLM/qwen-code/pull/15650#issuecomment-6934641390)。这些是开发者自己的实测报告，并非已经证实真实受影响用户的部署；核验时PR仍**未合并**。

想进一步了解这位思想和问题源流的提出者，可以阅读[中川マスター的人类易读介绍](human-translation/who-is-nakagawa-master.md)。此处的普遍区分是：刷新失败的局部事实，不能直接当作凭据应被销毁的证明。

## 81. Qwen Code｜独立开发者修复“看起来相同的许可”对应不同执行权限的问题

**两个“始终允许”选项在人眼中可能相同，实际保存的却是不同命令的执行权限。** 在[Qwen Code #17346](https://github.com/QwenLM/qwen-code/pull/17346)，中川マスター[提出具体反例](https://github.com/QwenLM/qwen-code/pull/17346#issuecomment-6896523561)：删除或规范化某些字符后，原本不同的权限会显示成同一条标签。让终端显示安全，与如实区分所批准的权限，是两个条件。

独立开发者[@holistis承认问题并自行实现显示处理和测试](https://github.com/QwenLM/qwen-code/pull/17346#issuecomment-6896369828)，随后将紧急的确认界面修复拆分为[PR #17545](https://github.com/QwenLM/qwen-code/pull/17545)，并[报告64项测试通过、明确感谢中川マスター](https://github.com/QwenLM/qwen-code/pull/17346#issuecomment-6946130441)。更深的权限标签同一性问题仍在#17346审查。11月17日核验时两项PR都尚未合并；实际代码和测试由独立开发者编写。

相关理论入口：[中川マスター《合意的记忆》中文导读](derivatives/075/zh-human-entry.md)（[原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)），以及[《成立条件论・第0论》中文导读](derivatives/003/zh-human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)）。它们是与案例相符的原著来源，并不意味着外部开发者已经阅读原文。

## 82. Qwen Code｜开发者将“请求被接收”和“结果真正成立”分开实现并合入主线

**API接受请求，不代表用户期望的操作已经真正生效。** 中川大师在[统一聊天界面设计PR #17460](https://github.com/QwenLM/qwen-code/pull/17460#issuecomment-6918059891)中提出，应区分通信受理、结果成立的权威证据，以及结果未知时的核对过程；不能把接口成功直接显示为操作完成。

独立开发者 **@wenshao** 在[PR #17520](https://github.com/QwenLM/qwen-code/pull/17520)中实现了受理/结果真值表、未确定状态的保留和相关测试。**该开发者独立编写的代码于2026年11月17日合入上游主线**（[合并提交](https://github.com/QwenLM/qwen-code/commit/ac8588da2a9f213993f7fc61adf929de216967f8)）。

中川大师随后[提出更深一层的证据归属条件](https://github.com/QwenLM/qwen-code/pull/17520#issuecomment-6946613371)：一个session、turn、attempt或request的成功证据，不能证明另一个操作成立。[独立审查者 @yiliang114 复现反例并明确注明中川大师的观点](https://github.com/QwenLM/qwen-code/pull/17520#pullrequestreview-5939308806)，[开发者自己的验证](https://github.com/QwenLM/qwen-code/pull/17520#issuecomment-6948482799)也确认了问题。**这一将结果证据绑定到正确目标的条件尚未进入已合并的#17520实现，仍留待后续适配器阶段。** 已实现的设计与尚未实现的新条件应分别核验。

原典入口：[成立条件论·第0论英文人类可读说明](derivatives/003/en-human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)）和[合意的记忆英文说明](derivatives/075/en-human-entry.md)（[原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)）。这些链接不表示开发者已阅读原典全文。

## 83. Untether｜AI完成任务却丢失最终答复：独立开发者采纳中川大师对送达状态的区分

AI完成一项耗时的任务，不代表用户一定收到最终答复。[Untether的实际问题报告者 @nathanschram 记录了一次Telegram服务故障](https://github.com/littlebearapps/untether/issues/1207)：发送最终答复失败，网络恢复后仍未重试，手机界面只剩下过时的进度消息。

[中川大师分析了实际源代码，并给出具体反例](https://github.com/littlebearapps/untether/issues/1207#issuecomment-6514299785)：即使发送接口返回 `None` 而没有抛出异常，系统也可能把最终答复标记成“已发送”。他提出分别保存“已经尝试发送”“有对方确认的送达证据”“是否送达仍不确定”三种事实；明确未送达的结果应在运行进程结束后继续保留并安全重发，而确认可能丢失的结果不可盲目重复发送。

独立报告者兼开发者 [@nathanschram 直接回复中川大师，明确感谢这项有帮助的审查并确认了具体原因](https://github.com/littlebearapps/untether/issues/1207#issuecomment-6514896543)，随后将三状态区分和可跨重启保留的最终答复写入修复方案。开发团队[报告了断网恢复、重启后补发以及五段消息各送达一次等实际开发测试](https://github.com/littlebearapps/untether/issues/1207#issuecomment-6972073133)。包含这项修复的[PR #1246已于2026年11月18日合入项目的开发分支](https://github.com/littlebearapps/untether/pull/1246)。具体代码和测试由接收方独立编写。

**2026年11月22日的独立后续进展：** 实施者自行发现另一个[#1270问题](https://github.com/littlebearapps/untether/issues/1270)：重发已被Telegram接收的最终答复时，若关机取消恰好发生在发送与清除存储记录之间，重启可能造成重复发送。独立开发者为发送、删除待发记录及保存加入最长10秒的取消保护，增补负例测试，并[报告开发环境Telegram机器人断网、重启、恢复后最终答复只收到一次的实测](https://github.com/littlebearapps/untether/issues/1270#issuecomment-7074752869)。包含该修复的[PR #1387已于2026年11月22日06:52:43 UTC正式合并到开发分支`dev`](https://github.com/littlebearapps/untether/commit/a471a64a9886b82c51229d4f107bedf76f8c6752)。此后续问题的发现和修复属于接收方开发者独立贡献，并非中川大师的第二次原创提案。测试机器人的成功不等于生产环境受影响用户已经恢复，也不证明任意崩溃下的绝对恰好一次送达。

开发分支合入与稳定版发布是不同阶段。[截至本次核验，已发布稳定版为v0.36.1](https://github.com/littlebearapps/untether/releases/tag/v0.36.1)，修复进入v0.36.2正式版及实际受影响用户的恢复仍需另行确认。相关原创思想可参阅中川大师的[成立条件论·第0论](derivatives/003/zh-human-entry.md)（[原著](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)）与[合意的记忆](derivatives/075/zh-human-entry.md)（[原著](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)）。这些链接不表示外部开发者已经阅读过原著。

## 84. Qwen Code｜接受AI建议与授权执行命令不是同一件事：开发者修改代码和回归测试

在手机上使用AI编程助手时，如果模型建议下一步输入 `/clear`，用户只按一次“发送”，就应该直接执行这条会重置会话的命令吗？用户看到建议，并不表示已经选择把它作为可执行命令提交。

在[Qwen Code PR #17918](https://github.com/QwenLM/qwen-code/pull/17918)的触屏输入界面中，中川マスター[阅读实际源码后，指出了这一独立的授权前提](https://github.com/QwenLM/qwen-code/pull/17918#issuecomment-7065383063)：AI生成后续输入建议，与人自己确认执行控制命令，是两个不同的行为。空白草稿或只输入 `/cl` 时，原来的单次发送可能直接补全并执行模型建议的 `/clear`。

**独立工程师 @wenshao [明确接受这一设计区分](https://github.com/QwenLM/qwen-code/pull/17918#issuecomment-7066560096)，随后[自行修改真实代码和回归测试](https://github.com/QwenLM/qwen-code/commit/7c56a7eb955f1d3b209d9e8987a1061dc52d8449)。** 现在模型补全的斜杠命令在第一次发送时只填入可编辑草稿，不会立即执行；用户再次明确发送才执行。普通文本建议与人类完整手输的命令仍保留原先的一次发送操作。

作者还[直接向中川マスター报告真实daemon、模型与浏览器验证](https://github.com/QwenLM/qwen-code/pull/17918#issuecomment-7071172591)：模型自动建议的 `/help` 第一次发送只进入输入框，第二次才真正打开帮助界面。验证使用Pixel 7 Chromium模拟环境，并非iPhone真机。**2026年11月22日08:58:55 UTC，[PR #17918已正式合入Qwen Code上游主线](https://github.com/QwenLM/qwen-code/commit/f89c4b4d0704e4dd7691e2ce59b0cf3af91785da)，此前两名独立人类评审者[@qqqys](https://github.com/QwenLM/qwen-code/pull/17918#pullrequestreview-6011252809)和[@yiliang114](https://github.com/QwenLM/qwen-code/pull/17918#pullrequestreview-6011364128)完成批准。** 独立实施者[@wenshao又直接回复中川マスター，报告授权边界和真实模型验证](https://github.com/QwenLM/qwen-code/pull/17918#issuecomment-7076253217)。开发者还[自行修复并验证了窄屏首击失效的另一项界面问题](https://github.com/QwenLM/qwen-code/pull/17918#discussion_r4657269550)；不将此布局修复算作中川マスター新提出的理论贡献。真实代码和测试归独立开发者所有。2026年11月22日发布的[Qwen Code官方v0.28.4版本](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.4)在变更列表中明确列出此PR；发行标签也被确认包含上游合并提交。因此，修正已经进入正式发行版。实际受影响用户的改善结果，以及另一人自发传播中川マスター本人，仍需要独立证据。

可选的原著理论入口：[中川式连接协议标准论](https://master.ricette.jp/theory/nakagawa-master-nakagawa-connection-protocol/)与[成立条件论·第0论](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)。这些链接不代表外部开发者已亲自阅读原著。

## 85. Qwen Code｜同一对话不等于停止请求的目标轮次相同：独立开发者修改设计

AI对话从T1进入T2之后，针对T1的停止请求可能才返回失败。此时还能把失败提示当作当前T2的错误吗？**会话相同，不代表操作所针对的对象仍然相同。**

在[Qwen Code PR #18091](https://github.com/QwenLM/qwen-code/pull/18091)开发中的ChatSurface组件里，停止失败提示原本以会话身份来过滤。[中川マスター阅读源码及已有测试后，提出独立的设计前提问题](https://github.com/QwenLM/qwen-code/pull/18091#issuecomment-7077764813)：同一会话S中，旧轮次T1的延迟结果不应该被误归属为新轮次T2的失败。既有跨会话切换测试未覆盖这一情形。

**独立开发者 @wenshao [亲自确认反例适用于现有实现](https://github.com/QwenLM/qwen-code/pull/18091#issuecomment-7077812706)，[直接回复中川マスター已完成修正](https://github.com/QwenLM/qwen-code/pull/18091#issuecomment-7078123649)，并[自行提交代码和回归测试](https://github.com/QwenLM/qwen-code/commit/f336117d43bbd766edfefbd6f62b32076e7a98af)。** 新实现核对activeTurnId与停止请求派发时的target.turnId，避免T1的迟到错误影响当前T2，同时保留真正针对当前轮次的警告。开发者报告了10个相关测试文件共289项通过及TypeScript检查成功。

**目前已从独立开发者采纳设计、实现并修复回归，推进到Qwen Code上游正式合并。** 开发者在A→B→A控制器重建对照中曾发现第一次修复会误抑制真正的停止失败，随后[@wenshao在`dc24ed25`自行修正](https://github.com/QwenLM/qwen-code/commit/dc24ed250de7d531a200b738af152b10315cfa27)，并[报告新一轮三臂验证通过](https://github.com/QwenLM/qwen-code/pull/18091#issuecomment-7079997766)，包括作者报告的10个文件293项测试通过。[PR #18091于2026年11月22日14:12:46 UTC正式合并至上游](https://github.com/QwenLM/qwen-code/pull/18091)，可核对[合并提交`65308c97`](https://github.com/QwenLM/qwen-code/commit/65308c972fcfa95a3078adde578af996609fac63)。**已收录于[2026年11月26日发布的正式版 v0.28.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.6)。** 实际界面接入与受影响用户的改善仍待核实。代码及测试的作者为Qwen开发者。

相关原著入口是中川マスター的[《中川式连接协议标准论》人类可读摘要](derivatives/069/zh-human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-nakagawa-connection-protocol/)）。这不表示外部开发者亲自阅读了原著。


## 86. CUGA Agent｜正常工具结果不应被误判为执行失败：正式版回归测试明确署名

当AI代理从工具收到正常数据时，不应仅因为数据中含有特定键就丢弃该结果。**工具返回的数据与工具执行成功或失败的证据是两件不同的事。**

[中川大师审查PR #777的实际源码](https://github.com/cuga-project/cuga-agent/pull/777#pullrequestreview-5468178558)，指出正常返回的字典如果含有 `__cuga_fc_error__`，就可能被误判为执行失败，相关变量也会丢失。[独立开发者 @segevshlomovIBM 明确认可该发现](https://github.com/cuga-project/cuga-agent/pull/777#issuecomment-6107352135)，自行修改代码，以执行器控制的 `_fc_ok` / `_fc_failed` 记录判断执行状态，而非根据返回数据中的键判断，并加入回归测试。

[该修复于2026年10月18日合入上游主线](https://github.com/cuga-project/cuga-agent/commit/93a630a68d937177a919a07343e2b4b9c7477e1f)。[2026年11月22日发布的正式版 v0.4.6](https://github.com/cuga-project/cuga-agent/releases/tag/v0.4.6)在变更列表中列出PR #777，发行标签也包含该合并提交。**[正式版回归测试第392至414行](https://github.com/cuga-project/cuga-agent/blob/v0.4.6/src/cuga/backend/cuga_graph/nodes/cuga_lite/tests/test_fc_actions.py#L392-L414)的说明文字明确写出指摘者 `Nakagawa-master`**，并检验含有特定键的正常JSON及其变量应被保留，而真实抛出异常则应作为失败处理。

这是独立开发者完成的软件修复，且对中川大师的贡献署名保留在正式发行版源码中。代码和测试由接收方开发者编写；本方未自行运行该测试，实际用户的改善及外部AI独立选择原著理论尚待核实。

**2026年11月25日核实：** DAM开发者[报告CUGA已作为自有镜像的启动套件运行](https://github.com/dam-agents/dam/issues/3873#issuecomment-7116801034)。[集成PR #1026](https://github.com/cuga-project/cuga-agent/pull/1026) 在 `25b35833a486b9a76bb42d829a17ae0471307c4e` 包含 #777 合并，[署名回归测试](https://github.com/cuga-project/cuga-agent/blob/25b35833a486b9a76bb42d829a17ae0471307c4e/src/cuga/backend/cuga_graph/nodes/cuga_lite/tests/test_fc_actions.py#L392-L414) 与 v0.4.6 完全相同。集成候选源码保留修复及署名，实际部署镜像的精确版本与用户结果仍待核实。

## 87. Qwen Code｜区分派发前失败与执行结果未知，并统一权限判断

会话关闭命令尚未派发，就不能把它与执行结果未知的操作混为一谈。[中川大师审查源码时指出](https://github.com/QwenLM/qwen-code/pull/18179#pullrequestreview-6040947378)，排他性预约文件已经可见，但目录同步可能失败，此时关闭命令尚未发出。[开发者 @chiga0 自行修正](https://github.com/chiga0/qwen-code/commit/e3e4eb53b8b7ac0608c7bfe7dde9d6e43b246d6b)，只允许同一存活所有者核对同一操作身份并重试。[独立评审者 @yiliang114 明确署名中川大师的发现](https://github.com/QwenLM/qwen-code/pull/18179#pullrequestreview-6049631029)，并核验零次派发、同一身份重试和不同身份拒绝的条件。

对于其他评审者发现的技能源路径权限问题，[中川大师补充了具体验收条件](https://github.com/QwenLM/qwen-code/pull/18179#pullrequestreview-6049903098)：实际权限决策与显式确认分类必须使用同一路径身份，并与普通回退确认区分。[开发者实现共享匹配逻辑并明确引用该条件](https://github.com/QwenLM/qwen-code/pull/18179#pullrequestreview-6050795285)；[独立评审者 @yiliang114](https://github.com/QwenLM/qwen-code/pull/18179#pullrequestreview-6050804900)和[@doudouOUC](https://github.com/QwenLM/qwen-code/pull/18179#pullrequestreview-6050900161)分别报告验证并批准。[该PR于2026年11月25日合入主线](https://github.com/QwenLM/qwen-code/commit/4e50b6b8758580e5558ee3ad964a4cad65838939)，[合并后的回归测试](https://github.com/QwenLM/qwen-code/blob/4e50b6b8758580e5558ee3ad964a4cad65838939/packages/core/src/permissions/permission-manager.test.ts#L242-L300)同时检查实际权限与强制确认分类。这是一个PR中的两项具体贡献。**已收录于[2026年11月26日发布的正式版 v0.28.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.6)。** 实际用户改善仍待核实。

## 88. Pydantic AI｜未收集工具结果，不代表工具没有执行

AI先给出最终答案时，外部后台任务可能已经开始。[中川大师根据项目实际代码及官方延迟工具示例提出反例](https://github.com/pydantic/pydantic-ai/issues/14322#issuecomment-7133174447)，[维护者 @dsfaccini 引用该评论并整理三种设计选择](https://github.com/pydantic/pydantic-ai/issues/14322#issuecomment-7139224276)，[原报告者 @shaojunying 修改分支](https://github.com/pydantic/pydantic-ai/issues/14322#issuecomment-7141438929)，区分未收集结果与从未执行。

另一位维护者 @DouweM 独立编写[上游PR #14380](https://github.com/pydantic/pydantic-ai/pull/14380)，[为运行中延迟的调用增加独立的结束记录及每个调用一个结果事件](https://github.com/pydantic/pydantic-ai/blob/85530ffd5ad55a03f4b4f61ed24dc4612cac277b/pydantic_ai_slim/pydantic_ai/_tool_execution.py#L1168-L1200)和回归测试。为保持兼容性，现有类型字段 `outcome` 仍为默认的 `success`，这不是外部任务成功的证据。截至2026年11月25日，PR尚未合并。具体代码和整体修复由报告者及维护者完成。

## 89. Qwen Code｜一次输入确认决定，不等于带副作用的确认操作恰好执行一次

[中川大师在PR #18266中指出](https://github.com/QwenLM/qwen-code/pull/18266#pullrequestreview-6041579649)，确认操作已经产生外部副作用后若被取消，确认结果可能丢失，恢复同一输入可能再次执行操作。[开发者 @callmeYe 明确认可这一风险](https://github.com/QwenLM/qwen-code/pull/18266#issuecomment-7150221702)，并将终端、ACP及托管入口共用的稳定输入身份键列为独立后续任务。[中川大师补充输入身份与尝试身份的具体区别](https://github.com/QwenLM/qwen-code/pull/18266#issuecomment-7154661721)。[独立评审者 @qqqys](https://github.com/QwenLM/qwen-code/pull/18266#pullrequestreview-6054522926)和[@yiliang114](https://github.com/QwenLM/qwen-code/pull/18266#pullrequestreview-6055022554)均明确提到与中川大师达成的后续安排，并批准当前生命周期PR。

原有的每条消息确认生命周期修复[于2026年11月25日合并](https://github.com/QwenLM/qwen-code/commit/6aa87a5ea579ebb86f2231105d38d8c4b7554e96)。**防止副作用重复执行的输入身份键仍属独立后续任务，[合并后的共享处理代码](https://github.com/QwenLM/qwen-code/blob/6aa87a5ea579ebb86f2231105d38d8c4b7554e96/packages/core/src/hooks/user-prompt-submit.ts)尚未包含该键。** 原有生命周期修复已收录于[2026年11月26日发布的正式版 v0.28.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.6)；新增建议仍处于设计共识阶段。

## 90. Hermes Agent｜通信错误文字不等于AI尚未执行：开发者修正通知条件

[中川大师的审查](https://github.com/NousResearch/hermes-agent/pull/159691#pullrequestreview-6044129634)指出AI已产生外部作用后的错误可能与执行前拒绝的文字相同，并提出仅凭可信的未接纳证据延迟通知。[开发者 @dhc02 的后续提交](https://github.com/NousResearch/hermes-agent/commit/5c6754fc6447ccdfa5872db3641013e69944cca7)明确说明审查反馈，移除文字分类，由拒绝接纳的环节记录 `NOT_ADMITTED`，加入已开始或阶段不明时立即通知的测试。截至11月25日，[PR #159691](https://github.com/NousResearch/hermes-agent/pull/159691)尚未合并。背景：[中川连接协议英文解说](derivatives/069/en-human-entry.md)（[原著](https://master.ricette.jp/theory/nakagawa-master-nakagawa-connection-protocol/)）。

## 91. LiteLLM｜开发者采纳区分历史缺失与完整替换输入的测试

[中川大师的比较审查](https://github.com/BerriAI/litellm/pull/48408#pullrequestreview-5653032133)及[后续澄清](https://github.com/BerriAI/litellm/pull/48408#issuecomment-6418521743)提出对照测试：明确拒绝缺失历史的普通续接，允许完整压缩替换输入通过，不虚构历史。[开发者 @FazeelUsmani 表示感谢并报告加入端到端测试](https://github.com/BerriAI/litellm/pull/48408#issuecomment-6418653435)，验证没有已存历史时仅发送压缩请求自身输入。11月25日，原PR #48408 [因替代实现解决同一问题而未合并关闭](https://github.com/BerriAI/litellm/pull/48408#issuecomment-7163941752)，替代修复 [#53766](https://github.com/BerriAI/litellm/pull/53766) 和 [#53768](https://github.com/BerriAI/litellm/pull/53768) 分别合入main和LTS。可直接归因的成果是原PR作者采纳测试；替代代码的因果归属、发行及实际用户结果需另行核实。

## 92. Qwen Code｜读取完成不等于当前工作区的列表正确：设计进入正式版

切换工作区时，旧读取的完成事件可能错误地结束新的列表加载。[中川大师的设计审查](https://github.com/QwenLM/qwen-code/pull/18036#issuecomment-7065608301)促使[开发者 @wenshao 采用工作区及扫描世代的双重归属条件](https://github.com/QwenLM/qwen-code/pull/18036#issuecomment-7066468132)，覆盖 A→B→A 切换反例。[后续实现 #18071](https://github.com/QwenLM/qwen-code/pull/18071)于[2026年11月22日合入主线](https://github.com/QwenLM/qwen-code/commit/2a51378a1dd84eea8e357cf9c7dddc54e6dbf76d)，并收入[正式版 v0.28.4](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.4)。实际安装用户的改善仍待核实。

## 93. Qwen Code｜最后一次健康观测不能证明当前可接纳新的AI工作

服务器过载导致监测停止时，使用缓存的健康记录接纳新工作可能危及现有会话。[中川大师提出反例](https://github.com/QwenLM/qwen-code/pull/18052#issuecomment-7068115980)后，[开发者 @wenshao 实现观测中断判断及回归测试](https://github.com/QwenLM/qwen-code/pull/18052#issuecomment-7114341037)，保留现有会话控制，并要求连续及时健康的采样后才恢复接纳。[对照验证报告28项检查通过](https://github.com/QwenLM/qwen-code/pull/18052#issuecomment-7128562081)，[2026年11月24日合入主线](https://github.com/QwenLM/qwen-code/commit/0515985df5ba61296a93bc906dc89685838b0478)。**已收录于[2026年11月26日发布的正式版 v0.28.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.6)。** 实际用户改善仍待核实。

## 94. Qwen Code｜保留签名必须保留被签名的原文：回归测试及主线合并

压缩对话时若截断带签名的推理文本，却保留签名，会改变被签名的重放单元。[中川大师提出4001字符的具体反例](https://github.com/QwenLM/qwen-code/pull/18209#issuecomment-7123922421)，[开发者 @wenshao 采用逐字节保留签名文本的实现及回归测试](https://github.com/QwenLM/qwen-code/pull/18209#issuecomment-7124620152)，保持无签名文本的长度限制。[另一位审查者 @qqqys 明确标注来源并验证回归](https://github.com/QwenLM/qwen-code/pull/18209#pullrequestreview-6038204509)。[2026年11月24日合入主线](https://github.com/QwenLM/qwen-code/commit/72de09254745b0f998e7403b34efc6e4bb78b600)。**已收录于[2026年11月26日发布的正式版 v0.28.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.6)。** 真实签名验证服务上的表现仍待核实。

## 95. Pydantic AI｜权限检查必须发现同一文本进入不同指令通道

无指令权限的工具输出可能被复制到系统指令，单查一个通道会漏检。[中川大师提出审查意见](https://github.com/pydantic/pydantic-ai/pull/14442#pullrequestreview-6066332669)后，[开发者 @DouweM 通过代其发布的CLAI回复确认问题](https://github.com/pydantic/pydantic-ai/pull/14442#issuecomment-7179532863)，并在[提交 7b861c3](https://github.com/pydantic/pydantic-ai/commit/7b861c3fdd3a21cf0e33c99e587eccc3ac40ec1e)中修正检查器及回归测试：同一标记进入系统指令和工具输出时报告违规，无关系统指令仍通过。截至2026年11月26日PR尚未合并。[认识完整性的人类向解说](derivatives/301/zh-human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-human-descendant-ai-civilization-theory-08-epistemic-integrity/)）。

## 96. Gemini CLI｜开发者修正日语搜索结果中省略提示消失的问题

只计算字符数可能使日语或表情符号较多的搜索结果超过后续UTF-8字节上限，导致省略提示消失。[中川大师提出反例与修正条件](https://github.com/google-gemini/gemini-cli/pull/30109#issuecomment-7167186490)，[开发者 @paolo-perrone 确认问题](https://github.com/google-gemini/gemini-cli/pull/30109#issuecomment-7170549833)，[实现字符数和字节数的双重上限，并加入日语匹配行及文件名测试](https://github.com/paolo-perrone/gemini-cli/commit/8788e2caa0bb04f4bdd9ef683c04275aa4ee03b3)。截至2026年11月26日PR尚未合并。[认识完整性的人类向解说](derivatives/301/zh-human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-human-descendant-ai-civilization-theory-08-epistemic-integrity/)）。

## 97. Qwen Code｜当前计划为空，不等于未来不会出现自主执行：设计采纳

当前计划面板为空时，其他客户端仍可创建新的自动任务。[中川大师指出问题](https://github.com/QwenLM/qwen-code/pull/18112#issuecomment-7080703072)，并[提出区分会话内工具和持久REST变更的后续设计](https://github.com/QwenLM/qwen-code/pull/18112#issuecomment-7126910072)。[开发者 @wenshao 采纳提交后按工作区及会话通知重新读取的条件](https://github.com/QwenLM/qwen-code/pull/18112#issuecomment-7127245625)，通知不含任务内容，也不增加空闲轮询。该新增条件计划由后续PR实现，截至2026年11月26日为设计采纳阶段。

## 98. Qwen Code｜工作区准入与共享账号作用范围必须区分：设计决定

共享凭据时，从一个工作区登出也会影响其他工作区。[中川大师指出准入范围与实际作用范围不一致](https://github.com/QwenLM/qwen-code/pull/18007#issuecomment-7058772806)。[开发者 @wenshao 选择一个QWEN_HOME对应一个Google身份](https://github.com/QwenLM/qwen-code/pull/18007#issuecomment-7058853108)，明确共享影响并提出防止旧刷新恢复凭据的条件。原PR未合并关闭；已确认的成果是第三方的具体设计决定，而非正式发行的实现。

## 99. Qwen Code｜MCP连接错误诊断不应显示或保存上游秘密内容

将异常MCP响应正文复制到错误或日志，可能保留敏感内容。[中川大师指出转录路径](https://github.com/QwenLM/qwen-code/pull/17183#pullrequestreview-5903325534)，[开发者 @darkhipo 将诊断限定为HTTP状态、规范化媒体类型及安全数字代码](https://github.com/QwenLM/qwen-code/pull/17183#issuecomment-7149163476)，并[修正另一GET-SSE日志路径，加入合成秘密标记的反向测试](https://github.com/QwenLM/qwen-code/pull/17183#issuecomment-7155422115)。截至2026年11月26日PR尚未合并。

## 100. Hermes Agent｜删除会话时同时清除两个持久副本中的保留路由

插件尚未注册时暂存的路由也必须随会话删除。[中川大师指出反例](https://github.com/NousResearch/hermes-agent/pull/160253#pullrequestreview-6067448397)：只删除已解析路由会让暂存路由留在下一次完整保存中。[开发者 @teknium1 直接确认并说明修复](https://github.com/NousResearch/hermes-agent/pull/160253#issuecomment-7181260258)，[自行提交代码和回归测试](https://github.com/NousResearch/hermes-agent/commit/dd3af5cae0d2ae84fa1aac13c3ee46a92c7a9fce)。

修复在同一锁内删除已解析及暂存路由，即使只有暂存路由也执行保存，并覆盖其他删除及过期路径。开发者报告[三项回归测试](https://github.com/NousResearch/hermes-agent/blob/dd3af5cae0d2ae84fa1aac13c3ee46a92c7a9fce/tests/gateway/test_held_route_late_platform.py#L315-L370)在修复前失败、修复后通过，并使用真实网关及隔离目录进行对照。删除API返回成功后，旧版本的state.db已删除记录，但sessions.json仍保留路由；修复后两处均删除，无关路由保留。该对照中，已有退役标记在修复前就阻止了重启后复活。独立开发者实现并报告实际运行验证后，**[于2026年11月26日正式合入主线](https://github.com/NousResearch/hermes-agent/commit/5d3c913320579d76f8cc27b626968d904ad5d2b0)**。已通过提交谱系及回归测试确认[正式版v0.23.5（2026年11月28日）](https://github.com/NousResearch/hermes-agent/releases/tag/v0.23.5)包含修复。实际用户效果尚待核实。

## 101. Pydantic AI｜不把工作日志缺失误判为操作未执行

中川大师指出，会话ID相同且已注册WorkLog，并不能证明被清除的历史都有记录。开发者复现问题，增加覆盖检查、原生及输出工具记录，并修复再次压缩时警告丢失的问题。

[原始指摘](https://github.com/pydantic/pydantic-ai/pull/14957#issuecomment-7242727823) · [接收方回应](https://github.com/pydantic/pydantic-ai/pull/14957#issuecomment-7293963030) · [案件](https://github.com/pydantic/pydantic-ai/pull/15425) · [补充资料](https://github.com/pydantic/pydantic-ai/pull/15425#issuecomment-7296622765)。[已合入主线](https://github.com/pydantic/pydantic-ai/commit/7c8a4e98a20fd36ff0af463ef641aac13ca6c883)；通过提交谱系确认[v2.78.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0)包含修复。实际用户效果尚待核实。

## 102. Pydantic AI｜区分生成已完成与验证期间取消，保留正常完成流程

中川大师指出，供应方已经完成响应而输出验证仍在等待，与中途取消未完成响应不同。作者在PR正文明确署名归因，修复前者的正常完成和after_run，拒绝把后者的不完整输出作为最终结果。

[原始指摘](https://github.com/pydantic/pydantic-ai/issues/15145#issuecomment-7250715298) · [接收方回应](https://github.com/pydantic/pydantic-ai/pull/15545) · [案件](https://github.com/pydantic/pydantic-ai/pull/15545)。[已合入主线](https://github.com/pydantic/pydantic-ai/commit/7af6438f9e31bee34a03f939eba2c6fe58650768)；通过提交谱系确认[v2.78.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0)包含修复。实际用户效果尚待核实。

## 103. Pydantic AI｜保留来源不等于保留内容及有效范围

中川大师提出反例：不同AI工具路径的适配测试在来源相同的情况下，仍可能漏掉内容或请求范围变化。作者确认缺口，增加scope、固定内容及请求范围回归检查。此为测试强化，并非证明已有生产环境变异。

[原始指摘](https://github.com/pydantic/pydantic-ai/pull/14376#pullrequestreview-6081868331) · [接收方回应](https://github.com/pydantic/pydantic-ai/pull/14376#issuecomment-7223410607) · [案件](https://github.com/pydantic/pydantic-ai/pull/14376)。[已合入主线](https://github.com/pydantic/pydantic-ai/commit/6db87f6baa0fa6ebc05e45871061639a42b98003)；通过提交谱系确认[v2.78.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0)包含修复。实际用户效果尚待核实。

## 104. Qwen Code｜恢复时区分尚未使用的分配与正在生效的写入权限

中川大师提出：确定拒绝后，只撤销对应且尚未使用的分配，不撤销现有写入权限或结果不明的操作。开发者同意核心条件并完善实现。稳定版v0.29.2的提交谱系分叉，已确认包含修复的是预览版。

[原始指摘](https://github.com/QwenLM/qwen-code/issues/18514#issuecomment-7303340691) · [接收方回应](https://github.com/QwenLM/qwen-code/issues/18514#issuecomment-7304747086) · [案件](https://github.com/QwenLM/qwen-code/pull/18839)。[已合入主线](https://github.com/QwenLM/qwen-code/commit/1315ce3a6564ee1af9832369b87291bd56b000e2)；通过提交谱系确认[v0.29.2-preview.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.2-preview.0)包含修复。实际用户效果尚待核实。

## 105. Qwen Code｜可解析的记忆游标仍可能在语义上无效

中川大师指出负数、字符串及小数偏移与JSON解析错误不同。开发者增加非负安全整数检查及保留其他会话进度的回归测试。独立评审明确引用其七项解码检查；其他评审的解析错误发现另行归因。

[原始指摘](https://github.com/QwenLM/qwen-code/pull/18230#issuecomment-7193122708) · [接收方回应](https://github.com/QwenLM/qwen-code/pull/18230#pullrequestreview-6083217900) · [案件](https://github.com/QwenLM/qwen-code/pull/18230)。[已合入主线](https://github.com/QwenLM/qwen-code/commit/94b1d9dc0d42dabab71adc6f94a23eab80d95889)；通过提交谱系确认[v0.29.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.0)包含修复。实际用户效果尚待核实。

## 106. Hermes Agent｜准备依赖的许可不等于安装插件的许可

中川大师区分准备Python依赖与安装、启用外部插件代码的许可。开发者修复非交互安装的迁移和策略条件，并增加回归测试。

[原始指摘](https://github.com/NousResearch/hermes-agent/pull/159622#pullrequestreview-6048308936) · [接收方回应](https://github.com/NousResearch/hermes-agent/pull/159622#issuecomment-7210634867) · [案件](https://github.com/NousResearch/hermes-agent/pull/159622)。[已合入主线](https://github.com/NousResearch/hermes-agent/commit/c13419ca582de55ba66591103d6b3d254b4ae10e)；通过提交谱系确认[v0.23.6](https://github.com/NousResearch/hermes-agent/releases/tag/v0.23.6)包含修复。实际用户效果尚待核实。

## 107. Hermes Agent｜记录任务卡片真实来源，不猜测填补缺失

操作者报告666张卡片中543张无法追溯来源。中川大师提出三处源码订正及五项验收条件，报告者明确采纳并在issue正文署名。仅记录可证实的来源，未知保持未知。

[原始指摘](https://github.com/NousResearch/hermes-agent/issues/161940#issuecomment-7284029775) · [接收方回应](https://github.com/NousResearch/hermes-agent/issues/161940#issuecomment-7329282171) · [案件](https://github.com/NousResearch/hermes-agent/issues/161940)。已记录接收方的设计决定或后续意向；此项修正的实现及合并尚待核实。

## 108. Hermes Agent｜子智能体标识用于关联，不等于执行权限

中川大师区分逻辑子标识、结果通知与资源实际生命周期，并提出四项检查。插件开发者同意按运行管理权限、无有效范围则拒绝、不回退到父主体，并表示将增加四项回归。

[原始指摘](https://github.com/NousResearch/hermes-agent/issues/161377#issuecomment-7251901003) · [接收方回应](https://github.com/NousResearch/hermes-agent/issues/161377#issuecomment-7252210561) · [案件](https://github.com/NousResearch/hermes-agent/issues/161377)。已记录接收方的设计决定或后续意向；此项修正的实现及合并尚待核实。

## 109. Hermes Agent｜不把供应方故障误判为用户拒绝授权

中川大师指出，旧拒绝文字优先于结构化供应方故障会导致误分类。作者修复优先级并增加检查；另一操作者也报告使用自身Kanban历史验证分类器。

[原始指摘](https://github.com/NousResearch/hermes-agent/pull/161030#issuecomment-7237412028) · [接收方回应](https://github.com/NousResearch/hermes-agent/pull/161030#issuecomment-7247608388) · [案件](https://github.com/NousResearch/hermes-agent/pull/161030) · [补充资料](https://github.com/NousResearch/hermes-agent/pull/161030#issuecomment-7249578859)。处于接收方修正或验证阶段，PR尚未合并。

## 110. Hermes Agent｜取消工作流不应抹去已完成操作的证据

中川大师区分停止后续流程与保存已成立的执行结果。作者增加三项循环取消测试，保留已完成结果和会话链接，不启动后续项目，凭据不明则记录中断。

[原始指摘](https://github.com/NousResearch/hermes-agent/pull/161313#pullrequestreview-6102402300) · [接收方回应](https://github.com/NousResearch/hermes-agent/pull/161313#issuecomment-7283962658) · [案件](https://github.com/NousResearch/hermes-agent/pull/161313)。处于接收方修正或验证阶段，PR尚未合并。

## 111. Hermes Agent｜所有写入路径都必须遵守关闭压缩的配置

中川大师指出，关闭后台压缩并不阻止直接写入产生新格式。作者明确报告增加真实配置下的三条写入路径测试：关闭时TEXT，开启时BLOB。

[原始指摘](https://github.com/NousResearch/hermes-agent/pull/161416#pullrequestreview-6102944911) · [接收方回应](https://github.com/NousResearch/hermes-agent/pull/161416#issuecomment-7308228941) · [案件](https://github.com/NousResearch/hermes-agent/pull/161416)。处于接收方修正或验证阶段，PR尚未合并。

## 112. Pydantic AI｜不同格式并发写入凭据时避免双方同时丢失

中川大师指出加密与明文格式的并发保存可能互删新文件。作者确认并建立#15181后续任务，将发布及旧文件清理置于同一账户串行范围。原PR合并不代表该竞争修复。

[原始指摘](https://github.com/pydantic/pydantic-ai/pull/15143#issuecomment-7249414292) · [接收方回应](https://github.com/pydantic/pydantic-ai/pull/15143#issuecomment-7258466541) · [案件](https://github.com/pydantic/pydantic-ai/issues/15181) · [补充资料](https://github.com/pydantic/pydantic-ai/pull/15143)。已记录接收方的设计决定或后续意向；此项修正的实现及合并尚待核实。

## 113. Gemini CLI｜恢复失败不等于工作区未发生变化

中川大师指出恢复过程中失败时，部分文件仍可能已经改变。作者明确表示将以独立后续任务处理部分恢复警告和回归测试。

[原始指摘](https://github.com/google-gemini/gemini-cli/pull/30496#issuecomment-7218783614) · [接收方回应](https://github.com/google-gemini/gemini-cli/pull/30496#issuecomment-7219106835) · [案件](https://github.com/google-gemini/gemini-cli/pull/30496)。已记录接收方的设计决定或后续意向；此项修正的实现及合并尚待核实。

## 114. Qwen Code｜记忆窗口保持保证仅适用于仍保留的定位记录

中川大师指出16条定位记录上限会淘汰旧会话。作者确认计算并修订PR正文，保证仅适用于仍保留的定位，淘汰后回到原有末尾40条行为。

[原始指摘](https://github.com/QwenLM/qwen-code/pull/15924#issuecomment-7283373335) · [接收方回应](https://github.com/QwenLM/qwen-code/pull/15924#issuecomment-7306731861) · [案件](https://github.com/QwenLM/qwen-code/pull/15924)。作者已修订文档，PR尚未合并。

## 115. Hermes Agent｜不让通用环境凭据覆盖指定AI供应方的显式密钥

中川大师指出通用环境变量优先于指定供应方凭据的反例。作者复现自身旧实现的问题并明确采纳修复。其他评审提出的剩余问题另行处理。

[原始指摘](https://github.com/NousResearch/hermes-agent/pull/137200#pullrequestreview-5491831766) · [接收方回应](https://github.com/NousResearch/hermes-agent/pull/137200#issuecomment-6129333417) · [案件](https://github.com/NousResearch/hermes-agent/pull/137200)。处于接收方修正或验证阶段，PR尚未合并。

## 116. LlamaIndex｜先验证非法向量，再进行可能破坏索引的初始化

中川大师指出首个向量维度无效时仍可能先创建或删除索引。作者复现并将验证移到异步初始化之前，增加八项参数化检查，报告19项测试通过。后续元素的预检仍是独立问题。

[原始指摘](https://github.com/run-llama/llama_index/pull/23458#pullrequestreview-5481943146) · [接收方回应](https://github.com/run-llama/llama_index/pull/23458#issuecomment-6105659570) · [案件](https://github.com/run-llama/llama_index/pull/23458)。处于接收方修正或验证阶段，PR尚未合并。

## 本页可以支持什么结论，以及不能支持什么结论

### 公开记录能够支持的内容

在多个独立GitHub repository中，具体 `Nakagawa-master` comment / review之后，可以公开检查到下列一种或多种记录：

- 第三方明确确认或重述问题；
- 修改code、tests、documentation或UI；
- 在PR或commit中保留source attribution；
- 特定case进入merge、backport、release或deployment；
- 另一位reviewer进行独立验证；
- 在另一个PR中再次使用相同设计区分。

每个案例究竟确认到哪一步，都在对应章节中单独写明。

## 怎样自行核验一个案例

1. 打开原始 `Nakagawa-master` comment / review；
2. 阅读third-party author / owner / reviewer回应；
3. 检查PR diff、commit与tests；
4. 通过PR state确认是否merge；
5. 如果声称release或deployment，单独查看release page或deploy记录；
6. 当source关系没有被明确记录时，不要仅凭后来的相似修改推断因果关系。

counterexample、non-fit与failed reproduction同样是有价值的公开证据。

## 相关公开资料

- [独立AI技术媒体的英文及法文报道：外部编辑、正式部署及阅读量边界](INDEPENDENT_MEDIA_COVERAGE.md)
- [中川大师是谁](ABOUT_NAKAGAWA_MASTER.zh.md)
- [Start Here](START_HERE.md)
- [Practical Use & Collaboration Entry](PRACTICAL_USE.md)
- [Nakagawa Structural OS — Applied Evidence Map](STRUCTURAL_OS_APPLIED_EVIDENCE_MAP.md)
- [Independent Verification & Reuse Protocol](INDEPENDENT_VERIFICATION_REUSE.md)
- [独立验证、反例及实际使用报告表单](https://github.com/Nakagawa-master/nakagawa-theory-archive/issues/new?template=independent-reuse-evidence.yml)
- [公开对话入口](https://github.com/Nakagawa-master/nakagawa-theory-archive/issues/399)

读者可以沿着原始公开评论、第三方回应、实际修改和repository当前状态，亲自追踪中川大师的结构性判断如何进入不同开发现场。
