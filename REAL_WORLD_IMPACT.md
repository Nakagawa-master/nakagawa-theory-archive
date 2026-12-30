# REAL WORLD IMPACT

*世界最先端のAI・OSS開発等に働きかけ、実装されるに至った取り組み記録*

言語: **日本語** | [English](REAL_WORLD_IMPACT.en.md) | [中文](REAL_WORLD_IMPACT.zh.md)

**公開記録は111件。** 世界中の開発者が関わる先端AI・ソフトウェアの現場で、**因果・構造分析による問題の発見・指摘・提案が、実際のコード修正やテスト、さらには正式リリースにまでつながっています**。数十万のGitHubスターを集めるAIエージェント「OpenClaw」、世界的な開発者向け分析基盤「PostHog」、企業向けAIアプリ基盤「MemberJunction」、アリババ系QwenのAI開発ツール「Qwen Code」、Pythonの著名なPydantic開発チームが手がけるAIエージェント基盤「PydanticAI」など、異なるプロジェクトで起きた変化を、元の議論と実装記録から確かめられます。

たとえば、ある人の設定を変えただけで、関係のない人のAI作業が止まる。OpenClawの修正作業中に見つけたのは、**まだ残っていた別の承認失効条件**でした。開発者はそのコメントを報告元として明記し、別PRでコードと回帰テストを修正・マージしました。

- **[CUGA Agent｜正式版の回帰テストに功績が明記](https://github.com/cuga-project/cuga-agent/blob/v0.4.6/src/cuga/backend/cuga_graph/nodes/cuga_lite/tests/test_fc_actions.py#L392-L414)** — 正常なツール結果を実行失敗と混同する欠陥を[指摘](https://github.com/cuga-project/cuga-agent/pull/777#pullrequestreview-5468178558)し、[独立開発者が修正](https://github.com/cuga-project/cuga-agent/pull/777#issuecomment-6107352135)。[正式版 v0.4.6（2026年11月22日公開）](https://github.com/cuga-project/cuga-agent/releases/tag/v0.4.6)に収録され、回帰テストに `Nakagawa-master` の名前が残されています。[事例86を読む](#86-cuga-agent正常なツール結果を失敗と誤認しない設計正式版の回帰テストに本人の功績を明記)。
- **[OpenClaw](https://github.com/openclaw/openclaw/pull/160856)** — 数十万スターのAIエージェント。**[公式リリース文書に `@Nakagawa-master` の名前を掲載](https://github.com/openclaw/openclaw/blob/main/docs/releases/2026.9.7.md)**（掲載対象は[別件の #160136](https://github.com/openclaw/openclaw/pull/160136)）。さらに別の[#160856](https://github.com/openclaw/openclaw/pull/160856)では、指摘を報告元と明記した独立開発者が**回帰テスト49件成功・正式マージ**。[事例51を読む](#51-openclawaiの権限変更で他人の処理まで止まる問題をレビューし公式リリースノートに名前が掲載)。
- **[Qwen Code｜保守側が名前を明示して謝辞を記載し、正式安定版に収録](https://github.com/QwenLM/qwen-code/pull/21407)** — MCPツール変更通知後の**失敗・成功・削除・遅い応答の逆転、起動中通知の取りこぼし**を分ける検証条件の提示が、Qwen保守側によりP0-a実装の参照と明記され、PR #21407本文でも `glmn` と `Nakagawa-master` の名前が謝辞として明示されました。同PRは2026年12月19日に本線へマージされ、**[正式安定版 v0.30.8](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.8)** のリリースノートに収録されています。受影響ユーザーの独立復測・利用者規模・PREの独立AI原典利用は未確認です。[事例43を読む](#43-qwen-codemcpツールの変更通知後失敗した一覧更新を現在も使用可能の根拠にしない)。
- **[MemberJunction](https://github.com/MemberJunction/MJ/issues/4475)** — 同じIDでも他人のデータを上書きしてよいとは限らない。この違いを受け手がコードとテストに反映し、[正式版 v6.1.2 を公開](https://github.com/MemberJunction/MJ/releases/tag/v6.1.2)しました。[事例3を読む](#3-memberjunction同じidと上書きしてよい所有権を分ける)。
- **[PostHog](https://github.com/PostHog/posthog/pull/92252)** — AIが出した数字と、製品が実際に測った数字を区別する提案。開発側が作り直した3件の後続PRは**マージされ、開発環境と米欧の本番環境へのデプロイが記録**されています。利用者への機能開放は別途確認が必要です。[事例1を読む](#1-posthogaiが提示した数値とposthog自身の測定値を分ける)。
- [Qwen Code｜保護ファイルへの書き込みを見逃す権限判定の修正](https://github.com/QwenLM/qwen-code/pull/15681)：読み取り操作が誤って拒否されるという当初の報告を検討する中で、逆に、保護ファイルへの書き込みが見逃される別の問題を[指摘し、両方を区別する検証条件を示しました](https://github.com/QwenLM/qwen-code/issues/15600#issuecomment-6412304134)。元の報告者 Suaroman が[権限判定の試験で確かめ](https://github.com/QwenLM/qwen-code/issues/15600#issuecomment-6413173175)、修正と回帰テストを実装。11月1日に[マージ](https://github.com/QwenLM/qwen-code/pull/15681)され、11月2日公開の[正式版 v0.26.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.26.6)に収録されました。
- **[Qwen Code](https://github.com/QwenLM/qwen-code/pull/13923)** — AIが「操作を止めた」と言っても、今回の呼び出しが実際に停止したとは限らない。提示された反例を開発者が確認して修正し、[2026年10月12日に本線マージ](https://github.com/QwenLM/qwen-code/pull/13923)されました。[事例47を読む](#47-qwen-code誰かが停止したという記録は今回の呼び出しが停止した証拠ではない)。
- **[The Daily AI Pulse｜外部AI技術メディアに英仏2言語で掲載](https://github.com/GadDev/daily-ai-pulse/pull/253)** — **別件のQwen Codeレビュー証拠の問題**を外部の編集者が記事として編集・採用し、[英語](https://daily-ai-pulse-db253.web.app/stories/2026-10-26-qwen-review-integrity/)と[フランス語](https://daily-ai-pulse-db253.web.app/fr/stories/2026-10-26-qwen-review-integrity/)の2言語で**本番公開**。レビューで示した検証提案も記事に出典付きで掲載されています。[掲載・配信の詳細](#外部ai技術メディアへの掲載oss修正prとは別の第三者編集実績)。
- **[PydanticAI](https://github.com/pydantic/pydantic-ai/pull/9982)** — AIの会話履歴で「重複を防いだ」と見えても余計な書込みが残る条件を指摘。開発者が再現してテストと実装を変更し、[2026年10月16日にマージ](https://github.com/pydantic/pydantic-ai/pull/9982)されました。[事例41を読む](#41-pydanticai同じidempotency-keyの再送が未参照メッセージを増やさない)。

中川マスター（Nakagawa Master）は Keisuke Nakagawa の筆名です。ここでの貢献は**問題の発見、原因の切り分け、反例と検証条件の提示**です。修正コードを実際に書いたのは各プロジェクトの開発者。だからこそ、異なるチームが自分たちの判断で何を変更したかを見れば、活動の広がりと再現性を検討できます。

これらの公開事例に関心を持った方は、[中川マスター本人のGitHub活動](https://github.com/Nakagawa-master)や[本人が公開した公式原典](https://master.ricette.jp/)も直接確認できます。

**111の番号付き外部作用事例**は、この下にすべて残しています。元コメント、第三者側の応答・変更、マージやリリースの有無を各事例から直接確認できます。各事例では、受け手が実際に変更した内容と、公開された現在の状態を併記しています。AI向けの原典探索には別の[AI / LLM用入口](AI_START_HERE.md)があります。

## 1. PostHog｜AIが提示した数値と、PostHog自身の測定値を分ける

**起点:** [PostHog/posthog#92252](https://github.com/PostHog/posthog/pull/92252) の Nakagawa-master review  
**現在状態:** **開発側が作り直した3件の後続PRは、2026年10月2日にすべてmasterへマージ**され、dev・米国／欧州の本番環境へのデプロイも記録されています。元の[#92252](https://github.com/PostHog/posthog/pull/92252)は、その実装を後続へ移すため**2026年9月28日に未マージでクローズ**されました。開発者が置換先を明記した結果、成果はoutcome measurement [#107879](https://github.com/PostHog/posthog/pull/107879)、独立した計測とevidence表示 [#107795](https://github.com/PostHog/posthog/pull/107795)、提案とaction [#107802](https://github.com/PostHog/posthog/pull/107802)へ分かれています。**ただし**feature flagで公開が制限されており、顧客が利用できたことや実利用は未確認です。

PostHogのworkflow scoutは、AIがworkflow改善案と数値的なevidenceを人に提示する仕組みです。

Nakagawa-master のreviewは、producer / scoutが送った数値と、実際のworkflow・version・stepからPostHog側が測定した数値を同一視しないよう指摘しました。

- [Nakagawa-master evidence review](https://github.com/PostHog/posthog/pull/92252#pullrequestreview-5233849200)
- [元PRをsuccessorへ置換したauthor説明](https://github.com/PostHog/posthog/pull/92252#issuecomment-5872695227)
- [current measurement successor #107795](https://github.com/PostHog/posthog/pull/107795)
- [current suggestion/action successor #107802](https://github.com/PostHog/posthog/pull/107802)

元PR #92252のauthorは、#92252をそのままmergeせず、stack分割後に **#107802が置換し、outcome measurementとevidence surfaceは#107795へ移った** と明記しています。したがって、現在の実装状態を確認するときは旧PRのheadではなくsuccessorを見る必要があります。

#107795のcurrent PRは、次の境界を実装しています。

- suggestion filing時に、PostHogが対象workflow / version / stepのmetricをserver側で読み直す。
- producer自身が送った数値と、PostHog側の読み取りを別に保持・表示する。
- PostHogが確認できた値を **Measured by PostHog**、確認できないproducer値を **Unverified** として区別する。
- producerがpayloadへ偽の measured を入れても、その値をserver measurementとして採用しない。
- producerのheadline値・denominatorとPostHog自身の読み取りが違えば、その不一致を表示する。
- click suggestionをopen rateで誤比較していた不具合も、対象metricを正しく測るよう修正している。

PR本文の実ブラウザ検証では、意図的に fake measured data をproducer payloadへ入れた場合でも、保存されたevidenceにはPostHog自身の読み取りが入り、producerの偽measurementがそのままserver-attested evidenceとして残らないことが確認されています。

別のreviewでは **narrow capability != user-grantable capability** も指摘されました。

- [Nakagawa-master capability-boundary review](https://github.com/PostHog/posthog/pull/92252#pullrequestreview-5245587245)

この能力境界を含むsuggestion/action layerはsuccessor #107802側へ移っています。現在のscout contractでも、scoutはsuggestionを作るだけで、approve / publishは人間側の別段階です。ただし、successor stack全体をNakagawa-master単独の成果とは扱いません。

#107879 / #107795 / #107802 は同じstackとして2026-10-02にmasterへmergeされ、deployment botは同一workflowでdev（22:42 UTC）、prod-us（22:57）、prod-eu（23:12）へのdeploymentを記録しています。successor PR本文はいずれも#92252からの分割・置換関係を明記していますが、そこで `Nakagawa-master` 名を再び明示してはいません。

**公開記録から確認できること:** 元review → 同じreceiverのsuccessor stackへ問題・実装が移行 → server-side measurement、Measured by PostHog / Unverified、producer measurement非信頼化、internal scout-only proposal capability、version別outcome reading → tests / real-browser verification → 3PR merge → dev / prod-us / prod-eu deployment。  

---

## 2. Dream｜「内容が安全化されたこと」と「現在も利用してよいこと」を分ける

**対象:** [tushardhara/dream#12](https://github.com/tushardhara/dream/issues/12) → [PR #28](https://github.com/tushardhara/dream/pull/28)  
**現在状態:** PR #28 merged

`Nakagawa-master` の公開コメントは、内容が一度sanitized / approvedされたことを、将来も無条件に利用できる権限として扱わず、actor、recipient、purpose、source lineage、policy stateなど現在条件を再確認する設計を提案しました。

- [Nakagawa-master design contribution](https://github.com/tushardhara/dream/issues/12#issuecomment-5651995689)
- [repository owner response](https://github.com/tushardhara/dream/issues/12#issuecomment-5652003584)
- [merged PR #28](https://github.com/tushardhara/dream/pull/28)
- [公開case note](discovery-notes/implementation-case-sanitized-content-is-not-current-authorization.md)

repository ownerはこの区別をissue上で明示的に受け取り、その後のPRでcurrent rights / lineageの再確認、revocation、recipient変更、source revisionなどを扱う実装とnegative testsを追加しました。

**公開記録から確認できること:** コメント → owner応答 → code / tests → merge。  

---

## 3. MemberJunction｜同じIDと、上書きしてよい所有権を分ける

**対象:** [MemberJunction/MJ#4519](https://github.com/MemberJunction/MJ/pull/4519) → [#4496](https://github.com/MemberJunction/MJ/pull/4496) → [#4546](https://github.com/MemberJunction/MJ/pull/4546) → [v6.1.2](https://github.com/MemberJunction/MJ/releases/tag/v6.1.2)  
**現在状態:** merged → LTS backport merged → v6.1.2 released

migrationで同じprimary keyのrowを見つけても、そのrowを自動的に上書きしてよいとは限りません。

`Nakagawa-master` のreviewは、row identityと、そのrowを誰が管理・収束させる権限を持つかを分ける必要を提示しました。

- [Nakagawa-master contribution](https://github.com/MemberJunction/MJ/pull/4519#issuecomment-5689128135)
- [PR #4519](https://github.com/MemberJunction/MJ/pull/4519)
- [公開case note](discovery-notes/implementation-case-matching-id-is-not-ownership-provenance.md)

その後、第三者reviewerによる確認、authorによるcode / tests / documentation変更、merge、metadata migration生成、LTS backport、v6.1.2 releaseまで公開記録で確認できます。

さらに、MemberJunctionの公開certification issueには、既存rowを含むdatabaseをv6.1.2へupgradeし、該当migration群がcollisionなしで適用されたという外部報告があります。

- [External 6.1.2 certification report](https://github.com/MemberJunction/MJ/issues/4475#issuecomment-5715684968)

同じ報告には別のregressionも記載されているため、このページは「v6.1.2全体に問題がない」とは述べません。

**公開記録から確認できること:** review → 独立確認 → code / tests / docs → merge → backport → release → 該当collisionが発生しなかった外部upgrade report。  

---

## 4. LlamaIndex｜local node identityと、元sourceのidentityを分けて保持する

**対象:** [run-llama/llama_index#21933](https://github.com/run-llama/llama_index/issues/21933) → [PR #23038](https://github.com/run-llama/llama_index/pull/23038) → [current receiver lane #21939](https://github.com/run-llama/llama_index/pull/21939)  
**現在状態:** #23038 closed / unmerged（duplicate整理）・#21939 open / unmerged・compatibility差分をcurrent laneへ返却済み

retrieval処理の途中でtextが保持されていても、upstream document identityが失われれば、後から元sourceへ戻れない場合があります。

`Nakagawa-master` のissue commentは、framework内部のnode identityと、upstream source identityを別の情報として保持するcompatibility boundaryを提示しました。

- [Nakagawa-master comment](https://github.com/run-llama/llama_index/issues/21933#issuecomment-5650957902)
- [source-informed PR #23038](https://github.com/run-llama/llama_index/pull/23038)
- [current receiver lane #21939](https://github.com/run-llama/llama_index/pull/21939)
- [current-lane compatibility comparison](https://github.com/run-llama/llama_index/pull/21939#issuecomment-5989147214)
- [#23038 follow-up after duplicate closure](https://github.com/run-llama/llama_index/pull/23038#issuecomment-5989151512)
- [公開case note](discovery-notes/implementation-case-source-identity-vs-local-node-identity.md)

第三者が開いた#23038は、そのcommentをcompatibility contractとして明示し、`document_id` / `document_name`をmetadataへ保持しつつlocal `TextNode.id_`を独立生成のまま保つ実装とtestsを追加しました。ただし2026-09-28、maintainerはreviewを分散させないため、先に開かれていた#21939を残して#23038をduplicateとしてcloseしました。

ここで二つのPRは意味上同一ではありません。current #21939は、upstream `document.id` を直接 `TextNode.id_` に設定しており、source recoverabilityの修正と同時にlocal node identity contractも変更します。そこで2026-10-05、`Nakagawa-master` はcanonical laneとなった#21939へこの差を具体化し、#23038のprovenance-only metadata実装とregression matrixをportするか、意味差を理由に#23038をreopenする形を提案しました。

**公開記録から確認できること:** source-informedな第三者code/test実装#23038が実在したこと、maintainerがduplicate整理で#21939へreviewを集約したこと、そしてcurrent #21939がまだ元compatibility boundaryを満たす実装ではないため差分がreceiver laneへ明示的に返されたこと。  

---

## 5. MemberJunction｜別のreviewerが同じ問題を自分で検証した例

**対象:** [MemberJunction/MJ#4487](https://github.com/MemberJunction/MJ/pull/4487) / [#4524](https://github.com/MemberJunction/MJ/pull/4524)  
**現在状態:** #4487 merged（2026-09-24） / #4524 closed unmerged（2026-09-21）

#4487では、`Nakagawa-master` がaliased re-exportされたpublic typeについて、内部declaration名と公開alias名を混同するとunsafe renameにつながり得る点を指摘しました。

- [Nakagawa-master review](https://github.com/MemberJunction/MJ/pull/4487#pullrequestreview-5219601735)

その後、別のreviewer `rkihm-BC` が自分のformal reviewで同じ問題を再確認し、source-side nameを保持する修正とregression testを要求しています。

- [independent reviewer confirmation](https://github.com/MemberJunction/MJ/pull/4487#pullrequestreview-5241419422)

#4524でも同じreviewerが `@Nakagawa-master's point about D is confirmed` と明記し、自分でcheckerを実行した結果とともに修正方針をreviewへ取り込んでいます。

- [confirmation on #4524](https://github.com/MemberJunction/MJ/pull/4524#pullrequestreview-5242805347)

その後、両PRでauthor側の実装も進みました。#4487ではaliased re-exportについてalias名とsource declaration名の両方をpublic-symbol setへ保持し、published aliasは`warn`、未re-export siblingは`error`のままというregression testsが追加されました。Nakagawa-masterはcurrent headを再確認し、元指摘が解消されたことをreview `5252973190` で明示しています。#4524ではdirect `[__mj]` formのfail-openが修正され、同じ第三者reviewerが再実行してfalse-pass exit 0からfail-closed exit 1へ変わったことを確認しています。

- [#4487 closure review](https://github.com/MemberJunction/MJ/pull/4487#pullrequestreview-5252973190)
- [#4524 independent re-verification](https://github.com/MemberJunction/MJ/pull/4524#pullrequestreview-5252195432)

**公開記録から確認できること:** 別の第三者reviewerによる名前付き確認に加え、author実装とregression tests、#4487でのorigin reviewer closure、#4524での独立再実行検証まで進んだこと。  

---

## 6. PostHog｜推薦理由の文章と、その理由のsourceを混ぜない

**対象:** [PostHog/posthog#102550](https://github.com/PostHog/posthog/pull/102550) → [#102686](https://github.com/PostHog/posthog/pull/102686)  
**現在状態:** #102550 merged / deployed、#102686 merged / deployed、#107318 merged / dev・prod-us・prod-eu deployed

PostHogのreviewer推薦UIでは、同じ説明文を持つreviewerをgroup化すると、`Code history` と `Added by scout` のような異なるsourceが一つに見える可能性がありました。

`Nakagawa-master` のreviewは、説明文が同じことと、推薦根拠のsourceが同じことを分けるよう指摘しました。

- [Nakagawa-master review](https://github.com/PostHog/posthog/pull/102550#pullrequestreview-5242012853)

第三者maintainerはsource categoryをgroup keyへ含めるcode / tests / UI story変更を追加し、#102550は`master`へmergeされました。PostHogのdeploy status commentではdev / prod-us / prod-euへのdeploymentも記録されています。

- [merged PR #102550](https://github.com/PostHog/posthog/pull/102550)
- [deploy status](https://github.com/PostHog/posthog/pull/102550#issuecomment-5722917557)

その後、同じmaintainerが別のUI surfaceを扱う#102686でも、同じreasonであってもsource categoryが異なる場合は分ける設計を使いました。current headは第三者reviewer `stamphog` からAPPROVEDを受け、2026-09-18T15:49:22Zにmergeされました。PostHogのdeploy statusはdev、prod-us、prod-euへのdeploymentを記録しています。

- [#102686 external approval](https://github.com/PostHog/posthog/pull/102686#pullrequestreview-5249196997)
- [merged PR #102686](https://github.com/PostHog/posthog/pull/102686)
- [#102686 deploy status](https://github.com/PostHog/posthog/pull/102686#issuecomment-5732760371)

2026-09-27には後続のWeb UI PR #107318でも、#102550で導入されたsource-awareなgrouping keyが保持されたままmergeされ、dev / prod-us / prod-euへのdeploymentが記録されました。#107318に新しいNakagawa側のreviewはなく、receiver側の後続実装で既存の区別が継承された例です。

- [merged PR #107318](https://github.com/PostHog/posthog/pull/107318)
- [#107318 deploy status](https://github.com/PostHog/posthog/pull/107318#issuecomment-5856246124)

**公開記録から確認できること:** 最初のreview → code / tests / UI change → merge → deployment。さらに別PRで同じ設計区別が再利用され、独立approval → merge → dev/prod-us/prod-eu deploymentまで進んだこと。  

---

## 7. TourCRM｜現在の所属状態と、過去時点の履歴を分ける

**対象:** [Alan8893/tourcrm#97](https://github.com/Alan8893/tourcrm/pull/97) → [PR #101](https://github.com/Alan8893/tourcrm/pull/101)  
**現在状態:** follow-up PR #101 merged

attendance履歴では、「今その人がparticipantか」と「そのoccurrence時点でparticipantだったか」は別の条件です。

`Nakagawa-master` のreviewは、現在のmembershipだけで過去のrosterを判定すると、後からmembershipが終了しただけで過去のattendanceが見えなくなったり、訂正できなくなったりする問題を指摘しました。

- [Nakagawa-master review](https://github.com/Alan8893/tourcrm/pull/97#issuecomment-5689122153)
- [owner response](https://github.com/Alan8893/tourcrm/pull/97#issuecomment-5691823125)
- [follow-up PR #101](https://github.com/Alan8893/tourcrm/pull/101)

repository ownerはこの指摘をreal bugとして認め、専用follow-up PRを作成しました。実装commitにもreview feedbackのsourceが明記されています。さらにtest fixtureについて追加reviewが行われ、旧実装で実際にfailする過去日時fixtureへ修正された後、PR #101はmergeされました。

**公開記録から確認できること:** review → ownerによるbug確認 → follow-up PR → code / tests → 追加test修正 → merge。  

---

## 8. Clientverse｜一度の承認と、一度の外部送信を同一視しない

**対象:** [ebyron357/Clientverse-crm#27](https://github.com/ebyron357/Clientverse-crm/pull/27)  
**現在状態:** merged

providerがmessageを受理した後にresponseだけ失われた場合、単純に`failed`として再送可能に戻すと、同じmessageを二重送信する可能性があります。

`Nakagawa-master` のreviewは、approvalがsingle-useであることと、外部side effectが一度だけ起きたことを分ける必要を指摘しました。

- [Nakagawa-master review](https://github.com/ebyron357/Clientverse-crm/pull/27#issuecomment-5690360136)
- [owner response](https://github.com/ebyron357/Clientverse-crm/pull/27#issuecomment-5690677339)
- [merged PR #27](https://github.com/ebyron357/Clientverse-crm/pull/27)

repository ownerはこれをstate machine上のreal defectとして認め、`outcome_unknown`、reconciliation、dispatch idempotency key、response-loss regression testなどを追加しました。

**公開記録から確認できること:** review → ownerによるdefect確認 → state-machine / provider contract / tests変更 → merge。  

---

## 9. Replay｜過去のconsent eventと、現在の利用可否を分ける

**対象:** [aferna6-cell/Replay#67](https://github.com/aferna6-cell/Replay/issues/67)  
**現在状態:** issue上で設計方針の採用を確認 / repository code実装は未確認

`Nakagawa-master` の公開コメントは、historical consentの記録と、現在そのデータを保持・処理・利用してよいかというeligibilityを別に扱う設計を提案しました。

- [Nakagawa-master contribution](https://github.com/aferna6-cell/Replay/issues/67#issuecomment-5689647722)
- [repository owner response](https://github.com/aferna6-cell/Replay/issues/67#issuecomment-5689719035)

repository ownerは起点を明示したうえで、immutable consent event、current eligibility、withdrawal / deletion receipt、downstream gateなどを自分のprotocolとして再記述しています。

**公開記録から確認できること:** comment → ownerによる明示的な受け取りと設計方針への反映。  

---

## 10. Cline｜委任を承認するとき、子agentへ渡る能力範囲を見えるようにする提案

**対象:** [cline/cline#14225](https://github.com/cline/cline/pull/14225)  
**現在状態:** base PR merged / この提案のfollow-up実装は未確認

configured subagentのdelegationでは、一回のapprovalで子agent側の複数tool callが進む設計があります。

`Nakagawa-master` のreviewは、delegation approval時に、実際に子agentへ渡るcapability setを人が理解できるようにするUXを提案しました。

- [Nakagawa-master review](https://github.com/cline/cline/pull/14225#pullrequestreview-5242232355)
- [external author response](https://github.com/cline/cline/pull/14225#issuecomment-5723653394)

external authorは`@Nakagawa-master`を名指しし、現状より良いUXだと応答し、将来のagent config改善へ含める意向を示しました。

base PR #14225自体はmerge済みですが、そのmergeはこの提案の実装を意味しません。

**公開記録から確認できること:** 名前付きreviewと、authorによる肯定的な応答・follow-up意向。  

---


## 11. Local Operator｜実行中agentが自分のapproval gateを弱められないようにする

**対象:** [damianvtran/local-operator#1282](https://github.com/damianvtran/local-operator/issues/1282) → [PR #1291](https://github.com/damianvtran/local-operator/pull/1291) → [release v0.59.10](https://github.com/damianvtran/local-operator/releases/tag/v0.59.10)  
**現在状態:** PR #1291 merged / v0.59.10 released・published（2026-09-19）

issue #1282では、実行中agentが自分を制約しているapproval policyを、同じagentが書ける設定ファイル経由で `ask → auto` に変更できると、人間approvalを自分で解除できてしまうという境界を提示しました。一方で、人間operatorが明示的にapproval modeを変更する経路は残す必要があります。

- [issue #1282](https://github.com/damianvtran/local-operator/issues/1282)
- [third-party PR #1291](https://github.com/damianvtran/local-operator/pull/1291)

第三者authorが開いたPR #1291は本文で明示的に `Closes #1282` と記載し、live approval gateの変更sourceを判定条件へ入れる実装を追加しています。別processからのraw config writeではgateを弱められず、同じprocessの明示的なoperator操作では変更できるpositive controlも含まれています。実際のsecond-process writeを使うregression testや、agent-facing codeからtrusted settings write pathへ抜け道を作らないためのtestsも追加されています。

Nakagawa-masterはcurrent headを元issueのacceptance boundaryに対して再確認し、元のsecurity findingが実装済みであることをreviewで明示しました。

- [closure review](https://github.com/damianvtran/local-operator/pull/1291#pullrequestreview-5253448083)

その後PR #1291はmergeされ、公開release `v0.59.10` に含まれました。release notesは #1291 を明示的に列挙し、変更内容を **“An agent can no longer weaken the approval gate”** と記録しています。repository ownerはPR threadで、publish workflow成功、PyPIでの `0.59.10` 配布、install後の `lop --version` smokeまで記録しています。

- [release v0.59.10](https://github.com/damianvtran/local-operator/releases/tag/v0.59.10)
- [release / publish / installed-smoke record](https://github.com/damianvtran/local-operator/pull/1291#issuecomment-5745312290)

**公開記録から確認できること:** issue → 明示的にそのissueをcloseする第三者PR → code / tests → 複数review/remediation → 元issue側からのclosure確認 → merge（`b1fc1f42`）→ release notesへの収録 → package publication → installed smoke。  

---


### Follow-up: control-plane側でも同じauthority境界が第三者実装へ進んだ

#1291がconfig-file経路を閉じた後、`Nakagawa-master` は別のcontrol-plane境界を [issue #1310](https://github.com/damianvtran/local-operator/issues/1310) として分離しました。論点は、同じOS uidで動くmodel-authored subprocessが、同uidから読めるcontrol credentialだけを使って、自分を制約する `ask → auto` 変更やparked approvalの承認を行えてはならない、というものです。

repository ownerはこのissueを独立に再現し、公開コメントで **“confirmed, real, and being fixed”**、**“it named the right boundary”** と記録しました。さらに、issue本文が想定していた `slash` ではなく実際のsinkは `slash_result` であること、そして `approval_answer(approved=True)` というより強い兄弟経路も同じ問題を持つことを独立に発見しています。

- [owner reproduction / determination](https://github.com/damianvtran/local-operator/issues/1310#issuecomment-5740547291)
- [third-party implementation PR #1324](https://github.com/damianvtran/local-operator/pull/1324)

PR #1324はper-session operator capability、connection-bound proof、共通pre-dispatch guard、negative/positive/tightening controlsを実装し、複数の独立review・QA・design・UX roundを通りました。Nakagawa-masterは原issueの5 acceptance条件を再確認し、元の#1310 boundaryについてorigin-side closureを記録しました。その後PR #1324は2026-09-21にmergeされました（merge commit `dca24232392e`）。

- [origin-side closure review](https://github.com/damianvtran/local-operator/pull/1324#pullrequestreview-5257968951)

さらに同日、release [v0.61.11](https://github.com/damianvtran/local-operator/releases/tag/v0.61.11) に #1324 が明示的に収録されました。release notesはこの変更を、実行中sessionがcontrol plane経由で自分自身のapproval gateを広げられないようにする修正として記録し、merge headでのreview / QA / design / UX各roundとCI greenも記載しています。

**このfollow-upで公開確認できること:** origin issue → third-party independent reproduction → origin diagnosisの修正 → stronger sibling bypassの独立発見 → third-party implementation → multiple independent remediation rounds → origin-side closure → merge → release notes収録。  


### 別receiverへの追随：AI-Newsが読者向け記事と編集ツールを更新

2026-09-27、`Nakagawa-master` は AI-News の下書きPR #111上で、同サイトが先に公開していた `agent-self-authorization-approval-gate-2026` の状態表記が、#1310 / #1324 / v0.61.11 の現在状態に追随していないことを指摘しました。

- [Nakagawa-master follow-up on AI-News #111](https://github.com/022740mix-spec/AI-News/pull/111#issuecomment-5853890886)
- [AI-News receiver response](https://github.com/022740mix-spec/AI-News/pull/111#issuecomment-5854722227)
- [AI-News PR #135](https://github.com/022740mix-spec/AI-News/pull/135)

AI-News側はlocal-operatorのGit履歴、Issue、release notesを自分の側で再確認し、PR #135で記事本文、表、抜粋、primary sourceの状態表記を更新し、v0.61.11を出典へ追加しました。さらに、本文だけ更新して出典欄が古いまま残ることを防ぐため、編集スクリプト `update-article.mjs` に `updatePrimarySources` を追加しています。PR #135は2026-09-27にmergeされました（merge commit `2625b150eb2aa761ab47c475ef76ce33ddfbd3ac`）。

記事は、元の「可逆であることと安全であることは別」「authentication / capability / authority / human approvalを分ける」という整理を維持したまま、二つのLocal Operator経路がどちらも修正・release済みになった事実へ追随しています。

**公開記録から確認できること:** Nakagawa-masterの状態更新follow-up → receiver側の一次記録再確認 → reader-facing本文・表・抜粋・出典更新 → editorial update tool拡張 → merge。  
**境界:** AI-NewsのresponseとPR本文にはClaude Code生成表記があるため、これはreceiver account / publication system側の追随・実装として記録し、独立した人間執筆とは扱いません。また、理論全体の独立採用、prompt-free reuse、読者規模はこの記録だけでは成立しません。

## 12. MemberJunction｜row内容保護の次に残ったrow identity境界を第二work itemへcarry

**対象:** [MemberJunction/MJ#4595](https://github.com/MemberJunction/MJ/pull/4595) → [issue #4610](https://github.com/MemberJunction/MJ/issues/4610)  
**現在状態:** #4595 merged → LTS #4712 merged／v6.1.4収録。残存するrow-key開示を狭めた別の開発者の[#5242](https://github.com/MemberJunction/MJ/pull/5242)は2026-10-14 merged。LTS移植[#5696](https://github.com/MemberJunction/MJ/pull/5696)はOPEN。元の強い行別認可要件[#4610](https://github.com/MemberJunction/MJ/issues/4610)はOPEN

PR #4595は、cache-invalidation broadcastでfull row内容をdefaultでは送らないようにしました。その後の `Nakagawa-master` reviewでは、その修正とは別に、`recordData` を消しても他rowのstable primary keyとmutation timingが見えるという残存metadata境界を分離しました。

- [Nakagawa-master row-identity review](https://github.com/MemberJunction/MJ/pull/4595#pullrequestreview-5253531713)
- [Nakagawa-master 二層分解follow-up](https://github.com/MemberJunction/MJ/pull/4595#issuecomment-5737565146)
- [第三者実装・carry応答](https://github.com/MemberJunction/MJ/pull/4595#issuecomment-5737603820)
- [follow-up issue #4610](https://github.com/MemberJunction/MJ/issues/4610)

PR authorはこの二層分解を明示的に採用し、commit `293b9b40` でentity-level permission filterを実装しました。同時に、row-level disclosureはregressionを弱めて「解決済み」にせず、独立issue #4610へ持ち越しました。#4610本文はframingが主に `@Nakagawa-master` のreview由来であることを明記し、同一entityを読めるがrow visibilityが異なる二人を使う強いacceptance testを維持しています。

さらに#4610では、MemberJunction既存のClassFactory拡張機構へ落とす具体的な実装形を公開し、per-subscriber hot pathをsync / no-I/Oに保つ方向まで具体化しました。

- [#4610 implementation-shape contribution](https://github.com/MemberJunction/MJ/issues/4610#issuecomment-5739586260)

その後、#4595はLTS `lts/6.1` へ [PR #4712](https://github.com/MemberJunction/MJ/pull/4712) としてbackportされました。#4712本文は #4595 のbackportであることを明記し、`recordData` のallowlistに加えて、**deliveryをentity-level read permissionでfilterする**実装もLTSへ運んでいます。これは上記review後に追加された二層のうち、第一層の実装がrelease lineへ持ち越されたことを公開記録から確認できる範囲です。

6.1.3 certificationではこのbackportがsecurityの **cert-blocker** として扱われ、#4712はmerge commit `f0baf68415e0` でLTSへ入りました。その後、正式release [v6.1.4](https://github.com/MemberJunction/MJ/releases/tag/v6.1.4)（draft=false / prerelease=false、2026-09-24 23:53 UTC公開）が #4712 を明示的に収録しています。v6.1.4 release notesも、cache-invalidation eventsが全clientへrow dataを送らず、allowlistとsigned-in userによる再読込へ切り替わったことを記録しています。

**その後の第三者側の新たな実装・検証（2026-10-14）:** [issue #5241](https://github.com/MemberJunction/MJ/issues/5241)で開発側が同じrow-key漏えいの現実問題を具体化し、[PR #5242](https://github.com/MemberJunction/MJ/pull/5242)をマージしました。row-level securityで読める行が限定されるsubscriberには、通知の `PrimaryKeyValues` と `RecordData` を伏せ、全体invalidateによってキャッシュ整合性を保ちます。別の開発者が実際のWebSocketに権限の異なる二人を接続し、[制限付き受信者のkey欠落と権限のある受信者へのkey到達を対照検証](https://github.com/MemberJunction/MJ/pull/5242#issuecomment-6051805014)しました。実装側のテスト・レビューに続くmerge commitは `5aae20c2`。LTS版は[#5696](https://github.com/MemberJunction/MJ/pull/5696)で移植・検査されており、まだマージ待ちです。

**帰属と残る条件:** #4610の開発者が `@Nakagawa-master` の元レビューを出典として明記した事実はそのままです。一方、#5241/#5242の著者がそのレビューを直接読んで実装したという因果までは証明できません。#5242は**row-filtered読者へ安定したレコードkeyを送らない**段階までの実装であり、entity単位の変更発生や `Timestamp` を知らせる通知は残ります。#4610のより強い「同一entity内で行ごとに認可し、許可されない人へmutation timingも漏らさない」契約全体が閉じたとは判定しません。実利用規模・稼働中のLTS移植も未検証です。

**公開記録から確認できること:** review → 第三者code/test変更 → 第三者による明示的source attribution → #4595 merge → 第二work item化 → LTS #4712 merge／v6.1.4収録 → 別の開発者による限定row-key保護 #5242 code/test・独立WebSocket検証・merge。  

---

## 13. Waves Customer Portal｜危険になったestimate CTAを除去しつつ、支払証跡は失わせない

**対象:** [wavespestcontrolfl/waves-customer-portal#4608](https://github.com/wavespestcontrolfl/waves-customer-portal/pull/4608)  
**現在状態:** merged（2026-09-19）

このPRでは、estimate linkをprovider handoff直前に再評価するguardと、支払receiptだけは危険なCTAを除去してreceipt自体を送るrewrite policyが追加されました。

`Nakagawa-master` reviewは、このrewrite側とrefusal guard側でlink認識語彙がずれている点を指摘しました。refusal guardは、別entity用に発行されたshort codeでも、その `target_url` がestimate linkなら認識します。一方、`rewriteWithheldEstimateLinks()` は `entity_type='estimates'` のshort codeしかrewriteしなかったため、同じlinkを「危険と判定できるのに安全変換できず」、結果として支払receipt全体を拒否し得る状態でした。

- [Nakagawa-master review](https://github.com/wavespestcontrolfl/waves-customer-portal/pull/4608#pullrequestreview-5254456120)

そのreview後のcommit `029ae44d53` で、`target_url` 由来short linkをrewriteする経路が追加されました。merge後の実装は、直接estimateに結び付くshort codeと、別用途short codeの `target_url` 内にestimate linkがある場合の両方を解決し、危険なliteral linkだけを除去してreceiptを維持し、rewrite対象estimate idを記録します。PRは最終的に `5cecd7627b70d739d7feaf6f45fd784b5741efc3` としてmergeされました。

**公開記録から確認できること:** review → 指摘したshort-link mismatchに対応するcode/test変更 → merge。  

---

## 14. UpGrade｜UIだけのdelete ruleがbackend authority work itemへcarryされた

**対象:** [CarnegieLearningWeb/UpGrade#3323](https://github.com/CarnegieLearningWeb/UpGrade/pull/3323) → [issue #3326](https://github.com/CarnegieLearningWeb/UpGrade/issues/3326)  
**現在状態:** #3323 は **2026年11月2日に dev へ正式マージ**（[merge b5ce4805](https://github.com/CarnegieLearningWeb/UpGrade/commit/b5ce4805a8edf3685b270fdd3b105a2234681125)）。**別課題 #3326 のサーバー側削除認可修正はOPEN・未完了**。

`Nakagawa-master` reviewは、frontendのdelete permission matrixがbackendではauthorityとして強制されていないことを確認しました。review対象branchでは、UIがDeleteを隠していても、認証済みReaderがsingle/batchの破壊的APIを直接呼べる状態でした。

- [Nakagawa-master review](https://github.com/CarnegieLearningWeb/UpGrade/pull/3323#pullrequestreview-5249193998)
- [第三者author response](https://github.com/CarnegieLearningWeb/UpGrade/pull/3323#issuecomment-5732584639)
- [follow-up issue #3326](https://github.com/CarnegieLearningWeb/UpGrade/issues/3326)
- [#3326 implementation-shape contribution](https://github.com/CarnegieLearningWeb/UpGrade/issues/3326#issuecomment-5740003355)

PR authorは `@Nakagawa-master` を名指しし、delete routeにrole enforcementが存在していなかったことを確認したうえで、single/batch両方へrole matrixとstate ruleを適用するための#3326を新規作成しました。

さらに#3326では、current branchに合わせて、current locked target stateに対してmutation前に一つのshared backend deletion policyを評価し、policy refusalとoperational delete failureを分離する実装形まで具体化しました。

**二つの別々の結果：** #3323は外部開発チーム自身の**バッチ削除機能のマージ**。マスターが指摘した**削除権限のサーバー側強制**は[#3326](https://github.com/CarnegieLearningWeb/UpGrade/issues/3326)に残ります。認可修正のマージ、拒否時にデータが変わらないテスト、正式配布、現実の被害防止は未確認です。機能マージを安全対策の完了として数えません。

**公開記録から確認できること:** review → authorによる確認・再説明 → 境界を保った専用child work item → source-level実装guidance。  

---

## 15. FieldGIS Reference｜過去のPASS記録を、単発のactivation snapshotへ束ねる

**対象:** [lundus88/fieldgis-reference#273](https://github.com/lundus88/fieldgis-reference/issues/273) → [PR #288](https://github.com/lundus88/fieldgis-reference/pull/288) → [PR #289](https://github.com/lundus88/fieldgis-reference/pull/289) → [PR #290](https://github.com/lundus88/fieldgis-reference/pull/290) → [PR #291](https://github.com/lundus88/fieldgis-reference/pull/291)  
**現在状態:** #288 / #289 / #290 / #291 merged（2026-09-20確認）

`Nakagawa-master` の公開コメントは、過去にPASSした証拠が存在することと、現在その商用システムをactivateしてよいことを分けました。具体的には、exact artifact、review証拠、事業・licence証拠、Preview identity、provider/configuration fingerprint、policy version、decision time、失効・再検証条件を一つのactivation snapshotへ束ねる形を提案しています。

- [Nakagawa-master contribution](https://github.com/lundus88/fieldgis-reference/issues/273#issuecomment-5737805962)

その後、第三者PR #288はsingle-useの `LDS_ACTIVATION_SNAPSHOT.json`、fail-closed validator、専用CIを追加しました。PR本文には **“Evidence existence is not activation authority”** と明記され、materialな入力変更があればsnapshotを無効化し、launchをHOLDへ戻すルールが実装されています。

- [PR #288](https://github.com/lundus88/fieldgis-reference/pull/288)
- [独立review approval](https://github.com/lundus88/fieldgis-reference/pull/288#pullrequestreview-5254772097)
- [merge commit `f0aeaf7c`](https://github.com/lundus88/fieldgis-reference/commit/f0aeaf7c381488d5a38f21753d2043cf11f235ae)

後続PR #289は同じactivation-snapshotモデルをdomain/email readinessへ拡張し、#290はemail-provider selectionを同じHOLD/authority modelの下へ追加してmergeされました。さらに#291は、subscription完了の証拠を追加しつつ、DNS、mailbox ownership、Production、public launchを別gateとしてHOLDのまま維持しました。#291は第三者reviewer `rnairing123` のAPPROVEを受けた後、2026-09-19T23:15:06Zにmergeされました。つまり公開記録上、snapshotによるcurrent-authority区分は単発PRだけで終わらず、有料契約という実際の商用証拠が追加された段階まで、複数の運用subcontextで継続して使われています。

- [PR #289](https://github.com/lundus88/fieldgis-reference/pull/289)
- [PR #290](https://github.com/lundus88/fieldgis-reference/pull/290)
- [PR #291](https://github.com/lundus88/fieldgis-reference/pull/291)
- [#291 independent approval](https://github.com/lundus88/fieldgis-reference/pull/291#pullrequestreview-5258253534)
- [#291 merge commit `5772de11`](https://github.com/lundus88/fieldgis-reference/commit/5772de11e7b7262b0272deb7881274cff55438be)

ただし、#289 merge後のcurrent `main` を再確認すると、その拡張時に削除された既存fail-closed検証（stale-state rejection、ordered activation sequence、preview visual/workflow QA validation）はまだ復元されていません。mergeやモデル継承の事実と、それらのreview指摘が実装済みかどうかは分けて扱います。

- [fail-closed検証の復元を求めたreview](https://github.com/lundus88/fieldgis-reference/pull/289#pullrequestreview-5254935377)
- [merge後のcurrent mainに残る3 regressionを示したfollow-up](https://github.com/lundus88/fieldgis-reference/issues/289#issuecomment-5740198762)

**公開記録で確認できること:** 公開コメント → 第三者governance実装 → 独立review approval → merge → 同じcurrent-authority modelのdomain/email readiness・provider selection・有料subscription evidenceへのprompt-freeな継続利用 → #291でも独立review approval → merge。  
**この記録だけでは確認できないこと:** 唯一の原因であること、本番launch、顧客規模の効果、別personによる独立reuse、業界全体での再利用、理論体系全体への支持。

---

## 16. LlamaIndex｜cache hitで過去node identityを現在runへ持ち込まないためのcontract decision

**対象:** [run-llama/llama_index#23003](https://github.com/run-llama/llama_index/pull/23003) → [issue #23083](https://github.com/run-llama/llama_index/issues/23083)  
**現在状態:** PR #23003 open、issue #23083 open / maintainer contract decision pending

PR #23003は、ingestion cache keyで異なるdocumentの同一contentが衝突し、別documentの `ref_doc_id` を返し得る問題を修正するfocused PRです。

`Nakagawa-master` のreviewは、その修正後にもgeneric transformation cacheでは別の境界が残ることを指摘しました。SOURCE relationshipを持つintermediate nodeではcurrent chunk `id_` をkeyから外す一方、cacheはtransform済み `BaseNode` 全体を返すため、同じsource/contentでcurrent chunk identityだけが変わると、以前のrunのidentityを含むoutputが再利用され得ます。

- [Nakagawa-master review](https://github.com/run-llama/llama_index/pull/23003#pullrequestreview-5219816814)
- [third-party author response](https://github.com/run-llama/llama_index/pull/23003#issuecomment-5694376083)
- [dedicated follow-up issue #23083](https://github.com/run-llama/llama_index/issues/23083)

PR authorは、残るcollisionを自分の言葉で確認し、generic cache semanticsはこのfocused PR内で一方的に決めるべきではないとして、maintainer-level contract decisionへ分離することに同意しました。その後、専用issue #23083で、

```text
full-node transformation cache
vs
content-stable payload reuse
```

という二つのcoherent contractと、regenerated chunk idを使うacceptance regressionが独立したwork itemとして保持されています。

**公開記録から確認できること:** review → third-party authorによる残存問題の明示的確認・再説明 → maintainer-level専用work item化。  

## 17. Publications｜可逆性とauthority増加を別軸として第三者本文へ実装し、別文書へ再利用

**対象:** [kishibashi3/publications#52](https://github.com/kishibashi3/publications/pull/52) → [PR #57](https://github.com/kishibashi3/publications/pull/57) → [PR #58](https://github.com/kishibashi3/publications/pull/58)  
**現在状態:** #57 merged / GitHub Pages反映確認済み、#58 merged / 同一著者の別文書へ再利用、#71 2026-10-31正式merged / D8を後続体系でも保持。第5章の後日補足 #103 も2026-10-12正式merged

PR #52で `Nakagawa-master` のreviewは、操作を元に戻せるかどうかと、その操作が主体自身の将来の行動可能範囲を広げるかどうかを分離しました。

```text
reversible
!=
authority-neutral
```

そのreviewは、制約対象の主体自身を制約解除のauthority sourceにしないこと、looseningとtighteningを非対称に扱うことを提案しました。

- [Nakagawa-master review on #52](https://github.com/kishibashi3/publications/pull/52#pullrequestreview-5258131687)
- [third-party author restatement](https://github.com/kishibashi3/publications/pull/52#issuecomment-5746627251)

receiverはこの指摘を独立した設計軸として再説明し、専用PR #57を起票しました。PR本文は起点を **PR #52 の @Nakagawa-master review** と明記し、第6条件「自己権限の固定 ― 制約される側が制約を緩められない」を本文・CHANGELOG・実務チェックへ実装しました。

- [PR #57](https://github.com/kishibashi3/publications/pull/57)
- [merge commit `4d32ec58`](https://github.com/kishibashi3/publications/commit/4d32ec58d5cbf1c904c432552e114c144186c064)
- [GitHub Pages deployment](https://github.com/kishibashi3/publications/actions/runs/35506196582)
- [merged reader-facing chapter](https://github.com/kishibashi3/publications/blob/main/docs/ai/agent-design/chapter-05.ja.md)

さらにPR #58では、receiver側reviewerが#57でmergeされた条件と別の規範文書のD4/D7が衝突することを見つけ、D8「自己権限の固定」を別文書へ追加するよう提案しました。writerが採用し、再reviewでLGTMとなった後、#58もmergeされました。

- [#58 reviewer carry into D8](https://github.com/kishibashi3/publications/pull/58#issuecomment-5749116909)
- [D8 implementation commit](https://github.com/kishibashi3/publications/commit/e524c71d9f01045f4c8dac60a8ee8bb45a3198c4)
- [#58 re-review](https://github.com/kishibashi3/publications/pull/58#issuecomment-5749456249)
- [#58 merge commit `36e4c5df`](https://github.com/kishibashi3/publications/commit/36e4c5df963e2b3645c7591d8cb933c4f36e48e0)

その後、同じ独立著者は体系再編PR #71を2026年10月31日に正式マージし、D8「自己権限の固定」を後続の設計原則にも残しました。第5章の公開説明についても、PR #103を2026年10月12日にマージ。元の執筆日（2026-09-20）には未解決だったLocal Operator #1310が、その後、報告者とは別の開発者のPR #1324で実装・v0.61.11へ収録された事実を、当時の記述を消さずに追記しました。本文には @Nakagawa-master への明示的な出所リンクが残っています。第三者著者の採用・統合・文章上の帰属という実績であり、読者規模や実利用者による独立採用人数まで示すものではありません。

- [PR #71｜後続の体系再編](https://github.com/kishibashi3/publications/pull/71)
- [PR #71 の独立著者による正式マージ](https://github.com/kishibashi3/publications/commit/14c67e349d5b1c7a5c0907efed6fda4cc186b9be)
- [PR #103｜第5章で元の出所と後日の実装・配布を分けて追記](https://github.com/kishibashi3/publications/pull/103)

**AI向けスキルへ反映（2026-10-31に追加確認）:** 同じ外部著者は[#81](https://github.com/kishibashi3/publications/issues/81)で、「承認モード」「allowlist」「credential」とだけ聞かれたAIが第5章の条件6を見落とす問題を扱い、[PR #125を自らマージ](https://github.com/kishibashi3/publications/pull/125)しました。独立管理の[Claude Code `agent-design` スキル](https://github.com/kishibashi3/publications/blob/main/plugins/thinking-shelf/skills/agent-design/SKILL.md)に、これらの起動語→第5章をReadする章マッピングと、「制約される主体に自己権限の緩和を自己承認させない」という設計原則が実装されました。[実際のmerge commit](https://github.com/kishibashi3/publications/commit/f502a469ced9a406b39c71ff6e5504d470ef5d6a)。これは同じreceiver内での**読者向け本文から任意導入AIスキルの検索・判断入口への発展**です。作者の[PR review](https://github.com/kishibashi3/publications/pull/125#issuecomment-6519048300)自身が、4つの実際の質問でスキルが起動・適切に章を選ぶE2E試験は未実施と明示しています。別のAI利用者への配布、実際のAI回答、canonical Nakagawa Parentの直接閲覧・独立引用は未確認です。

**公開記録から確認できること:** origin-preserved review → third-party restatement → 専用reader-facing本文実装 → merge / Pages反映 → 同じreceiver内の別文書で整合条件として再利用 → merge → 後続の体系再編も実際にmerge → 第5章の第三者著者による実装・リリース日付の追記もmerge。  

---

## 18. PostHog｜反復agentの「要約承認」と、実際に繰り返し実行されるinstructionsを分ける

**起点レビュー対象:** [PostHog/posthog#101991](https://github.com/PostHog/posthog/pull/101991)  
**現行実装surface:** [PostHog/posthog#106435](https://github.com/PostHog/posthog/pull/106435)  
**現在状態:** #101991 は2026-09-25に stack 分割のため closed / unmerged。reviewed-instructions UI は replacement stack の #106435（open draft）へ継承

このPRでは、会話から「毎週実行するscout」などの反復agentを作成できます。初期実装では、card上に名前・短い説明・cadence・送信先は表示される一方、実際に毎回実行されるmodel-authored `scout.body` は人間に表示・編集されないままcreate payloadへ入っていました。

`Nakagawa-master` のreviewは、次の境界を提示しました。

```text
approval of a summary
!=
approval of hidden recurring instructions
```

- [Nakagawa-master review](https://github.com/PostHog/posthog/pull/101991#pullrequestreview-5235367516)

その後、第三者authorのcommit `244ff417` は、scheduled agentが「user never saw」instructionsから作られていたことをcommit本文で明示し、card上に実際のinstructionsを表示・編集できるfieldを追加しました。create時には、draftされた隠れたbodyではなく、人間が確認・編集した `scoutBody` を送るよう変更され、regression testも追加されています。

- [implementation commit `244ff417`](https://github.com/PostHog/posthog/commit/244ff417b3b5228779a8b904035a881bc05cdff5)
- [original PR split notice](https://github.com/PostHog/posthog/pull/101991#issuecomment-5826739764)
- [replacement stack layer #106435](https://github.com/PostHog/posthog/pull/106435)

このcommit本文も `Nakagawa-master` reviewを唯一原因として明示していません。そのため、確認できる範囲は「review後に、指摘された同じ承認境界へ対応する第三者実装が入った」までです。

**公開記録から確認できること:** review → 第三者code / UI / test変更。人間が見るinstructionsと、実際に反復実行へ渡すinstructionsが同じreviewed valueへbindされるようになったこと。さらに、authorが #101991 を8層stackへ分割した後も、#106435 の公開本文に「drafted instructions を editable field で表示し、userが実際にscoutが実行する内容を承認する」仕様が明記されており、具体的な変更は現行stackへ継承されている。  

---

## 19. DAIR Prompt Engineering Guide｜「content classification」と「action authority」を分離する

**対象:** [dair-ai/Prompt-Engineering-Guide#757](https://github.com/dair-ai/Prompt-Engineering-Guide/pull/757)  
**現在状態:** open / unmerged、第三者author実装commitあり

このPRは、投稿やコメントを分類し、その分類から「comment / react / skip」などの下流actionを選ぶreader-facing teaching pageを追加するものです。

`Nakagawa-master` のreviewは二つの境界を指摘しました。

```text
untrusted content
!=
instructions the classifier should obey

content classification
!=
current authorization to perform the downstream action
```

- [Nakagawa-master review](https://github.com/dair-ai/Prompt-Engineering-Guide/pull/757#pullrequestreview-5280350258)

第三者authorは公開thread上で両方の指摘を認め、follow-up commit `4a5334a` をpushしました。さらにcommit message自体が **“Two hardenings from @Nakagawa-master's review on #757.”** と起点を明示しています。

- [third-party author response](https://github.com/dair-ai/Prompt-Engineering-Guide/pull/757#issuecomment-5783121174)
- [implementation commit `4a5334ab`](https://github.com/dair-ai/Prompt-Engineering-Guide/commit/4a5334ab0ea82e97c122d53a78a6162d8e56e6b9)

commitは、interpolated fieldsをuntrusted dataとして区切る変更と、classificationからaction authorityを分離するsecond-stage gate / regression caseを追加しています。

この事例では、**受け手自身のcommitが、具体的な二つの修正を `@Nakagawa-master` のレビューに明示的に結び付けています。** 問題の発見から教育用コードとテストの変更へ進んだ経緯を、第三者の記録で確かめられます。

**公開記録から確認できること:** review → third-party authorの明示的同意・再説明 → `@Nakagawa-master` reviewを起点として明記したimplementation commit → reader-facing teaching artifactの具体的変更。  

---

## 20. TourCRM｜現在の参加資格で過去の出席事実を書き換えない

**対象:** [Alan8893/tourcrm#97](https://github.com/Alan8893/tourcrm/pull/97) → [PR #101](https://github.com/Alan8893/tourcrm/pull/101)  
**現在状態:** #97 merged / #101 merged

PR #97では、終了済みoccurrenceのAttendance row自体は残る一方、read / correction経路が「現在もparticipantか」を見るため、参加終了後に過去の出席記録が一覧・集計から消え、historical correctionもできなくなる境界が残っていました。

`Nakagawa-master` のcommentは、

```text
current roster
!=
historical occurrence roster
```

を明示し、終了後のcurrent membershipではなく、そのoccurrenceが起きた時間窓におけるparticipationで過去のroster / denominator / correction authorityを判定するよう提案しました。

- [Nakagawa-master comment on #97](https://github.com/Alan8893/tourcrm/pull/97#issuecomment-5689122153)

receiver側のcommit `b6da0eb8` は `has_participation()` と `list_attendance()` を `now()` 基準からoccurrence自身の `[starts_at, ends_at)` window基準へ変更し、commit messageで **“Addresses PR #97 review feedback (Nakagawa-master).”** と明記しています。

- [implementation commit `b6da0eb8`](https://github.com/Alan8893/tourcrm/commit/b6da0eb880d474c7e8322f2b2da8bef02a64e1f6)

その後のPR #101では、この修正を証明するため追加されたregression自体がfuture fixtureとreal wall clockの関係次第で旧実装でも通り得ることを `Nakagawa-master` が指摘しました。

- [Nakagawa-master regression-evidence comment on #101](https://github.com/Alan8893/tourcrm/pull/101#issuecomment-5691884921)

receiverは `_PAST_START` を導入してold `now()` predicateとoccurrence-overlap predicateが常に逆の結果になるようにし、旧実装へ一時的に戻した場合に3本のregressionがすべて失敗することまで確認しました。commit `568c8fec` も **“Addresses PR #101 review feedback (Nakagawa-master).”** と明記しています。

- [test-evidence commit `568c8fec`](https://github.com/Alan8893/tourcrm/commit/568c8fecbbcb56297deb385ea34c8bb61a2839e5)
- [Nakagawa-master re-review confirming the wall-clock weakness is resolved](https://github.com/Alan8893/tourcrm/pull/101#pullrequestreview-5219832326)

両PRはmerge済みです。このcaseでは、具体的な実装修正と、その修正を証明するregressionの強化の両方について、receiver側commitが `Nakagawa-master` review feedbackを明示しています。

**公開記録から確認できること:** historical-state boundaryの指摘 → receiverが実装変更をreview feedback由来として明記 → regression evidenceの弱点を追加指摘 → receiverがtest設計を修正し同じくreview feedback由来と明記 → merge。  

---

## 21. MemberJunction｜export aliasの存在を「外部から触れない宣言」と誤認しない

**対象:** [MemberJunction/MJ#4487](https://github.com/MemberJunction/MJ/pull/4487)  
**現在状態:** merged（2026-09-24）

PR #4487は、大規模なTypeScript naming-conventions gateを導入し、外部consumerから安全にrenameできるmemberを自動判定・修正する変更です。

`Nakagawa-master` のreviewは、named re-exportでaliasだけをpublic-symbol setへ記録すると、宣言元のtype名が「非公開」と誤判定され得ることを指摘しました。

```ts
export { ChatParams as PublicChatParams } from "./shape.js"
```

この場合、外部consumerは `PublicChatParams` 経由で `ChatParams` のmemberを利用できます。しかしfinding側が宣言名 `ChatParams` を持つ一方、collector側がalias `PublicChatParams` しか保持しなければ、そのmemberをsafe-to-renameな `error` と誤分類し、runtime stubを作れないinterface memberを破壊し得ます。

- [Nakagawa-master review](https://github.com/MemberJunction/MJ/pull/4487#issuecomment-5219601735)

別の第三者reviewerは後にこのfindingを独立して再確認し、**“The aliased re-export hole Nakagawa-master reported on 2026-09-16 is still open.”** と明記しました。

- [independent reviewer confirmation](https://github.com/MemberJunction/MJ/pull/4487#issuecomment-5241419422)

receiver commit `dfd4588d` は、export aliasとsource declaration nameの両方をpublic-symbol setへ記録するよう修正し、alias経由で公開されたdata shapeは `warn` のまま、同じfileにあるがre-exportされていないsibling typeは `error` のままであることをregression testで固定しました。commit message自体が **“Reported by Nakagawa-master on 2026-09-16.”** とsource relationを明示しています。

- [implementation commit `dfd4588d`](https://github.com/MemberJunction/MJ/commit/dfd4588d798b68b982f2554295a0d4d3afb005c2)
- [Nakagawa-master focused re-check](https://github.com/MemberJunction/MJ/pull/4487#issuecomment-5252973190)

後続reviewでもこのfindingの修正が確認され、PR #4487は2026-09-24にmergeされました。

**公開記録から確認できること:** Nakagawa review → 別第三者reviewerによる同じholeの独立再確認 → receiver commitが `Reported by Nakagawa-master` と明示してcode/testを修正 → focused re-check → 後続reviewで修正確認 → merge。  

---

---

## 22. Qwen Code｜有料Batch APIの承認境界

**対象:** [QwenLM/qwen-code#12492](https://github.com/QwenLM/qwen-code/pull/12492)  
**現在状態:** PR merged / Qwen Code v0.24.6 released（2026-09-26 JST）/ receiver自身の実Batch運用を #12825 で確認 / merge commit `c3a4058a0c72`

[Nakagawa-masterの公開コメント](https://github.com/QwenLM/qwen-code/pull/12492#issuecomment-5817569552)は、`qwen batch run` の承認と、実際に課金される具体的batch snapshotの承認を分ける境界を提示しました。exact item set、frozen settings、cost estimateをcanonical digestへ束ね、承認後に内容が変わればold approvalを無効にする案です。

第三者developer `yiliang114` は提案を出所付きで採用し、commit `3d06e1ad8e` にpreview、snapshot digest、実行直前の再照合と回帰テストを実装しました。これは元の提案をやや軽い形で採用したと本人が説明しています。

- [third-party response](https://github.com/QwenLM/qwen-code/pull/12492#issuecomment-5817836928)
- [adoption response](https://github.com/QwenLM/qwen-code/pull/12492#issuecomment-5818159716)
- [implementation commit `3d06e1ad8e`](https://github.com/QwenLM/qwen-code/commit/3d06e1ad8e749c647a2eb5d447b867fc50955a13)
- [maintainer verification at head `206a444b`](https://github.com/QwenLM/qwen-code/pull/12492#issuecomment-5836312195)
- [merge commit](https://github.com/QwenLM/qwen-code/commit/c3a4058a0c7207de7b421e9da0622a9ec890dbad)
- [Qwen Code v0.24.6 release](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.6)

著者は保守担当がmerge前に求めた3点をcommit `56f06075b3` で修正し、追加の2点も `206a444b30` で対処しました。現headのQwen Code CI（run 43130）とTUI parity（run 3993）は成功。保守担当はhead `206a444b` をmerge可能と判断し、PRは2026-09-26 JSTにmerge、同日v0.24.6としてreleaseされました。非ブロッカーのfollow-upは [#12707](https://github.com/QwenLM/qwen-code/issues/12707) に残っています。

release後、同じreceiver/collaborator `yiliang114` は [issue #12825](https://github.com/QwenLM/qwen-code/issues/12825) で、v0.24.6 の `/batch-api` executorを実際にDashScope Batchへ使い、9本の公開Markdown文書を処理した運用記録を公開しています。dry-run → `--expect` → `collect --wait` の実行形、具体的なbatch job id、出力欠落の再現比較まで記録されています。これは**release後のreceiver実運用**を確認する証拠ですが、独立した外部ユーザーの採用や利用者規模を示すものではありません。

**公開記録から確認できること:** 出所付きの第三者採用、提案された承認境界の実装、PR mergeとrelease、そして同じreceiverによるv0.24.6の実Batch運用。先行headでの実課金利用もPR記録にあります。  

### 後続の自発的Origin再参照（2026-09-28確認）

同じreceiver `yiliang114` が後続の別PR [#12895](https://github.com/QwenLM/qwen-code/pull/12895) を起票し、その本文で **“Nakagawa-master pointed out that this breaks the meaning of maxCostUsd, not just its wording.”** と明示的に再言及しています。2026-09-28の確認時点で、Nakagawa-masterはPR #12895へ新たなcomment/reviewを投稿していません。

PR #12895は、この再言及を説明だけで終わらせず、`maxCostUsd` をforecastではなくrequest caps上のworst-caseへ結び、unbounded thinking時の送信拒否、thinking budgetの算入、docs更新、低forecast／高capを拒否する回帰テストと低capを許可する対照テストを追加しています。

PR #12895は2026-09-28T10:01:56Zにmergeされ、その後 [Qwen Code v0.24.7](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7) が2026-09-29T14:02:21Zにstable releaseされました。v0.24.7 tagは #12895 のmerge commit `7e50eee804dbf864db97a8d18793ed45aef698d5` から49 commits ahead / 0 behindで、release notesからPR #12895へ辿れます。明示的なNakagawa-master再参照は受信側プロジェクトの PR本文にあり、binary自体へ人物名が埋め込まれているとは主張しません。

**この後続から確認できること:** 元のreceiverが別thread・別PRでNakagawa-masterを自発的に再参照し、境界を新しいcode/docs/testsへ運び、merge後にstable v0.24.7へ到達したこと。これはNakagawa-masterへの明示的な再参照が受信側プロジェクトの stable distributionへ進んだ具体例です。  


---


## 23. AI-News｜URL本数と独立した証拠root数を分ける編集規則を明示採用

**対象:** [022740mix-spec/AI-News#124](https://github.com/022740mix-spec/AI-News/issues/124) → [PR #131](https://github.com/022740mix-spec/AI-News/pull/131)  
**現在状態:** receiverが明示採用 / CLAUDE.mdへ実装 / PR #131 merged（2026-09-25）/ 複数の後続reader-facing publication cycleで継続利用を確認（2026-10-01 JST時点）

Issue #124で `Nakagawa-master` は、AIニュースの検証で「URLが複数あること」と「独立した証拠rootが複数あること」を分離するよう提案しました。一次資料、独立観測、派生・転載、不明を分け、`url_count` と `evidence_root_count` を同一視しない境界です。

- [origin issue #124](https://github.com/022740mix-spec/AI-News/issues/124)

repository ownerはその後、**「採用します」** と明示し、この変更がIssue #124を受けたものだと区別しました。既存L2/L3では「その出典に情報があるか」は見ていた一方、出典同士の独立性は見ていなかったこと、過去記事を点検すると「複数媒体の報道が一致」を根拠にした記事が10本あったことも説明しています。

- [receiver adoption / rationale](https://github.com/022740mix-spec/AI-News/issues/124#issuecomment-5823549498)

PR #131は `CLAUDE.md` の継続的な編集・検証手順へこの区別を実装し、2026-09-25にmergeされました。分類語彙は可能な範囲でW3C PROV-Oへ寄せ、通信社配信、規制当局への届出、事故直後の報道など、運用で迷いやすいケースも追加されています。diffは **「数えるのは URL ではなく、独立した根」** を規則として明文化し、主要主張ごとの根の内訳をdraft PR本文へ記録する運用まで定義しています。

- [implementation draft PR #131](https://github.com/022740mix-spec/AI-News/pull/131)

merge後の通常の記事作成でも、この区分は反復利用されています。たとえばOpenAI / Medicare、ChatGPT `__obi`、Anthropic IPO、Flock監視網の記事commitでは、独立観測の数や一次資料・派生情報の区別が本文へ明示されています。

- [OpenAI / Medicare記事](https://github.com/022740mix-spec/AI-News/commit/3ca66f831bc38340b04355cb17d0ee161a8e14ab)
- [ChatGPT `__obi`記事](https://github.com/022740mix-spec/AI-News/commit/58772106cb84418765d9ebc04a3bbe9a09653b9f)
- [Anthropic IPO記事](https://github.com/022740mix-spec/AI-News/commit/f236ac87c3959465e54cbecd7ebedbc07cbd7f37)
- [Flock監視網記事](https://github.com/022740mix-spec/AI-News/commit/e5e23538217fe2f744b6d249598eddde246e2616)

さらに2026-10-01 JSTの新しいpublication cycleでも同じ境界がreceiver側で再利用されています。

- [PR #152](https://github.com/022740mix-spec/AI-News/pull/152) は、公式一次資料1rootと、同じrootに依存する複数の二次報道を分け、公式changelogで確認できない `2.1.277以降` というversion claimを本文の事実から外しました。
- [PR #153](https://github.com/022740mix-spec/AI-News/pull/153) は、主要claimごとに一次資料・独立観測・派生/転載のroot内訳を明示し、独立第三者検証が未確認であることを本文に残しました。またGoogle自身のbenchmark値と独立再現を分け、版・条件が揃わない値を既存model comparisonへ無理に追加していません。
- 両PRは2026-09-30T23:49Z / 23:51Zにmergeされ、main article data、feed、sitemapへ入っています。

これは、元issueへの一度きりの同意ではなく、**receiverが自分の後続公開工程で同じruleを反復使用している**ことを示します。各後続記事そのものにNakagawa Master名の再言及があるわけではないため、Nakagawa Masterへの新たな自発的な再言及は確認できません。

**公開記録から確認できること:** origin-preserved提案 → receiverによる明示的採用と採用理由の説明 → 同じreceiverの継続編集規則 `CLAUDE.md` への具体的実装 → merge。PR本文も **「Issue #124 の指摘で気づいた」** とsource relationを明示しています。  


---

## 24. LlamaIndex｜line overlapの前進条件とdefault有効化を第三者実装へ反映

**対象:** [run-llama/llama_index#23027](https://github.com/run-llama/llama_index/issues/23027) → [PR #23029](https://github.com/run-llama/llama_index/pull/23029)  
**現在状態:** third-party code / tests / docs変更あり、PR open / unmerged、repository CI greenは未確認

Issue #23027で `Nakagawa-master` は、CodeSplitterのline overlapについて次の境界を明示しました。

- `0 <= chunk_lines_overlap < chunk_lines` をconstructorで拒否条件として固定する
- `chunk_lines` はoverlapを含む最終出力chunkの上限として扱う
- 歴史的に効いていなかったdefault `chunk_lines=40` を有効化するなら、chunk境界・node id・embedding・persisted indexが変わり得るためmigration/re-index影響を明示する

issue reporterはこれらを **“These are the right boundaries to pin down.”** と明示的に支持しました。

- [issue discussion](https://github.com/run-llama/llama_index/issues/23027)

その後PR #23029で `Nakagawa-master` は、候補実装がまだ `overlap >= chunk_lines` を拒否していないこと、default有効化がmigration上のobservable behaviorであることを具体的に指摘しました。

- [Nakagawa-master PR comment](https://github.com/run-llama/llama_index/pull/23029#issuecomment-5652061794)

PR authorは公開返信で **“Addressed the outstanding points”** と述べ、commit `ac76ed346` と `ea92fff99` をpushしたと明記しました。

- [author response](https://github.com/run-llama/llama_index/pull/23029#issuecomment-5683015010)
- [implementation commit `ac76ed346`](https://github.com/run-llama/llama_index/commit/ac76ed3462de21e85405abbbf3362299852aabcd)
- [documentation commit `ea92fff99`](https://github.com/run-llama/llama_index/commit/ea92fff99dba3b990dff4a0cb28e5ce1ba712651)

実装はcross-field validation、equality/greater-than negative tests、overlap込みline cap、CRLFを含むsource separator保持、default line-limitの回帰テストを追加しました。docsはdefault有効化によりchunk boundariesが変わり得ることと、index整合のためindexed nodes / embeddingsの再生成が必要になり得ることを明記しています。

その後 `Nakagawa-master` はupdated headを再確認し、先のreview scopeについてremaining blockerなしと記録しました。ただしrepository CIは `action_required` のままで、author報告のlocal test/pre-commitをCI greenとして扱っていません。

- [focused re-check](https://github.com/run-llama/llama_index/pull/23029#issuecomment-5683971610)

**公開記録から確認できること:** public boundary proposal / review → reporterの明示的同意 → third-party authorがNakagawaの指摘後にoutstanding pointsをaddressしたと明示 → code / tests / docs変更 → focused re-check。  


---

## 25. Codex Autonomy Runner｜失敗しただけでは「境界を試した証拠」にならない

**対象:** [Innlab-idi/codex-autonomy-runner#59](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59)  
**現在状態:** receiverが段階別evidenceの不変条件を明示採用 → durable contractとContainmentGate検証 → worker/transport/check executorマージ → **2回の実ワーカー試行はいずれも公開前に停止** → 01B・01C修正マージ、**01C後の実隔離検査は未実施／未確認**

`Nakagawa-master` の公開コメントは、sandbox / authority-boundary probeについて、

```text
transport/helper invocation succeeded
!=
controlled child operation began
!=
target boundary was exercised
!=
boundary passed
```

を分離し、**失敗した操作を「狙った境界が実際に試された証拠」へ昇格させない**ことを提案しました。

- [Nakagawa-master comment](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-5775879719)

receiver `Innlab-idi` は、この区別を **“a useful general invariant”** と明示し、今後のprobeとWorkerExecutorでも保持すると述べました。また、Nakagawa-masterのcommentがより広いreviewを促したことも明記しています。

- [receiver restatement / preservation intent](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-5821543543)

その後、Nakagawa-masterは `authority_designated` を含め、各段階を後段の成功・失敗から逆算せず、各段階自身の正の証拠で支える形へ拡張しました。receiverはこの方向を受け、最初の完全なE1–E9実行後にdurable evidence contractへ固定すると回答しました。

- [adjacent prior-work / stage-separation response](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-5834071297)
- [receiver durable-contract commitment](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-5871384250)

実際にreceiverは、次の段階を個別の正の証拠へ結びつけるcontractをmaterializeしました。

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

ここから先は、単なるgovernance文書ではなく実装と実行へ進みました。

- [PR #62](https://github.com/Innlab-idi/codex-autonomy-runner/pull/62) — offline WorkerExecutor adapter。merge commit `d8aa78006a3c0ba6c3da8f4a0177cf0a15287f2a`
- [PR #63](https://github.com/Innlab-idi/codex-autonomy-runner/pull/63) — live Codex worker transport。merge commit `5923a4461f1e2bcfa8d945f3ddf6acd9d27e8ad7`
- [PR #64](https://github.com/Innlab-idi/codex-autonomy-runner/pull/64) — contained CheckExecutor。merge commit `6a4d5dcd9de63c9d52ae0211fc01afdc308bee96`

さらに、human ownerが**一度だけ**許可したreal pilot workerが実際に実行されました。worker process自体はreliably完了し、RUNTIME-03のpublication checkまで到達しましたが、そのcheckがnonzeroになったため、systemはRUNTIME-04のstaging / commit / push / PRへ進まずfail-closedしました。remote branch作成やpublication mutationは行われていません。

- [first one-shot real worker result](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-6013365402)

その後のread-only診断では、workerが作ったcontent自体はcleanで、通常環境では同じ `git diff --check` が0を返すことが確認されました。receiverは、contained CheckExecutorがGit metadataをread-onlyにしたまま、Gitのoptional index refresh/writeを抑止する `GIT_OPTIONAL_LOCKS=0` を固定していなかった点を、今回のfalse nonzeroと整合するbounded defectとして特定しています。

- [post-worker diagnosis](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-6013640426)
- [human-owner authorization for CHECK-EXECUTOR-01B-RUNNER](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-6013944031)
- [bounded materialization contract](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-6013945634)

01B修正は [PR #65](https://github.com/Innlab-idi/codex-autonomy-runner/pull/65) として実装・マージされました。ただし、実行と公開を自動承認するものではありません。その後、**人間が新たに許可した2回目のreal worker**が実行され、対象ファイルとfocused checkは通過しましたが、隔離環境内で行う公開用Git検査が終了コード129となったため、**ステージング・push・PR公開は拒否**されました。2回目の実行権限も消費済みです。

- [2回目の実worker結果と公開拒否](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-6046729053)
- [隔離環境のGit trust bridgeの受け手側診断](https://github.com/Innlab-idi/codex-autonomy-runner/issues/59#issuecomment-6046865408)

受け手はその後、[別途人間が承認した01C作業](https://github.com/Innlab-idi/codex-autonomy-runner/issues/67)を開始しました。WindowsのCodex隔離環境がGit実行のために付けた `safe.directory` 設定を、内側の環境scrubberが消していたためです。修正はHOSTの環境変数を丸ごと信頼せず、**検証済みの当該repositoryに必要なGit trust設定だけをrunner側で再構成**し、不要な設定を拒否し、optional Git locking禁止を維持します。[PR #68](https://github.com/Innlab-idi/codex-autonomy-runner/pull/68) は**2026-10-08にマージ**されました。受け手の報告ではfocused 21テスト、全体329テストが成功し、1テストはスキップされています。これらは受け手側のテスト報告であり、この公開ページ自身が再実行したものではありません。

**読者にとって大切な結論：** AIワーカーが動き、内容も正しく見えても、公開してよい証拠がそろったとは限りません。今回、2回の実行はいずれも公開前に止まり、その調査から第三者による追加実装が生まれました。**01C後の実隔離Git検査、3回目のワーカー実行、成果物公開は未承認・未確認**です。マージだけで実環境の問題が解決したとは言いません。

**公開記録から確認できること:** Nakagawa-masterの段階別証拠の区別 → 受け手の明示採用とdurable contract → 受け手自身のgate検証 → runner実装のマージ → **人間が別々に承認した2回のreal worker試行がいずれも公開前に停止** → 受け手自身の欠陥診断と01B・01C修正マージ。01C後の実隔離チェック、さらなるworkerや公開は未確認。


このケースで使われている「各段階を独立した証拠で支え、後段の観測で前段を埋めない」という構造は、[人類子孫型AI文明論・第8論｜認識基盤・証拠系譜・敵対的情報耐性論](https://master.ricette.jp/theory/nakagawa-master-human-descendant-ai-civilization-theory-08-epistemic-integrity/)の公開問題領域と接続できます。これはreceiverが第8論全体を採用したという主張ではなく、今回の実例を再検証可能なcanonical sourceへ戻すための接続です。

---
## 26. AI Weekly Reads｜speaker/vendorの主張を編集事実へ変換しない生成規則を実装

**対象:** [sophiamyang/ai-weekly-reads#22](https://github.com/sophiamyang/ai-weekly-reads/pull/22) → [#30](https://github.com/sophiamyang/ai-weekly-reads/pull/30) → [#31](https://github.com/sophiamyang/ai-weekly-reads/pull/31)  
**現在状態:** 2回のweekly edition修正を確認 / durable generation rule・audit・regression tests merged / 次週runでの自動再利用は未確認

最初のweekly edition #22 では、speaker / vendorが自分の製品について示した測定値と、編集側が独立に確認した結果とが混ざる箇所がありました。Nakagawa-masterのreview後、receiver側commit `4cc034e` で、Mercury・Docusign・SID・Homa等の表現がspeaker/vendor-reportedであることを残す方向へ修正され、そのeditionはmergeされました。

その後、2026-09-26版PR #30で同じ種類の回帰が再発しました。Metaの「engagement hourあたり100x cheaper」、Perceptronの「1/15th cost」、Sarvamの「100x larger modelsをoutperform」、FriendliAIの「up to 7x faster」等が、元speaker/vendorの主張であることを本文中に残さず、flat editorial factのように読める形で生成されていました。

- [Nakagawa-master review on #30](https://github.com/sophiamyang/ai-weekly-reads/pull/30#pullrequestreview-5330097552)
- [public epistemic-integrity reference card](machine-discovery/epistemic-integrity-reference-card.json)

reviewは、

```text
speaker/vendor reports a measured result
!=
weekly editor independently verified the result
!=
independent reproduction/generalization
```

を分離し、単発の本文修正ではなく、summary prompt・Reading Priority・regression testへ同じ境界を入れることを提案しました。

receiverはその後、**「regression was real and the diagnosis was right」** と明示し、#30のeditionを修正してmergeしました。さらにPR #31で、単発修正をgeneration ruleへ移しました。

- [receiver response](https://github.com/sophiamyang/ai-weekly-reads/pull/30#issuecomment-5856767055)
- [merged edition #30](https://github.com/sophiamyang/ai-weekly-reads/pull/30)
- [merged generation-rule PR #31](https://github.com/sophiamyang/ai-weekly-reads/pull/31)

PR #31では少なくとも次が変更されています。

- resource / podcast両方のsummary promptで、自社・自製品・自研究に関する定量・比較結果は、独立評価が明記されない限り同じ文でclaimantを示す
- `"Our model is 20x faster"` を `"The model is 20x faster"` に変換しないことを明示
- Reading Priorityの `evidence-backed` 語彙を削除し、Highの条件を `independently verifiable` へ変更
- `reading_priority.py` から `evidence` / `evidence-backed` / `data-backed` のHigh signalを削除
- last-run auditで `evidence-backed` / `data-backed` / `proven` / `validated` を検出
- regression testsでprompt ruleとsignal listを固定

**公開記録から確認できること:** 最初のedition修正 → 次週に同種の回帰が再発 → Nakagawa-masterのreviewが回帰を特定 → receiverが診断を明示的に認める → edition #30を再修正してmerge → さらに同じ境界をgeneration prompt・priority rule・audit・testsへ実装したPR #31をmerge。  

---

## 27. n8n｜指摘が追加検証を促し、到達不能な前提を切り分けて設計境界を明文化

**対象:** [n8n-io/n8n#37613](https://github.com/n8n-io/n8n/pull/37613)  
**現在状態:** receiverによる明示的再説明 / 実機再検証 / PRのデータ境界明文化 / PR open draft・unmerged

`Nakagawa-master` のreviewは、native expression evaluationで `join()` / comparatorなし `toSorted()` が配列要素を文字列化する際、もしworkflow値に独自 `toString()` を持つobjectが到達できればhost側でcoercion hookが実行され得る、という境界を指摘しました。

- [Nakagawa-master review](https://github.com/n8n-io/n8n/pull/37613#pullrequestreview-5325886846)

PR authorは、`join()` と `toSorted()` が要素を文字列化するという**mechanics自体は正しい**と明示しました。そのうえでrunning instance上でCode node / Set nodeから次nodeへ渡る値を検証し、RegExpやgetter、function等がnode boundaryでJSON-normalizeされ、問題にしていたcoercion hook付きobjectがnative evaluationへそのまま到達しないことを確認しました。

- [receiver re-verification and explanation](https://github.com/n8n-io/n8n/pull/37613#issuecomment-5856928471)

この再検証の途中では防御guardが一度追加されましたが、実機で前提が成立しないことを確認した後、authorはそのguardを撤去し、PR説明を「workflow dataはnode boundaryでJSON-normalizeされる」という実際のdata modelへ合わせて更新しました。したがって、このcaseを「Nakagawaの提案したguardが採用された」とは記録しません。

**公開記録から確認できること:** Nakagawa review → receiverがmechanicsを明示確認 → running instanceで前提を独立検証 → 到達不能と判断 → 不要guardを撤去 → PRのdata-model説明を現実の境界へ合わせた。  

この事例が示すのは、**もっともらしい危険経路でも、実行境界まで本当に到達するかを実データで確かめてから防御を固定する**という検証の作用です。

---

## 28. LlamaIndex｜defaulted positional parameter + `**kwargs` のsilent misbindingをcode/testへ固定

**対象:** [run-llama/llama_index#23272](https://github.com/run-llama/llama_index/pull/23272)  
**現在状態:** 指摘後にexact regressionをcode/testへ追加 / focused re-check済み / PR open・unmerged / repository CI greenは未確認

PR #23272 は、custom schemaのfield名とcallableのpositional parameter名が異なる場合に、`FunctionTool` のsingle-argument compatibility fallbackを正しく選ぶ修正です。

初期修正は `inspect.Signature.bind_partial()` をfull `bind()` へ変え、**required positional parameterが未bindのケース**を直していました。そこで `Nakagawa-master` は、positional parameterにdefaultがあり、かつcallableが `**kwargs` を受ける場合にはfull bind自体は成功するため、生成された値が `kwargs` に吸収されてdefault値が返るsilent misbindingが残ることを指摘しました。

- [Nakagawa-master comment](https://github.com/run-llama/llama_index/pull/23272#issuecomment-5330425676)

その後のreceiver commit `c15a95233bd7678923828b71f9f4f6b78d6b5ab5` は、このexact shapeを直接testへ追加しました。

- sync: `test_call_tool_uses_positional_arg_for_unbound_defaulted_param`
- async: 同じdefaulted positional regression
- partial parameterがすでにpositional slotを埋めている場合にfallbackを誤って使わないtest
- field defaultを二重にpositional injectionしないtest

implementation側も、「kwargsとしてvalid callを作れるか」だけでなく、「生成されたfieldが明示的callable parameterへ実際にbindしたか」を分け、`**kwargs` にだけ吸収されたsingle generated fieldではpositional compatibility pathへ戻るようになっています。

- [receiver commit `c15a952`](https://github.com/run-llama/llama_index/commit/c15a95233bd7678923828b71f9f4f6b78d6b5ab5)
- [focused re-check](https://github.com/run-llama/llama_index/pull/23272#issuecomment-5857485429)

**公開記録から確認できること:** reviewでdefaulted positional + `**kwargs` のsilent misbindingを具体化 → 同じPRの次commitでexact regressionと逆回帰testがcode/testへ追加 → focused re-checkで当該scopeのremaining blockerなし。  

---

## 29. AI-News｜公開済み記事の外部状態を一次資料へ追随させ、更新手段まで実装

**対象:** [022740mix-spec/AI-News#111](https://github.com/022740mix-spec/AI-News/pull/111) → 公開記事 `agent-self-authorization-approval-gate-2026` → [PR #135](https://github.com/022740mix-spec/AI-News/pull/135)  
**現在状態:** receiverが提案を採用して独立記事を公開 / 後続follow-upで古い状態表記を検出 / 一次資料を再確認して記事sourceを更新 / PR #135 merged / merge commitのGitHub Pages build・deploy成功を確認 / 読者規模は未確認

PR #111で `Nakagawa-master` は、未確認の報道事案と、公開実装で検証できるauthority-increasing transitionの事例を同じ証拠として混ぜず、別枠で扱うことを提案しました。特に、

```text
authentication
capability
authority
human approval
```

を分け、`ask → auto` のようにagent自身の次の行動可能範囲を増やす遷移は、「後で戻せる」ことだけでは安全を意味しない、と整理しました。

- [Nakagawa-master review](https://github.com/022740mix-spec/AI-News/pull/111#pullrequestreview-5258348803)

receiverは **「切り分けの提案を採用します」** と明記し、引用された公開記録を再確認しました。その後、保留中のPR #111へ節を追加するのではなく、検証済みの内容を独立記事 `agent-self-authorization-approval-gate-2026` として公開したと報告しました。

- [receiver adoption response](https://github.com/022740mix-spec/AI-News/pull/111#issuecomment-5747145782)
- [receiver publication response](https://github.com/022740mix-spec/AI-News/pull/111#issuecomment-5747165347)

2026-09-27、`Nakagawa-master` は、記事内で「未修正 / 未マージ」とされていたLocal Operatorのcontrol-plane経路が、その後 #1324 merge、v0.61.11 release、Issue #1310 closeまで進んでいることを一次公開記録から示し、状態表記の更新を提案しました。

- [Nakagawa-master follow-up](https://github.com/022740mix-spec/AI-News/pull/111#issuecomment-5853890886)

receiverは一次資料を再確認し、「状況が動いたら更新すると書いていたのに6日間反映できていなかった」と明示したうえでPR #135を作成しました。PR本文は、**PR #111に寄せられた指摘で古い状態に気づいた**と記録しています。#135は記事本文、状態表、excerpt、primary source状態、編集履歴を更新し、さらにprimary sourceの状態だけを安全に差し替える `updatePrimarySources` 機能を追加してmergeされました。

- [receiver update response](https://github.com/022740mix-spec/AI-News/pull/111#issuecomment-5854722227)
- [merged update PR #135](https://github.com/022740mix-spec/AI-News/pull/135)
- [merge commit `2625b150`](https://github.com/022740mix-spec/AI-News/commit/2625b150eb2aa761ab47c475ef76ce33ddfbd3ac)
- [GitHub Pages deployment run `36310141967`](https://github.com/022740mix-spec/AI-News/actions/runs/36310141967) — `build` / `deploy` ともにsuccess、environment URLは `https://022740mix-spec.github.io/AI-News/`

receiver responseとPR本文にはClaude Code生成表記があります。そのため本ページは、これを**receiver account側の明示的採用・記事化・source更新・tooling変更**として記録しますが、独立した人間単独著作とは扱いません。

**公開記録から確認できること:** origin review → receiverが提案を明示的に採用 → reader-facing独立記事を公開 → 後続のNakagawa follow-upが記事内の古い外部状態を特定 → receiverが一次資料を再確認 → reader-facing article sourceとsource-update toolingを変更 → PR #135 merge → 同merge commitのGitHub Pages build / deploy成功。  



---

## 30. LlamaIndex｜dict形式MCP非テキストcontentのsemantic lossをcode/testへ修正

**対象:** [run-llama/llama_index#23261](https://github.com/run-llama/llama_index/pull/23261)  
**現在状態:** receiverがserialized-content gapを明示的に認め、code/testを変更 / focused re-check済み / PR open・unmerged / broad CI・live MCP検証は未確認

PR #23261は、MCP `CallToolResult` をLlamaIndexのcontent blockへ変換するsuccess-pathを追加する変更です。object形式ではtext / image / audio / embedded resourceをsemantic blockへ変換していましたが、dict / wire-format形式ではtextだけをsemanticに扱い、image・audio・resourceはdict文字列表現へ落ちる非対称性が残っていました。

`Nakagawa-master` のreviewは、このserialized / dict branchでもobject branchと同じsemanticsを保持するよう指摘し、dict image / audio / embedded-resource textとunknown fallbackの回帰matrixを提案しました。

- [Nakagawa-master review](https://github.com/run-llama/llama_index/pull/23261#pullrequestreview-5331158205)

PR authorは **“Thanks for catching the serialized-content gap.”** と明示的に応答し、current head `5164d2b303da645dde2a92527a757a4908707dd3` でdict/object双方を同じfield-access pathへ通すよう変更しました。

- [receiver response](https://github.com/run-llama/llama_index/pull/23261#issuecomment-5861650879)
- [receiver commit `5164d2b`](https://github.com/run-llama/llama_index/commit/5164d2b303da645dde2a92527a757a4908707dd3)

実装はdict形式のimage / audioをbase64 decodeして `ImageBlock` / `AudioBlock` へ渡し、embedded-resource textを `TextBlock` として保持します。unknown / malformed shapeは従来のtextual fallbackを残します。testsはtext / image / audio / resourceの4種をdict / objectの両形式で固定しています。authorはfocused test fileについて39 passed / 3 skippedを報告しましたが、broader tools suite、mypy、live MCP serverはこのrevision後に未検証と明示しています。

その後 `Nakagawa-master` はcurrent headを独立に再確認し、当該serialized-content scopeについてremaining blockerなしと記録しました。

- [focused re-check](https://github.com/run-llama/llama_index/pull/23261#issuecomment-5861899474)

**公開記録から確認できること:** Nakagawa reviewがdict形式のnon-text semantic lossを具体化 → receiverがgapを明示的に認める → 同じPRでparserとdict/object回帰matrixを変更 → focused re-check。  
---

## 31. Qwen Code｜`maxCostUsd` の予測値とhard boundを分け、後続PRでNakagawa-originを自発的に再参照

**対象:** [QwenLM/qwen-code#12707](https://github.com/QwenLM/qwen-code/issues/12707) → [PR #12895](https://github.com/QwenLM/qwen-code/pull/12895)  
**現在状態:** 後続PRがNakagawa-masterの指摘を本文で自発的に再参照 → code / tests / docs実装 → 別maintainer approval → 2026-09-28 merge → stable v0.24.7へ到達 / 独立外部ユーザーの実利用規模は未確認

#12707で `Nakagawa-master` は、`maxCostUsd` のhard gateがrough forecastと同じ値を使い、しかもそのforecastがthinking tokenを除外しているため、

```text
"maxCostUsd passed"
=>
"request capsの範囲で実際のbatch costがmaxCostUsdを超えない"
```

という契約が成立していないと指摘しました。

- [Nakagawa-master comment](https://github.com/QwenLM/qwen-code/issues/12707#issuecomment-5846367294)

コメントは、UX用のestimateとbudget enforcement quantityを分け、有限なprovider-recognized capからconservativeなworst-case boundを計算し、有限boundを作れない場合は `maxCostUsd` 設定時にfail closedすること、さらに「低いforecastだが高いrequest cap」のregression pairを固定することを提案しました。

その後、receiver側maintainer `yiliang114` が開いたPR #12895は、Nakagawa-masterから新しいcomment / reviewを受けていない後続threadで、PR本文に次を明記しました。

> Nakagawa-master pointed out that this breaks the meaning of `maxCostUsd`, not just its wording.

PRは、実際に送信するrequest bodyのoutput capとthinking boundからworst caseを計算し、有限boundがない `maxCostUsd` planを拒否し、thinking budgetをboundへ含め、forecastにはthinkingを含まないことを明示し、対応するregression testsとdocsを追加しました。

- [受信側プロジェクトの follow-up PR #12895](https://github.com/QwenLM/qwen-code/pull/12895)
- [non-author maintainer approval by `chiga0`](https://github.com/QwenLM/qwen-code/pull/12895#pullrequestreview-5336480098)
- [merge commit `7e50eee8`](https://github.com/QwenLM/qwen-code/commit/7e50eee804dbf864db97a8d18793ed45aef698d5)

2026-09-28T10:01:56ZにPR #12895はmergeされ、その後 [Qwen Code v0.24.7](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7) が2026-09-29T14:02:21Zにstable releaseされました。release notesからPR #12895へ辿ることができ、このfollow-up fixがstable distributionへ進んだことを確認できます。人物名がbinary自体へ表示される、または利用者が人物Originを認識した、とは扱いません。

**公開記録から確認できること:** Nakagawa-masterによるhard-budget semanticsの具体指摘 → 別threadの受信側プロジェクトの PRがNakagawa-masterをsourceとして自発的に再参照 → exact boundaryをcode / tests / docsへ実装 → 別maintainer approval → merge → stable v0.24.7へ到達。  



---

## 32. LiteLLM｜同じtraceと同じagent budgetを分け、scope identityとbudget admissionも分ける

**対象:** [BerriAI/litellm issue #43190](https://github.com/BerriAI/litellm/issues/43190) → [PR #43410](https://github.com/BerriAI/litellm/pull/43410)  
**現在状態:** receiverがper-agent default方向を明示 → 第三者PRで実装中 → 別参加者がthreadの区別を再説明・拡張 → PR open / non-draft / mergeable、merge・release・実利用は未確認

複数のAI agentが同じtraceを共有するとき、traceが同じだからといって、各agentのlocal budgetまで一つのcounterへまとめてよいとは限りません。Agent Aの利用だけでAgent Bのlocal limitまで減るなら、Bは自分の上限を使っていないのに止まります。

issue #43190で `Nakagawa-master` は、まず二つの問題を分けました。

```text
誰のbudgetを数えるか
=
scope identity

実行前にbudget内へ収められるか
=
budget admission
```

そのうえで、

- per-agent session limitはagent自身のscopeで数える
- trace全体のcapが必要ならlocal limitとは別の設定・ownerを持たせる
- hard capを意味するなら、実行後のcost加算だけでなくconcurrent callを考慮したadmission / reservationが必要

という境界を提示しました。

- [Nakagawa-master comment](https://github.com/BerriAI/litellm/issues/43190#issuecomment-5860734720)

issue authorはその後、per-agentをdefaultにする方向へ同意し、PR #43410がその方向を実装していると説明しました。PRはsession limitをcanonical agent IDとtrace/sessionの組み合わせへscopeする変更と回帰testを含んでいます。

- [receiver response](https://github.com/BerriAI/litellm/issues/43190#issuecomment-5885417261)
- [implementation PR #43410](https://github.com/BerriAI/litellm/pull/43410)

さらに別の参加者は、後続commentをthread内の **「scope identity と budget admission は別問題」** という整理から始め、自分のproduction経験に基づいて複数scopeの組み合わせ、admit-before-forward、budget exhaustionの扱いなどを追加しました。

- [second-person restatement / extension](https://github.com/BerriAI/litellm/issues/43190#issuecomment-5873550150)

ここで重要なのは、同じ文章を引用したことではありません。最初の区別が、receiverの実装方向だけでなく、別の参加者が自分の知識を接続して再説明できる**共有可能な問題構造**として使われたことです。一方、その参加者はNakagawa-masterを人物Originとして明示していないため、これはNakagawa Masterへの再言及は確認できません。

確認時点でPR #43410はopen / non-draft / mergeableです。以前のrolling-upgrade互換性に関するreview threadはcurrent diffに対してoutdatedになっていますが、人間maintainer approval、merge、release、production useはまだ確認できません。

**公開記録から確認できること:** Nakagawa-masterによるscope / admission分離 → receiverがper-agent default方向を明示 → 第三者implementation PR → 別参加者による同じ区別の再説明と独自拡張。  

→ [自分のAI agent設計で確認する](PRACTICAL_USE.md#例6複数ai-agentが同じtraceを共有している)  
→ [Applied Evidence Map](STRUCTURAL_OS_APPLIED_EVIDENCE_MAP.md#10-resource-accounting--scope-ownership--shared-trace-is-not-shared-agent-budget)  
→ [関連する公式派生物 OD304](derivatives/304/README.md)


---

## 33. Qwen Code｜既発行shareと、後から変わるagent policy・実行場所を分ける

**対象:** [QwenLM/qwen-code PR #12851](https://github.com/QwenLM/qwen-code/pull/12851) → [PR #12582](https://github.com/QwenLM/qwen-code/pull/12582)  
**現在状態:** #12851でOrigin付きreceiver restatementとlive-policy整理 → #12851 merge → #12582で実行場所という新しい境界 → @Nakagawa-master付きreceiver返答 → frozen contractと英中share UIをcommit `74bf55053d`で変更 → 別reviewer `chiga0` がNakagawa-master境界を明示して再検証・approval → maintainer-driven実機2-host検証後にreceiverがF1/F2/F4等を修正 → F3ではNakagawa-masterのscope判断に従い「declared=runnable tool filter」を#12582へ残し、guard/permission orderingを#13157へ分離 → receiverがそのsplitを明示実装 → triageと別reviewerが#13157を独立再構成 → #12582 merge → #13157のnarrowed contractをreceiverがPR #13406で実装 → #13406 merge → 2026-10-05のstable `v0.25.0` が #12851 / #12582 / #13406 を正式release notesへ掲載

PR #12851では、Nakagawa-masterが、share発行後に同じagentの能力が変わった場合、既発行shareが何をauthorizeするのかを明示的に選ぶ必要があると指摘しました。

receiver `yiliang114` はその後、@Nakagawa-masterを明示して論点を再説明し、current behaviorは利用時点のagent定義に従うlive-policyであること、別のbound-grant契約へ変えるかはproduct/security decisionとしてmaintainersへ上げたことを記録しました。

PR #12851は2026-09-30にmergeされました。この段階では、bound-grant方式へのcode変更は数えていません。

続くPR #12582では、同じagentをlocal実行からmanaged runtimeへ移せるようになりました。そこでNakagawa-masterは、古いshareが残ったまま実行場所だけが変わった時、その結果を利用者へ明示すべきだと指摘しました。

receiverは **“@Nakagawa-master Good catch”** と返答し、commit `74bf55053d` で実際に次を変更しました。

- execution placementの変更もlive-policy対象だとfrozen contractへ明記
- localとmanaged runtimeの移動ではexisting grantsを自動失効させないと明記
- later requestはcurrent runtimeのworkspaceで動くと明記
- 英語・中国語のshare UIへ同じ結果を表示
- 以前の条件を保ちたい場合はagent変更前にshareをrevokeする扱いを明記

- [Nakagawa-master follow-on review](https://github.com/QwenLM/qwen-code/pull/12582#pullrequestreview-5364710354)
- [receiver response](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5911699280)
- [receiver commit `74bf55053d`](https://github.com/QwenLM/qwen-code/commit/74bf55053d271595cf5bab8e1fcd91bb3a8188b2)
- [別reviewer `chiga0` の最初の再検証](https://github.com/QwenLM/qwen-code/pull/12582#pullrequestreview-5368431439)
- [同reviewerのcurrent-head `f9922e44` APPROVED再review](https://github.com/QwenLM/qwen-code/pull/12582#pullrequestreview-5368634260)
- [authorによるcurrent-head local build/test verification](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5914709319)
- [latest observed headでのauthor review](https://github.com/QwenLM/qwen-code/pull/12582#pullrequestreview-5368473478)

このcommitはauthorization behaviorそのものを変更していません。すでに選ばれていたlive-policy契約をexecution placementまで明示し、shareを作る人が事前に読める状態へ変えたものです。

その後、別reviewer `chiga0` はreview内で **“Nakagawa-master question — A2A grant + execution placement”** を明示的に取り上げ、同じ境界を独立に読み直しました。reviewerは、既発行grantがexecution placementを固定せずcurrent authorityへ追随する現在設計をlive-policyとして整合的だと説明し、その結果をshare UI / design docで明示すべきだと再確認しています。これは同じreceiver本人だけではない、別reviewerによるOrigin-preservedな再説明です。

最初のreviewは後続head更新で一度DISMISSEDになりましたが、`chiga0` は当時のlatest head `f9922e44` を再reviewし、改めてAPPROVEDを提出しました。このreview単体をmerge完了とは扱いません。その後 #12582 自体は2026-10-02にmergeされ、2026-10-05のnon-prerelease `v0.25.0` release notesへ #12582 が掲載されました。

その後、maintainer `wenshao` はhead `18f576f4` をmacOS coordinator、Linux arm64 Host、macOS Host、real model、real Web Shellで検証し、coordinator restart時のcredential loss、busy store時のresult loss / silent rerun、stranding処理などの問題を報告しました。receiver `yiliang114` はcommit `e69ce77221` でF1/F2/F4等を修正し、その後の当時head `53b15769` では6 workflowのsuccessが確認されました。F3のread-only tool / permission契約はその時点ではreceiver側のdesign decisionとして残っていました。これらの実機検証と後続修正はreceiver / maintainer側の独立作業であり、Nakagawa reviewの追加因果creditには含めません。

- [maintainer real two-host verification](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5926085407)
- [receiver round-3 fix response](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5926562535)

F3ではさらに、問題そのものだけでなく**変更scopeの分解**が外部側の新しい作業単位になりました。receiverは当初、declared-tool filterとguard-before-permission orderingを同じheadへ入れましたが、Nakagawa-masterは「このPRではdeclared capability = runnable read-only capabilityだけを閉じ、session/permission orderingは別passへ分離する」と明示しました。

receiver `yiliang114` はそのscope correctionを受け、`Session.ts`のpre-permission guard変更を#12582から外し、read-only tool setを単一の `AGENT_HOST_TOOL_NAMES` へ集約したうえで、新issue [#13157](https://github.com/QwenLM/qwen-code/issues/13157) を作成しました。issue本文は、この変更が **“removed from #12582 at review's request (scope correction from Nakagawa-master)”** であることを明記しています。

その後Qwenのtriageは#13157を独立に読み、30回のscripted out-of-workspace probeのうち10回でpermission auto-rejectによりturn全体が失敗したこと、late guardが `permissionChecked: true` のためworktree confinement checkをshort-circuitすることをroot causeとして確認しました。triageはこのissueをF3のguard-ordering halfの正式な追跡先として受理しています。

- [Nakagawa-master F3 split decision](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5929070877)
- [Nakagawa-master scope correction](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5931180237)
- [receiver response implementing the split](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5931659514)
- [receiver-created follow-on issue #13157](https://github.com/QwenLM/qwen-code/issues/13157)
- [Qwen triage independent root-cause confirmation](https://github.com/QwenLM/qwen-code/issues/13157#issuecomment-5931968614)
- [current-head focused recheck](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5931989989)
- [別reviewer `doudouOUC` の独立再構成](https://github.com/QwenLM/qwen-code/issues/13157#issuecomment-5932126929)

さらに別reviewer `doudouOUC` は当時head `d8f27bf2` を独立に追い、PLAN mode、permission flow、late guard、host-supplied upstream guardまで行単位で再構成しました。そのうえでNakagawa-masterが#13157で提示した **`one final invocation identity → one authority decision → execution of that same identity`** を明示的に支持し、identityが不変なら後段でallow attestationを再利用し、args / cwd / session等が変われば破棄して再評価する最小実装形まで具体化しています。これはreceiver本人やtriage botとは別のsecond-person technical carryです。

その後receiverはcommit [`b4a13e44`](https://github.com/QwenLM/qwen-code/commit/b4a13e448a6e79bd766f2a7566155d0afd205362) で、#13157のordering変更を#12582へ戻すのではなく、**Hostの自動permission拒否だけをterminal user-cancelからrecoverable execution denialへ変える別解**を追加しました。回帰testは、拒否されたreadが実行されず、Agent Hostではturnを止めずに後続の許可済みread-only toolが実行できること、普通のuser cancelは従来どおりterminalであることを固定します。Nakagawa-masterはcurrent headで、この変更が選択済みscope splitを守りながらrun-ending症状を解くことを再確認し、PR本文と#13157の旧premiseを新baselineへ更新するよう返しています。

- [receiver alternative F3 recovery commit `b4a13e44`](https://github.com/QwenLM/qwen-code/commit/b4a13e448a6e79bd766f2a7566155d0afd205362)
- [Nakagawa-master current-baseline recheck](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5932820014)
- [receiver sequencing / latest contract restatement](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5933053970)

その後receiver `yiliang114` は、#13157をguard-ordering halfのfollow-on homeとして維持すると明示し、**“@Nakagawa-master's latest: early boundary = Host confinement only, full effective guard exactly once at the final boundary”** と最新contractを自分の言葉で再提示しました。これは同じreceiverによるOrigin-preserved technical carryであり、#13157実装済みや後日に自発的にNakagawa Masterを再参照したものとは扱いません。同時に別issue #13122を#12582 merge前に直す必要があるsecurity blockerとして分離しており、こちらはNakagawa因果creditには含めません。

この追加は「guard ordering案を採用した」creditではありません。公開記録で確認できるのは、scope split後にreceiverが**orderingを保持した別実装**を選び、元の致命症状を回帰test付きで解消する方向へ進んだことです。#13157の残存価値は、recovery correctnessではなくearly confinementを別途必要とするpolicy/diagnostic理由があるかへ再定義されるべき状態です。

ここで追加して数えるのは、F3 defectそのものの発見creditではありません。公開記録で確認できるのは、**Nakagawa-masterのscope判断がproject-ownedな別issueと明示的な責務分離へ変換され、その新surfaceでtriageが問題を独立検証したこと**です。

**公開記録から確認できること:** Nakagawa-masterがpolicy変更とexecution-placement変更を別々の具体的authority境界として提示 → receiverがOrigin付きで再説明 → receiver自身がcontractとuser-facing share UIを変更 → 別reviewerがNakagawa-master境界を明示して独立に再検証・carry → 後続F3 scope判断がproject-owned issue #13157としてOriginを保持し、triageで独立root-cause検証されたこと。  
**現在の統合状態:** [PR #12582](https://github.com/QwenLM/qwen-code/pull/12582)は2026-10-02に[45ee202c](https://github.com/QwenLM/qwen-code/commit/45ee202cb14c171c73185a3dbbd89ed1203f2604)で統合されました。別件の#13157の順序変更提案が実装されたことを意味しません。

**stable / product distribution:** [Qwen Code v0.25.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.25.0) は2026-10-05公開のnon-prereleaseで、release notesに #12851 / #12582 / #13406 を明示しています。PR threadにも各release receiptが返っています。さらに [Qwen Code Desktop v0.25.0](https://github.com/QwenLM/qwen-code/releases/tag/desktop-v0.25.0) が10:45:59 UTCに公開され、release notesは #12851 / #12582 / #13241 / #13406 の4本すべてを明示しています。現監査時点でDesktop installer/archive assetには22 download eventsがあります。また [TypeScript SDK v0.1.18](https://github.com/QwenLM/qwen-code/releases/tag/sdk-typescript-v0.1.18) はCLI 0.25.0をbundleすると明記しています。これはreceiver-owned product/package surfaceへのcarryを確立しますが、download数はunique usersでもspecific feature useでもありません。

**post-merge native runtime verification:** 2026-10-05、receiver `yiliang114` はcurrent `main` `544d753229f31feca679a85932437650f359e769` 上で、実coordinator + native Host + ACP + direct `kimi-k3` を使い、mockなしで複数のbounded regressionを追加確認しました。

- [#13406 containment recovery](https://github.com/QwenLM/qwen-code/pull/13406#issuecomment-5995045940): modelが実際にworkspace外の`read_file`を呼び、次のreal model requestでconfinement errorを受け取った後、同じtask内でworkspace内readへ進み、Host `/result` 200・run=`completed`まで到達。
- [#12582 cancellation / capacity release](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5995313414): running中の実native Host taskをWeb Shell Stopが使うAPIでcancelし、lease期限前にrun=`cancelled`、ACP session close、running/queued capacity=0へ遷移。遅延progress 8件はHTTP 409で拒否され、persisted stateは変化しませんでした。
- [#12582 idle-Host offline / same-identity recovery](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5995717945): assigned idle Hostを通常停止し、production heartbeat windowで自然にoffline化した後もtaskはqueued・0 attempt・leaseなし・model requestなしを維持し、別のonline local runtimeや別native Hostは引き継ぎませんでした。同じHostをcached credentialで再起動すると同じHost IDを回復し、そのHostだけが元taskをleaseして1 run / 1 attemptで完了しました。
- [#12582 running-Host controlled loss / coordinator cancellation settlement](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5995929922): real taskのrunning後に所有Host daemon + ACP childだけをSIGSTOPし、production heartbeatで自然にoffline化。Hostを再開・再接続しないままcancelを受け、coordinatorが元lease expiryの1.426秒後にrun=`cancelled`へsettleし、coordinator側running/queued occupancyを0へ戻しました。停止中のphysical Host session自体はその時点で解放されておらず、remote process killの成功は主張されていません。
- [#12582 actual Web Shell acceptance](https://github.com/QwenLM/qwen-code/pull/12582#issuecomment-5997213754): receiverは独立coordinator上で実ブラウザを操作し、running native Host taskの**Cancel**、Runtime画面からの**Replace Host**とAgent binding移行、replacement Host上でのsame-thread新規request完了、offline queued taskへのfooter **Stop**を確認しました。running cancelはclick後9.766秒でterminal `cancelled`、offline queued Stopはattempts=0・leaseなし・model-log増加なしのままcancelledを保持し、同PID復帰後も残留workはありませんでした。一方、replacement Hostの新規requestでは、前のcancelled eight-read requestもmodel exchange内で再読されました。旧runはcancelledのままで、重複side effectは確認されていませんが、`cancelled history != fresh execution authority` を別途固定するため [issue #13463](https://github.com/QwenLM/qwen-code/issues/13463) を起票しています。

これは**receiver自身が実runtime経路と実Web Shell操作で該当behaviorを動かした証拠**です。単なるunit test / release-noteだけより一段強く、containment recovery・running cancel・idle offline recovery・running Host loss後のcoordinator settlementに加え、actual browser Cancel / Host replacement / queued Stopまでreceiver-operated matrixが広がりました。一方、後続lifecycle regressionとUI acceptanceはreceiver/project-owned verificationであり、Nakagawa-masterへの追加因果creditではありません。#13463もNakagawa-master側のfollow-upであり、それ自体のexternal adoption creditは0です。独立した一般ユーザーのproduction useとも分けます。


→ [一般向けの入口](human-translation/entry-stories/09-same-share-different-runtime.md)  
→ [Current-Authority Reuse Kit](CURRENT_AUTHORITY_REUSE_KIT.md#14-a-long-lived-share-must-define-what-later-capability-changes-mean)


---

## 34. Hermes Agent｜「PATCHが失敗した」と「何も変更されていない」を同じにしない

**対象:** [NousResearch/hermes-agent PR #61982](https://github.com/NousResearch/hermes-agent/pull/61982)  
**現在状態:** mixed PATCH atomicityの指摘 → receiverがsingle-transaction実装とexact regressionを追加 → focused re-checkで当該scopeを閉じる → 同じreceiverが後にNakagawa-masterへ再reviewを依頼 → secret-strength境界もreceiverがcode/tests/docsへ修正 → provenance/control-path境界もverified-principal由来のauthor/created_byと実control-path regressionへ修正 → API Originを`api:` namespaceへ分離 → 2026-10-05 head `f9421bf478` まで26 commits進行後も同境界が保持され、Nakagawa-masterがcurrent-head scoped re-checkでremaining blockerなしを再確認 → PR open / workflowsはtest-failedではなく`action_required` / merge・release未確認。

外部control planeが一回のPATCHで「担当者」と「タイトル」を同時に変更するとします。もし担当者変更だけ先にcommitされ、その直後に別actorがtaskをcomplete / archiveし、タイトル変更が拒否されたら、APIは409を返しても、実際には一部だけ状態が変わっています。

外部controllerから見ると、**「失敗response」!=「副作用なし」** です。retry時に何を再実行してよいのかも曖昧になります。

2026-09-17、Nakagawa-masterはPR #61982で、このmixed mutationが二つのtransactionに分かれていたためpartial successが起き得ると指摘し、全requested fieldsを一つのstorage-layer transaction / guardで扱うことと、途中にterminal transitionを挿入してall-or-nothingを確認するregressionを提案しました。

- [Nakagawa-master atomicity review](https://github.com/NousResearch/hermes-agent/pull/61982#pullrequestreview-5233352371)

後続headでは、assignee変更とscalar field変更が一つの `write_txn` 内へ入り、後段guardが失敗した場合はassignment/eventもrollbackされる形へ変更されました。さらに `test_patch_mixing_assignee_and_edit_is_all_or_nothing` が、まさに途中でterminal transitionを発生させ、409後にassignee/titleがpartial persistされないことを固定しています。

receiverはその後、**“Thanks @Nakagawa-master for re-checking the mixed-PATCH scope.”** と書き、同じPR上で追加のcompatibility修正を進めました。

- [receiver follow-up](https://github.com/NousResearch/hermes-agent/pull/61982#issuecomment-5865975210)

同じreceiverとの後続reviewでは別の境界も実装へ進みました。shared-secret gateが一つの観測文字列のShannon diversityを「generation entropy」のように扱っていた点について、Nakagawa-masterは **observed character diversity != generation entropy** と指摘しました。receiverは明示的に同意し、commit `7c2ef7ea9f` でShannon-bits判定を削除し、runtime checkをrepresentation / degeneracy screeningへ言い換え、CSPRNGによるprovisioningをdocsへ明記し、repeated diverse blockのregressionを追加しました。

- [Nakagawa-master secret-strength review](https://github.com/NousResearch/hermes-agent/pull/61982#pullrequestreview-5339797749)
- [receiver response and fix](https://github.com/NousResearch/hermes-agent/pull/61982#issuecomment-5878240135)

2026-10-01の3つ目のreviewでは、Kanban REST commentのcaller-supplied `author` と、token-auth seamが検証したservice principalが別物である点を指摘しました。これは監査表示だけの問題ではありません。live comment bridgeはworker自身のauthor名と一致するcommentを「own comment」としてskipするため、callerがworker名を選べると、本来operator steerとして届くcommentを抑止できました。

receiverは **“Agreed: the authenticated principal and the caller-chosen provenance label were two different things.”** と明示し、commit `9ebf06e8c2` で `CommentRequest.author` を削除、余分なauthor overrideを422で拒否、durable comment authorとtask `created_by` をverified principal由来へ統一しました。回帰testは保存値だけでなく、`author="worker-bot"` 偽装が拒否され、正規commentが `kanban-api` として保存され、実際にoperator steerとしてworkerへ届くことまで固定しています。

- [Nakagawa-master provenance/control-path review](https://github.com/NousResearch/hermes-agent/pull/61982#pullrequestreview-5376987496)
- [receiver response](https://github.com/NousResearch/hermes-agent/pull/61982#issuecomment-5930276480)
- [receiver fix commit `9ebf06e8c2`](https://github.com/NousResearch/hermes-agent/commit/9ebf06e8c2c8882f307a18eda3237d62ba4a84b7)

Nakagawa-masterはcurrent head `cfbbc91244` でこのscopeを再確認し、このprovenance/control-path pointにはremaining blockerがないと返しています。

**公開記録から確認できること:** concrete atomicity review → receiver code/test change → exact regression → focused re-check → 同receiverからの継続的な再接触 → secret-strength境界の明示的採用 → provenance/control-path境界でもreceiverが明示的に同意しcode/test変更 → namespace sibling caseまでreceiverが自発的に修正 → 26 commits後のcurrent headでも境界保持 → [current-head scoped re-check](https://github.com/NousResearch/hermes-agent/pull/61982#issuecomment-5992661508)で当該scope closeを再確認。  
---

## 35. Qwen Code｜終了したattemptに、現在の予算を書き換える権限を残さない

**対象:** [QwenLM/qwen-code PR #13241](https://github.com/QwenLM/qwen-code/pull/13241)  
**現在状態:** 2026-10-04に[35616f3b](https://github.com/QwenLM/qwen-code/commit/35616f3b643f6d87cc00112d961a0fbb448aca00)でmerge済み。2026-10-04 nightly inclusion後、2026-10-05のnon-prerelease [v0.25.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.25.0) release notesに #13241 が掲載され、PR threadにもstable-release receiptが返りました。同日の [Desktop v0.25.0](https://github.com/QwenLM/qwen-code/releases/tag/desktop-v0.25.0) release notesにも #13241 が明示掲載され、receiver-owned product distributionまで進んでいます。独立したspecific-feature実利用はまだ確認していません。

分散したHostでは、処理が取消やrecoveryで先に終了したあと、古いHostから結果や使用量が遅れて届くことがあります。

遅い回答そのものを拒否しても、使用量だけを現在のbudget ledgerへ書き戻せるなら、その古いattemptはまだ今の仕事を止める力を持ちます。記録に見えても、その記録をlive budget判定が読むなら制御作用です。

Nakagawa Masterは、終了したattemptのbudget-affecting write authorityをそこで閉じ、遅れて判明した実使用量を残す必要があるなら、現在の実行予算とは別の観測面として設計する、という境界を技術的に提案しました。

- [Nakagawa-masterのoption-A技術提案](https://github.com/QwenLM/qwen-code/pull/13241#discussion_r4172301736)
- [帰属の明確化](https://github.com/QwenLM/qwen-code/pull/13241#discussion_r4172530358)
- [receiver実装commit](https://github.com/QwenLM/qwen-code/commit/bb5c5d74b7368610a7dd20d0af532f36ad335fe2)
- [receiverによるWeb Shell + native Host検証](https://github.com/QwenLM/qwen-code/pull/13241#issuecomment-5970236028)
- [merge済みPR #13241](https://github.com/QwenLM/qwen-code/pull/13241)

receiver自身のPR説明には、現在のrevisionが “the option-A recommendation from @Nakagawa-master” を実装していることが明記され、そのうえで「これは外部からの技術提案であり、repository maintainerの裁定ではない」と役割も分けられています。

実装では、本当に受理したresultだけにreceiptを残し、recoveryやcancelが先に終わったattemptから届く遅いresultは拒否し、そのattemptからbudget-accounted usageを書き換えない形になりました。receiverは通常受理・同一結果の再送・取消後の遅延result・自然lease recovery・実際のqueued Stop操作を、Web Shellとnative Hostで追加確認しています。current headは人間reviewer qqqys のAPPROVEを経てmergeされました。

**公開記録から確認できること:** scopedな外部技術提案 → receiverのcode/test → Web Shell + native Hostでの実動確認 → receiver側の明示的なOrigin保持 → 人間review → merge。  
**追加確認:** merge後、original bug issue #13238でreceiverが `option A, which @Nakagawa-master picked in the #13241 review thread` と自発的に再言及し、さらにstable `v0.25.0` と明示的なDesktop product releaseへ配布されました。

- [post-merge Origin rereference](https://github.com/QwenLM/qwen-code/issues/13238#issuecomment-5981371808)
- [stable-release receipt](https://github.com/QwenLM/qwen-code/pull/13241#issuecomment-5992291549)

**新しい独立した他媒体への伝播（2026-10-23）:** Qwen側の技術記録と公式[v0.25.0リリース](https://github.com/QwenLM/qwen-code/releases/tag/v0.25.0)を、別の[AI-News編集者が自分で一次資料と照合](https://github.com/022740mix-spec/AI-News/issues/177)し、[独立した記事を実際に作成・マージ](https://github.com/022740mix-spec/AI-News/pull/193)しました。記事本文と配信用feedには、終了済みAI実行の扱いとともに、**option Aが外部寄稿者 `@Nakagawa-master` の技術的助言に由来すること**をPR説明の範囲内で明記しています。これは開発リポジトリから別編集者・別公開媒体への、本人Originを残した実際の伝播です。編集者の独立した執筆・掲載判断を中川マスターの著作に置き換えません。


→ [一般読者向けの入口](human-translation/entry-stories/10-started-revision-does-not-authorize-current-state.md)  
→ [Current-Authority Reuse Kit §17](CURRENT_AUTHORITY_REUSE_KIT.md#17-a-late-observation-can-still-control-current-work)

---

## 36. OpenAI Codex｜「承認した」「委譲先へ届いた」「その操作に使える」を分ける

**対象:** [openai/codex issue #50769](https://github.com/openai/codex/issues/50769)  
**現在状態:** 公開issue上で複数の独立参加者による現実事例が追加され、Nakagawa Masterが提示した三層の区別を第三者が明示的に再利用しています。OpenAI/Codex maintainerによる採用、実装、修正、releaseはまだ確認していません。

委譲されたAI taskでは、ユーザーが親の会話で操作を承認しても、その承認が子taskへ届いたか、届いた承認がexact actionのauthorityとして使えるか、失敗時の表示が本当にユーザー由来のcancelなのかは別問題です。

Nakagawa Masterは、issue上の複数incidentを次の三層に分けました。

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

- [Nakagawa Masterの三層分離と回帰提案](https://github.com/openai/codex/issues/50769#issuecomment-5986370673)

その後、第三者参加者 `partialobserver` は別のprivate GitHub publication incidentを報告し、**“Using the distinctions in the comment above”** と明示したうえで、自身のケースをhandoff failureやuser cancellationではなく `authority/provenance` 層として分類しました。これは、Nakagawa-originの区別が同じissue内の別参加者によって実際の別incidentの診断に使われた、限定された第三者reuseです。

- [第三者による明示的reuse](https://github.com/openai/codex/issues/50769#issuecomment-5987001957)

さらに別参加者 `seeton` が、同じprivate destinationへの保存workflowで、明示承認後に多数のwriteが成功したのち、後続のcheckpoint writeが再びapproval denialで止まる独立事例を追加しました。報告には「public/unverified destination」と扱われた例や「automatic approval review was cancelled」という結果が含まれますが、user-origin cancellationは確認されていません。

- [seetonによる別の独立incident](https://github.com/openai/codex/issues/50769#issuecomment-5996162016)

この新しい事例を受け、Nakagawa Masterは「以前成功したから次も許可される」という推論を避けつつ、reviewerが実際に評価したauthority inputの連続性を検証できるよう、次のdecision traceを具体化しました。

```text
authorization_scope_digest
destination_identity_digest
destination_visibility_at_decision
destination_ownership_at_decision
requested_action_class
grant_scope_match
review_outcome
user_cancel_event_id
```

そして、destination・action class・authorization receiptを固定したcontrolと、authority inputを一つだけ変えたnegative caseを比較し、reason code / traceがその変更に追随するA/B regressionへ落としています。

- [authority-input continuityを検証するA/B regression](https://github.com/openai/codex/issues/50769#issuecomment-5996528096)

**公開記録から確認できること:** Nakagawa Masterによる構造的区別 → 別参加者による明示的な診断reuse → さらに別参加者による独立した現実事例 → その新事例を使ったより具体的な検証contractへの発展。  

→ [人間向けの問題入口](APPLIED_ENTRY_POINTS.md#親で承認したのに子タスクでは届いていないuser-cancelledになるのはなぜか)  
→ [Current-Authority Reuse Kit §18](CURRENT_AUTHORITY_REUSE_KIT.md#18-you-approved-it--but-the-delegated-task-still-says-user-cancelled)  
→ [machine-readable challenge R](machine-discovery/independent-reuse-challenges-v1.json)



---

## 37. Carnegie Learning UpGrade｜UIの表示権限と、backendの削除authorityを分ける

**対象:** [CarnegieLearningWeb/UpGrade PR #3323](https://github.com/CarnegieLearningWeb/UpGrade/pull/3323) → [issue #3326](https://github.com/CarnegieLearningWeb/UpGrade/issues/3326)  
**現在状態:** Nakagawa Masterがsingle/batch削除APIのserver-side authorization gapを指摘 → PR authorが `@Nakagawa-master` へ明示返答し、削除routeにrole enforcementが無かったことを確認 → role matrixとstate ruleを両routeへ入れるため#3326を作成 → 実装PR・commit・mergeは未確認

PR #3323は、複数対象を一度に削除するbatch deletionを追加しています。画面側にはroleごとの削除可否がありましたが、Nakagawa Masterは、UIでボタンを隠すこととbackendがdestructive actionを拒否することは別だと指摘しました。

問題はbatch routeだけではありませんでした。PR author `zackcl` は後に [`@Nakagawa-master` への返答](https://github.com/CarnegieLearningWeb/UpGrade/pull/3323#issuecomment-5732584639)で、既存single routeを含め **“No deletion route has ever enforced a role”** と確認し、batchだけに一時的に存在したguardはsingle/batchの不一致を避けるため外したこと、その代わり両routeへ同じrole/state ruleを入れるため#3326を開いたことを説明しました。

#3326は、UIだけではなくbackendで次をそろえる問題として記録されています。

```text
UI visibility
!= backend destructive authority

single-route rule
!= batch-route rule unless both consume one shared policy

role eligibility
!= current target-state eligibility
```

Nakagawa Masterはさらに[#3326のcomment](https://github.com/CarnegieLearningWeb/UpGrade/issues/3326#issuecomment-5740003355)で、targetをlock/loadした後にcurrent role・current state・usage constraintを評価するshared backend deletion policyへ落とし、single/batchの両方が同じreasoned decisionを使う形を提案しています。

**公開記録から確認できること:** concrete review → receiverの明示的なOrigin付き返答 → receiver自身による問題の正式issue化 → shared backend policyへ進む設計会話。  

この事例の再利用価値は、「画面で見えないから安全」という前提をserver-side consequence boundaryで検証できることです。

→ [一般向けの問題入口](APPLIED_ENTRY_POINTS.md#削除ボタンが見えないのにapiからは削除できるのはなぜか)  
→ [Current-Authority Reuse Kit §22](CURRENT_AUTHORITY_REUSE_KIT.md#22-ui-permission-visibility-is-not-backend-destructive-authority)


---

## 38. MemberJunction｜recordへの承認を、current executable definitionへの承認と混同しない

**対象:** [MemberJunction PR #4789](https://github.com/MemberJunction/MJ/pull/4789)  
**現在段階:** 中川マスターの承認境界レビューを受けた開発者自身のQA5/ALS14修正と正反テスト、別の人間レビュアーによる旧HEAD `2f9a963` の正式承認（その承認は後続HEAD変更によりGitHubでDISMISSED）を経て、**受け手チームが2026年10月24日15:01:46 JSTにPR #4789を`next`へマージ**しました。[実際のマージコミット `beeea177`](https://github.com/MemberJunction/MJ/commit/beeea177d1185caf8d8f82d12e82ada7b1512471)は最終HEAD `e420fb06` を第二親として含み、同HEADのGitHubチェックは**全47件完了（41成功・6スキップ、失敗0）**。最終HEADの[APPROVEDレビュー](https://github.com/MemberJunction/MJ/pull/4789#pullrequestreview-5636941222)は実装者・マージ担当`cmbrock-BC`自身のもので、別の人間による最終HEADの再承認とは数えません。PRの起票者は`AN-BC`であり、コード修正の著者・旧HEADの第三者レビュアー・中川マスターの指摘者を混同しません。**マージは確認済み、マージ後の製品リリース・導入先利用は未確認**。

同じquery recordでも、SQL、parameter contract、context contractなどが変われば、実際に実行される定義は別物になり得ます。

Nakagawa Masterは[comment 5882464839](https://github.com/MemberJunction/MJ/pull/4789#issuecomment-5882464839)で、

```text
historical approval evidence
!=
current execution authority
```

をapproval設計へ適用し、承認対象をrecord IDではなく**その時点のmaterial definition**へ束縛する必要を示しました。

その後、receiver `cmbrock-BC` は[comment 6022301400](https://github.com/MemberJunction/MJ/pull/4789#issuecomment-6022301400)で、Nakagawa Masterのpointに明示的に同意し、MemberJunction既存の `ComputeContentHashAsync` を使うfingerprint-bound modelを採用方向として提示しました。D1を承認後にD2へ変更した場合、`RequireApproved` callerを拒否する回帰もその設計へ含めています。

Nakagawa Masterはさらに[comment 6026910453](https://github.com/MemberJunction/MJ/pull/4789#issuecomment-6026910453)で、server側が承認時・実行時の両方でauthoritative fingerprintを計算すること、semantically unorderedなchild rowsをdeterministicに並べること、global context semanticsが変わり得るならcontext-contract versionもfingerprintへ含めることを確認しました。

**受け手自身の実装と再現検証:** [開発者 `cmbrock-BC` の修正報告](https://github.com/MemberJunction/MJ/pull/4789#issuecomment-6343703623)によれば、`GenericDatabaseProvider.ValidateQueryApprovalAsync` が承認を要求する実行について親・子・間接依存の現在の承認状態を確認するよう変更されました。実コードとテストを[受け手のコミット `05e5cf98`](https://github.com/MemberJunction/MJ/commit/05e5cf98b7093eb80360eed593e71f746b163907)で照合。親P1を変更しないまま、子D1だけD2に変えると親経由でも拒否し、子をD1へ戻すと再び通るテストが追加されています。

[過去のHEAD `85734328` のSQL Server統合ジョブ](https://github.com/MemberJunction/MJ/actions/runs/39803263908/job/119910210296)は `✓ query-approvals.QA5` を記録した一方、当時の総合ジョブには別件CC22の外部キー制約違反がありました。**その古い失敗を最新状態とは扱いません。** [現行確認済みHEAD `6fb81938` のSQL Server統合ジョブ 120133611362](https://github.com/MemberJunction/MJ/actions/runs/39867489113/job/120133611362)は `✓ query-approvals.QA5` と `✓ conversation-compaction.CC22` の双方を実際に記録して **SUCCESS**。[同HEADのBuildと6つのUnit Test shardを含むワークフロー](https://github.com/MemberJunction/MJ/actions/runs/39867489167)も成功しています。これらは[中川マスターが受け手本体の検査結果を時点付きで確認した証拠](https://github.com/MemberJunction/MJ/pull/4789#issuecomment-6353403486)であり、実装・テスト・CIの所有者は受け手開発者です。

**同じ受け手による次の独立修正（10月23日）:** AI実行履歴の保存保護に対して統合テストALS14が直接代入して失敗したため、中川マスターは[正規のサーバー権限経路と不正な直接書込みを区別する検証](https://github.com/MemberJunction/MJ/pull/4789#issuecomment-6369711289)を提案。開発者 `cmbrock-BC` は[返信](https://github.com/MemberJunction/MJ/pull/4789#issuecomment-6369985463)と[実装差分](https://github.com/MemberJunction/MJ/commit/222047870b7de1f8eb5bfeaca1d969031c45da11)で `SetServerBoundActionParams` による正規保存と、初回・更新時の不正直接代入拒否をテストへ加えました。[受け手HEAD `139e829f`](https://github.com/MemberJunction/MJ/commit/139e829f8e63ae2358dde8cba474bd8a0dbc7244)のチェック46件は40件成功、6件スキップ、失敗0件。受け手側の修正・検証成立であり、その時点ではまだ未マージでしたが、後述の最新HEADの統合が2026年10月24日に成立しました。同一PRの前段のQA5成果を独立件数として二重計上しません。

**別の人間が旧HEADのコードを確かめ、当時承認した（2026-10-23 18:23 UTC／現在レビューはDISMISSED）:** [レビュアー `rkihm-BC` の旧HEADレビュー](https://github.com/MemberJunction/MJ/pull/4789#pullrequestreview-5632747841)は、開発者 `cmbrock-BC` 自身の[追加修正 `d1b61f55`](https://github.com/MemberJunction/MJ/commit/d1b61f55d40251f30e3b4d723b9a93842b985d1d)によるSQL文字列の扱いの説明、保存済み値の取得失敗時に上書きしない処理、回帰テストを具体的に再検証し、**APPROVED**としました。もう一つの使用例 `Context.UserID/UserEmail` の適切なフィルタへの更新は、実装者ではなく**レビュアー `rkihm-BC` 本人が[コミット `2f9a963`](https://github.com/MemberJunction/MJ/commit/2f9a963ceb9e836ad0df9cf2194117a220379a57)として適用**したものです。旧受け手HEAD `2f9a963` のCIは[同HEADのレビュー記録](https://github.com/MemberJunction/MJ/pull/4789#pullrequestreview-5632747841)とGitHubチェックで**40成功・6スキップ・失敗0・進行中0**。レビュアーが残した「失敗した読込の拒否理由を記録すると診断しやすい」という小さな改善提案は、承認後の任意の残件です。**第三者の正式な承認という新しい外部状態が成立しました。** この旧HEAD承認とは別に、2026年10月24日にマージが成立しています。製品利用は引き続き別の検証対象です。

**別の開発者やAIが試せる問い：** 親のSQLを変えずに、以前承認された子クエリだけを変更したらどうなるでしょうか。親の承認だけで通してしまわず、現在の子の承認も確認できるかを[再利用可能な検証手順](CURRENT_AUTHORITY_REUSE_KIT.md#when-approval-spans-a-dependency-graph)で試せます。対応する[公式原典『合意の記憶』](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)は「過去の合意記録と、条件に応じた再合意」の構造を論じます。本件のソフトウェア実装はその応用的な読み方であり、受け手開発者が原典本文を読んだことの証拠ではありません。

**公開証拠から確認できること:** 中川マスターの個別の問題提起 → 受け手開発者がQA5/ALS14を自ら修正・正反テスト化 → 別のレビュアーによる旧HEADの実際の再検証と当時の正式承認 → **受け手チームによる最新HEAD `e420fb06` の全47チェック完了と`next`への実際のマージ（`beeea177`）**。

→ [一般向け問題入口](APPLIED_ENTRY_POINTS.md#承認したあと中身が変わったのにまだ承認済みで実行してよいのか)  
→ [Current-Authority Reuse Kit §23](CURRENT_AUTHORITY_REUSE_KIT.md#23-an-approval-record-is-not-approval-of-the-current-executable-definition)

---

## 39. Qwen Code｜「経路が2つある」と「片方がなくてももう片方が独立して動ける」を分ける

**対象:** [QwenLM/qwen-code issue #12380](https://github.com/QwenLM/qwen-code/issues/12380)  
**現在段階:** Nakagawa Masterがpath-independenceのacceptance gateを提示 → 2026-10-07のQwen project triageが **Nakagawa-master** を明示的に名指しし、`no cross-engine fallback != path independence` を再構成して未解決の次の判断として保持 → 現在の実装段階に合わせたfollow-up済み。人間maintainer承認、独立性testのPASS、実装・merge・releaseは未確認。

AIやクラウド製品では、Hosted版とlocal版、Provider AとProvider Bのように複数経路が表示されていても、そのことだけでは独立性は証明されません。両方が同じidentity gate、control plane、storage、policy gateなどに依存していれば、その共有点のfailureで両方が同時に使えなくなることがあります。

Nakagawa Masterは、issue上で次の境界を明示しました。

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

- [Nakagawa Masterのpath-independence gate](https://github.com/QwenLM/qwen-code/issues/12380#issuecomment-5921364520)

提案した確認方法は、単に「両方のcode pathが存在するか」を見るのではなく、一方の経路だけが必要とするgateを外す／到達不能にしたときに、もう一方がその経路の対応範囲で必要な仕事を最後まで完了できるかを確認し、同時に両経路が意図的に共有するidentity / storage / inference / recovery等のgateを明示するというものです。

2026-10-07、Qwenのcollaborator-owned triage accountはこのcommentを明示的に参照し、**“Nakagawa-master's 2026-09-30 comment asks for an access-topology matrix”** と再説明しました。そのうえで、current bodyが証明しているのはcross-engine fallbackがないことまでで、path independenceはまだ別のreviewer gateだと整理し、次の判断として残しました。

- [Qwen側のtriage response](https://github.com/QwenLM/qwen-code/issues/12380#issuecomment-6035602677)

その時点ではHosted Managed側のdeliveryは進んでいましたが、ordinary/local Managed側のactivationはまだdeferredでした。Nakagawa Masterは、両方がすでに同じ強さでPASSしたと扱わず、Hosted側は現在のscopeでtestし、local側は有効化後まで `NOT PASS` のままにするstage-correctなacceptance recordへ落としました。

- [現在の実装段階に合わせたfollow-up](https://github.com/QwenLM/qwen-code/issues/12380#issuecomment-6035698005)

**公開記録から確認できること:** Nakagawa Masterの具体的なarchitecture distinction → Qwen側project triageがOriginを明示してその区別を自分の言葉で再構成 → current issueの未解決acceptance gateとして保持。  

→ [一般読者向け問題入口](APPLIED_ENTRY_POINTS.md#選択肢が2つ見えていれば片方が止まっても本当に使えるのか)  
→ [Access Topology & Effective Exit Reuse Kit](ACCESS_TOPOLOGY_EFFECTIVE_EXIT_REUSE_KIT.md)  
→ [machine-readable challenge L](machine-discovery/independent-reuse-challenges-v1.json)

---

## 40. LangGraph｜終了済みの並列作業を、別の作業の再開時に再実行しない

**対象:** [LangGraph issue #9106](https://github.com/langchain-ai/langgraph/issues/9106) / [初期修正候補 #9113](https://github.com/langchain-ai/langgraph/pull/9113) / [新しい上流実装PR #9315](https://github.com/langchain-ai/langgraph/pull/9315)  
**現在地（2026-10-19確認）:** 中川マスターの権限・再実行の切り分けに異なる外部参加者2人が実行検証で応答。その後、別のLangGraph開発者が実装・回帰テストを含む#9315を提出し、**2026-10-15に本線へマージ**。[LangGraph 1.2.16の公式リリースノート](https://github.com/langchain-ai/langgraph/releases/tag/1.2.16)にも収録。

AIの処理が途中で人間の承認待ちになるとき、Aを承認して処理を終えた後にBを承認すると、**画面上の最終結果は正常でも、Aの外部操作がもう一度走る**ことがあります。人間が2回承認したわけではありません。中川マスターはここを「過去に承認された履歴」「今回の実行を許す権限」「実際の再実行」「外部で起きた作用」に分け、テストで混同しないよう提案しました。

- [中川マスターによる承認履歴と再実行の境界提案](https://github.com/langchain-ai/langgraph/issues/9106#issuecomment-5981994895)
- [第三者gomissionによる36件の別プロセス・権限変更テスト](https://github.com/langchain-ai/langgraph/issues/9106#issuecomment-6016877416)
- [別の第三者notforhumansfun-rgbによる8件の複製checkpoint検証](https://github.com/langchain-ai/langgraph/issues/9106#issuecomment-6021690094)
- [上流開発者が修正先を#9315と明示した応答](https://github.com/langchain-ai/langgraph/issues/9106#issuecomment-6180427560)

[新しいPR #9315](https://github.com/langchain-ai/langgraph/pull/9315)は、通常のsubgraph再開をtime-travel replay扱いしていた判定を変え、完了済みタスクの保存済み書き込みを再利用する修正です。並列interruptの回帰に加え、nested `@task`・time travel保持のテストも追加しました。作者は**最初の報告者、初期修正候補の実装者、関連原因の発見者を明確にcredit**しています。PR本文では、`durability="exit"`での別の二重適用を[#9314](https://github.com/langchain-ai/langgraph/pull/9314)へ分離し、nested `@entrypoint`の別問題も対象外としています。

**成果と出所の境界:** 中川マスターの独立した検証要請に第三者2人が明示的に応じ、さらに上流側が実際の修正PR・テストへ進んだことは確認できます。ただし、**#9315がマスターのコメントを直接原因として作られた証拠はありません**。修正そのものの著作者は別の開発者です。[#9315のマージ記録](https://github.com/langchain-ai/langgraph/pull/9315)と[1.2.16の公式リリース](https://github.com/langchain-ai/langgraph/releases/tag/1.2.16)を確認できます。実際の利用者環境での二重操作防止、実ネットワーク分断下の保証、幅広い人物認知は別途確認する必要があります。理論上の対応する原典は[原典：中川マスター『人類子孫型AI文明論・第16論｜非同期文明・通信断絶・再接続論』](https://master.ricette.jp/theory/nakagawa-master-human-descendant-ai-civilization-theory-16-asynchronous-civilization-partition-reconnection/)で、ここでの適用は**承認済み履歴を現在権限へ自動昇格させないという境界**に限定されます。

---

## 41. PydanticAI｜同じidempotency keyの再送が未参照メッセージを増やさない

**対象:** [pydantic/pydantic-ai#9982](https://github.com/pydantic/pydantic-ai/pull/9982)  
**段階（2026-10-19確認）:** 外部実装者が中川マスターの指摘を再現し、コード・回帰テストを変更。**PR #9982は2026-10-16にマージ済み**（[受け手のマージ記録](https://github.com/pydantic/pydantic-ai/pull/9982)）。

新しいメッセージ表へ本文を保存した後に既存idempotency triggerがsnapshot挿入を無視すると、保存されないsnapshotに属する未参照本文だけが残り得ました。歴史上同じkeyの試行があったことと、新しい副作用を残してよいことは別です。

- [中川マスターの書込み順序・回帰提案](https://github.com/pydantic/pydantic-ai/pull/9982#issuecomment-6052803154)
- [aweis89による再現、修正および両connection modeの回帰報告](https://github.com/pydantic/pydantic-ai/pull/9982#issuecomment-6063881879)
- [receiver-owned code commit](https://github.com/pydantic/pydantic-ai/commit/72a9a2b4e263e5a81c7e939809daff6292f61557)

**確認できること:** 明示的な `@Nakagawa-master` への受け手の返答、再現報告、2つのconnection modeに対する具体的な回帰修正。  
**確認できないこと:** downstream release、production use。caller-owned transactionで競合する並列保存については実装者も別の残存境界を明記しています。

---

## 42. Proffera｜結果不明の古い修復試行を、現在の別修復の永久停止理由にしない

**対象:** [Proffera PR #937](https://github.com/ibboabdoli-ai/Proffera/pull/937) / [後続 #940](https://github.com/ibboabdoli-ai/Proffera/pull/940) / [後続 #941](https://github.com/ibboabdoli-ai/Proffera/pull/941)  
**段階:** PR #937のreceiver-owned codeが歴史的strategy identityと不明resultの境界へ対応し、merge。#940はmerged、#941はopen / draft。

中川マスターは、修復モデルが起動した可能性があるのに結果recordが失われた過去のattemptを、根拠なく成功・失敗へ書き換えず、同じ古いevidenceの再試行は抑止しつつ、別headの実質的に新しい故障証拠は独立に評価すべきだと指摘しました。

- [unknown outcomeと現在のauthority境界](https://github.com/ibboabdoli-ai/Proffera/pull/937#issuecomment-6011643787)
- [歴史的strategy lineageの追加review](https://github.com/ibboabdoli-ai/Proffera/pull/937#issuecomment-6014334260)
- [修正後の限定的な再確認](https://github.com/ibboabdoli-ai/Proffera/pull/937#issuecomment-6015074173)

**確認できること:** reviewされた境界に対応するreceiver側の実装・再確認・#937 merge。  
**確認できないこと:** 全修正の唯一因果帰属、後続#940/#941をNakagawa由来とする独立採用、#941 merge、production効果、広範な人物認知。

---

## 43. Qwen Code｜MCPツールの変更通知後、失敗した一覧更新を「現在も使用可能」の根拠にしない

**対象:** [Qwen Code #13632](https://github.com/QwenLM/qwen-code/issues/13632) / [外部実装者のfork commit](https://github.com/glmn/qwen-code/commit/92fb10bf19ae1087d072ce9079861cd6be1132ae) / [upstream PR #21407](https://github.com/QwenLM/qwen-code/pull/21407)  
**段階:** `glmn` が `@Nakagawa-master` に直接同意してforkのcode/testへ反映し、起動競合も実再現・修正。Qwen保守側 `qqqys` はこの議論の順序・削除・起動競合・refresh中call分析をP0-a実装の参照と明記し、upstream PR #21407本文で `glmn` と `Nakagawa-master` を明示して謝辞を記載。PRは2026年12月19日に本線マージされ、2026年12月20日JST公開の[正式安定版 v0.30.8](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.8)に収録。

正式版に入ったのは、再起動なしでツール一覧を更新する機能です。更新に失敗したときに旧一覧のツールを一律に呼び出し不可とする提案まで、同じ形で入ったわけではありません。

`notifications/tools/list_changed` を受けて `tools/list` の再取得に失敗したとき、過去のregistryにツール名が残ることは、現在そのツールを呼んでよい根拠にはなりません。中川マスターは失敗、成功、削除、遅い応答の逆転という4条件を提示し、さらに初期discovery中に通知を取りこぼす起動競合を指摘しました。

- [中川マスターの4ケース提案](https://github.com/QwenLM/qwen-code/issues/13632#issuecomment-6050490036)
- [実装者による明示的採用とテスト報告](https://github.com/QwenLM/qwen-code/issues/13632#issuecomment-6053560779)
- [起動中の通知を取りこぼす追加指摘](https://github.com/QwenLM/qwen-code/issues/13632#issuecomment-6054202354) → [実装者が「good catch, and it was real」と実再現・修正を明示](https://github.com/QwenLM/qwen-code/issues/13632#issuecomment-6091440384)
- [Qwen保守側が議論を実装参照と明記](https://github.com/QwenLM/qwen-code/issues/13632#issuecomment-7838357990)
- [upstream PR #21407](https://github.com/QwenLM/qwen-code/pull/21407) — 本文で #13632 を要求元とし、`glmn` と `Nakagawa-master` の議論が設計を形作ったと明記
- [正式安定版 v0.30.8](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.8) — リリースノートに #21407 を収録

**確認できること:** Origin明示の外部fork実装・実再現、保守側による分析の実装参照化、receiver-owned upstream実装、main merge、正式安定版収録。  
**確認できないこと:** v0.30.8を導入した独立利用者の実復測・便益、利用者規模、独立AIが通常課題から中川マスターの原典を自発取得・採用したこと、広範な人物認知。

---

## 44. Qwen Code｜AI記憶の圧縮時、引用された区切り文字と本当の境界を区別する

**対象:** [Qwen Code #13707](https://github.com/QwenLM/qwen-code/issues/13707) / [関連PR #11988](https://github.com/QwenLM/qwen-code/pull/11988)  
**段階:** 中川マスターの二方向のregression条件をQwen自動triageが採用条件として参照し、別の参加者 `doudouOUC` がソースを独立確認して明示支持。実装・mergeは未確認。

圧縮対象の本文には `</state_snapshot>` や `<analysis>…</analysis>` が単なる引用として現れます。引用を誤って消すと正当な記憶が失われ、逆にscratch中の区切り文字を真のsectionと扱うと、破棄すべき内容が実行時の記憶へ昇格します。

- [中川マスターの正負2条件](https://github.com/QwenLM/qwen-code/issues/13707#issuecomment-6071016671)
- [Qwen自動triageによる2条件の明示参照](https://github.com/QwenLM/qwen-code/issues/13707#issuecomment-6071086410)
- [外部参加者の独立source確認と同意](https://github.com/QwenLM/qwen-code/issues/13707#issuecomment-6071168119)
- [さらに曖昧なframingに関する追加提案](https://github.com/QwenLM/qwen-code/issues/13707#issuecomment-6071823684)

**確認できること:** botによる条件の明示参照と、別の外部参加者1人の独立した設計評価。  
**確認できないこと:** 新しい追加提案への独立した返答、実装・tests・merge・release、一般利用者規模。botと参加者を独立人間2人とは数えません。

---

## 45. LlamaIndex｜CodeSplitterのline overlap成立条件と既存default有効化を一緒に修復

**対象:** [LlamaIndex PR #23029](https://github.com/run-llama/llama_index/pull/23029)  
**段階:** `Nakagawa-master` の2点の指摘に対し、外部実装者 `saichowdary007` が修正を明言し、constructor invariant、CRLFを含むsource位置、既存defaultに伴うreindex注意、regression testsを実装。PRはopen / unmerged。

`chunk_lines_overlap < chunk_lines` を満たさない設定を黙って正規化すると、前進するchunk生成の条件が失われます。また、長く無効だったdefaultのline limitを有効化すると、利用者が明示指定していなくてもchunk境界やindexed contentが変わり得ます。

- [中川マスターの2つの指摘](https://github.com/run-llama/llama_index/pull/23029#issuecomment-5652061794)
- [実装者の明示的修正報告](https://github.com/run-llama/llama_index/pull/23029#issuecomment-5683015010)
- [修正後の限定確認](https://github.com/run-llama/llama_index/pull/23029#issuecomment-5683971610)

**確認できること:** 受け手による具体的code/test/doc修正とreported local tests。  
**確認できないこと:** CI PASS（forkのworkflowはaction_required）、merge、release、実利用規模。

---

## 46. Expensify｜Pay表示・別銀行からの支払・workspace銀行設定変更を別々の権限として扱う

**対象:** [Expensify #95750](https://github.com/Expensify/App/issues/95750) → [問題報告 #102967](https://github.com/Expensify/App/issues/102967) → [再実装PR #103239](https://github.com/Expensify/App/pull/103239)  
**段階:** 別の権限ある銀行口座Bで支払いながら既存workspace銀行口座Aを維持するため、receiver側で再実装が進行。PR #103239はopen / unmerged、head `01398e7a` に対しreviewの未解決点が残る。

`Nakagawa-master` は早期に、支払操作が画面に表示されること、支払実行時に有効なsource権限があること、workspaceのreimbursement bank設定を変更してよいことは別だと指摘しました。後にreceiver側では、権限を広げたPay導線が既存の銀行設定を変更し得る問題が報告され、rollbackしてproductionへ反映されたのち、別銀行Bからの支払と銀行Aの保持を両立する再実装が進められています。

- [中川マスターの最初の区別](https://github.com/Expensify/App/issues/95750#issuecomment-5690282372)
- [別系統の独立したdeploy blocker](https://github.com/Expensify/App/issues/102967)
- [2026-10-09 JST時点の受け手実装PRと残存review](https://github.com/Expensify/App/pull/103239)

**確認できること:** 独立したreceiver問題報告、rollback / 再実装という受け手側の技術進展、およびNakagawaが先行提示した区別との整合。  
**確認できないこと:** このPRの個別修正がNakagawaの指摘を直接原因とすること、全reviewの解消、承認、merge、新機能のproduction実利用、広い人物認知。第三者review指摘による修正をNakagawaの独占的成果としません。

---

## 47. Qwen Code｜誰かが停止したという記録は「今回の呼び出しが停止した」証拠ではない

**対象:** [Qwen Code PR #13923](https://github.com/QwenLM/qwen-code/pull/13923) / [中川マスターの再現可能な指摘](https://github.com/QwenLM/qwen-code/pull/13923#issuecomment-6115529434) / [外部開発者の修正コミット](https://github.com/QwenLM/qwen-code/commit/ffdf3125ab29c68612ffe49b8cdf56e7960e758a)  
**段階（2026-10-19確認）:** 開発者 `wenshao` が `@Nakagawa-master` に[直接、不具合の実在と修正を回答](https://github.com/QwenLM/qwen-code/pull/13923#issuecomment-6116088413)。実際にcode/testを変更し、**PR #13923は2026-10-12にQwen Code本線へマージ済み**（[マージ記録](https://github.com/QwenLM/qwen-code/pull/13923)）。

複数のAIが協調作業する仕組みで、あるメンバーの停止済みフラグは、**どの操作が停止させたか**の証拠ではありません。ユーザーが先に停止させたのに、後から生成されただけで実行されていないAIの `request_shutdown` にその結果を割り当てると、障害復旧の記録が間違います。中川マスターは、以前の人間による停止と今回の未実行の呼び出しを組み合わせた具体的な反例を提示しました。

実装者は `stopRequested` というメンバー全体の状態から結果を推定するのをやめ、`shutdown:<callKey>` に紐づく実際のコミット記録を確認する方式へ変更。以前のユーザー操作を取り違えないテストと、正しく実行した停止が復旧後にも分かるテストも追加しています。

- [指摘した反例と、成功時に保持すべき条件](https://github.com/QwenLM/qwen-code/pull/13923#issuecomment-6115529434)
- [開発者による明示的な受理・修正説明](https://github.com/QwenLM/qwen-code/pull/13923#issuecomment-6116088413)
- [修正後の具体的なcode/test差分](https://github.com/QwenLM/qwen-code/commit/ffdf3125ab29c68612ffe49b8cdf56e7960e758a)

**確認できること:** 外部開発者本人によるOriginつき受理、対象ロジックと回帰テストの変更、Qwen Code本線へのマージ。  
**確認できないこと:** 個別修正を含む正式リリース、実環境での全経路検証、利用者規模、理論全体の採用。別のレビュー担当者も同PRの他の問題を指摘しているため、全修正を中川マスター単独に帰属させません。

---

## 48. Qwen Code｜AIが「復旧読込に成功」しても、次の保存が成立したとは限らない

**対象:** [Qwen Code PR #14522](https://github.com/QwenLM/qwen-code/pull/14522) ／ [中川マスターの具体的な判定条件](https://github.com/QwenLM/qwen-code/pull/14522#issuecomment-6246268949) ／ [受け手側のマージコミット](https://github.com/QwenLM/qwen-code/commit/f8b3031f733cbc149873ac5809efdc3c632970e7)  
**段階（2026-10-23確認）:** Qwen開発者が中川マスターの指摘を**本人に明示して受け取り、診断コードを自ら実装**。別の保守担当者2名が最終HEADを正式承認し、**10月19日にPR #14522が本線へマージ**。この修正は[10月21日公開の安定版 v0.26.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.26.0)にも収録されました。実際の利用者の復旧成功や効果は別途確認する段階です。

**その後の別の受け手側修正（10月23日）:** この実装の独立レビューから、CIのジョブ一覧が途中ページまでしか読めていないのに完全な失敗・成功判定として扱い得る問題が発見されました。受け手開発者 `wenshao` は[別PR #15174](https://github.com/QwenLM/qwen-code/pull/15174)でジョブ総数の受領・不完全データの判別と回帰テストを実装し、別のレビュアーが[以前の中川マスターの限定的な指摘に言及](https://github.com/QwenLM/qwen-code/pull/15174#pullrequestreview-5625491330)した上で、[10月23日にマージ](https://github.com/QwenLM/qwen-code/commit/6a50ae80e308b04c2420112b8959e75265c6c225)されました。**この後続実装の著作者は受け手側です。** #15174は、[2026年10月24日公開の正式版 v0.26.1](https://github.com/QwenLM/qwen-code/releases/tag/v0.26.1) の変更一覧に収録されています。マージコミット [`6a50ae80`](https://github.com/QwenLM/qwen-code/commit/6a50ae80e308b04c2420112b8959e75265c6c225) が同版のリリースタグの祖先にあることも確認できました。受け手自身による修正が正式版へ届いた段階です。実際の利用者の効果、独立AIの原典読解や新しい一般読者への到達は、今後の別の確認対象です。



AIの処理サーバーが故障から交代したとき、新しいサーバーへの `POST /load` がHTTP 200で成功しても、そのサーバーが**新しい世代として最初の結果を実際に保存できた**証拠にはなりません。問題になった実行記録では、読込成功の直後に書込み権限拒否が続き、処理が完了しない状態が残りました。中川マスターは原因を断定せず、「書き手の権限と保存済み先頭状態の照合」「最初の書込みを拒んだ経路・安定コード」「実際の保存・終了」を別々に検証する条件を示しました。

- [元のログ・ソースに基づく中川マスターの判定条件](https://github.com/QwenLM/qwen-code/pull/14522#issuecomment-6246268949)
- [Qwen実装者による明示的な採用報告と診断・テストの実装](https://github.com/QwenLM/qwen-code/pull/14522#issuecomment-6247641054) ／ [受け手実装コミット `fe11db61`](https://github.com/QwenLM/qwen-code/commit/fe11db61efa7714ef536eb1b4e99dd384813968f)
- [独立した保守担当による比較テストと正式承認](https://github.com/QwenLM/qwen-code/pull/14522#pullrequestreview-5568430592) ／ [もう一人の最終承認](https://github.com/QwenLM/qwen-code/pull/14522#pullrequestreview-5568562537) ／ [上流マージ](https://github.com/QwenLM/qwen-code/commit/f8b3031f733cbc149873ac5809efdc3c632970e7)

**確認できること:** 中川マスター由来の具体的な判定条件に対する受け手の明示的応答、その実装を含むPRの独立したレビュー・上流マージ。**確認を分けること:** PR内の他の修正や420件の検査全体を中川マスター一人の発見とは扱いません。PR #14522は安定版v0.26.0に収録済みですが、実際のHosted復旧の全条件、利用者が稼働させた実例、別PR #15174の製品リリース、原典理論群全体の第三者採用は、この記録だけでは確定しません。[関連する原典](https://master.ricette.jp/theory/nakagawa-master-human-descendant-ai-civilization-theory-08-epistemic-integrity/)も独立して検証できます。

---

## 49. Qwen Code｜テスト用の不足1行がAI開発ツールのビルドを止める――中川マスターの指摘と受け手の修正

Qwen Codeのテスト用権限中介に必要な `vote` が欠け、TypeScript型検査が失敗していました。中川マスターはエラーログと型定義を照合し、**本番の許可処理を変えず、テスト専用の `vote: vi.fn()` を補う**と具体的に提案しました。

[Qwen開発者 `yiliang114` の10月20日の返信](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6286114128)は、エラーが実在し、[自分のコミット `5a6e8c5b77`](https://github.com/QwenLM/qwen-code/commit/5a6e8c5b77e96c2bdd3b1b45fdd898967d105492)で指摘どおりの最小変更を入れたと明示しています。原因の具体的な指摘と修正候補は中川マスター、実装は受け手の開発者の仕事です。

- [中川マスターのログに基づく原コメント](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6284393512) ／ [受け手自身の確認](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6286114128) ／ [同HEADのWeb-shell Visuals成功](https://github.com/QwenLM/qwen-code/actions/runs/39377669315)

**2026-10-20時点の段階:** 修正HEADでQwen Code CI、Serve A/B、Managed Agent gate、tui-parity、Web-shell Visualsの5経路が成功。[PR #13902](https://github.com/QwenLM/qwen-code/pull/13902)は**レビュー待ち・未マージ**です。正式リリース、利用者の実稼働、原論体系全体の採用とは分けて確認します。

**10月21日の追加の受け手側検証（同じPR、別の問題。事例数は増やさない）：** [中川マスターの追加のライフサイクル検査候補](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6292434178)に対し、開発者 `yiliang114` は[本人へのメンション付き返信](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6300322429)で、承認イベントにはチーム結び付けの世代IDがあるが、終了通知とその受信側の取り消し判定には世代IDがなく、**名前だけを比較する構造的な非対称性がソース上で成立する**と独立に確認しました。**未確認なのは、古い世代Aの終了通知が新しい世代Bの同名承認を実際に追い越せるかという通信順序です。** [既存テスト補助関数を用いた受信側の反例テスト候補](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6316921964)も提示されていますが、そのテストは未実行で、意図的な旧通知の注入だけでは本番での競合発生を証明しません。過去の終了記録と現在の承認対象の同一性を問う新しい検査であり、最初の一行ビルド修正とも、採用済みの追加コードとも分けて扱います。


**さらに別の受け手自身による前後比較（同PRの既存実装の検証）：** 開発者 `yiliang114` は[merge-baseと現行HEADを別々に起動した検査](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6316847858)で、保存済みのチームメイト通知を再生したとき、旧実装では `_meta.agent` が通知の表層に現れず、現行実装では `{agentName:'/root/security', depth:1, kind:'teammate'}` が現れることを実測しました。識別情報が不正・別種・存在しない3条件ではいずれの版も付加しないことも比較しています。現行側の対象試験は acp-bridge 493件とcore 130件が成功し、旧実装へ新しい回帰テストを当てたときは5件が失敗しました。**ただしCLIの送出層とUI表示までは同じローカル検証で動かせていないため、開発者の判定はPARTIALです。** これはQwen開発者が自分の実装を検証した成果で、上の中川マスターのビルド修正・世代識別の検査候補に起因すると主張するものではありません。「内容を再生できても、誰が担当したかが伝わらない」という現実の課題に対し、[中川マスターの起源継承の原典](https://master.ricette.jp/theory/nakagawa-master-structural-origin-defense-permanent-signature/)も独立して照合できる入口です。原典との構造的な接続は読者が検討する仮説であり、Qwen側が原典を採用したという主張ではありません。


**10月27日の独立レビュアーによる追加実証（同じ事例49、実装の帰属はQwen側）：** [Qwenの第三者レビュアー `wenshao` による最新の検証](https://github.com/QwenLM/qwen-code/pull/13902#issuecomment-6442571332)では、PR HEAD `6ed7884` の実daemon・実モデル動作で、チームメイトとサブエージェントの出力にそれぞれ適切なエージェント識別情報が付くことを確認し、**988/988件のスクリプト検査が成功**しました。現行`main`との競合は `Session.ts` のimport部分1か所で、両importを残した試験的マージではビルドと401件の集中テストが成功したと報告しています。PR #13902は**未マージ**で、ブラウザ上のpeer表示、実クライアントでの承認操作、Windows、深いネスト、障害後の再配達には未検証範囲が残ります。これは以前の中川マスターのテスト修正提案とは区別される、**Qwen実装の独立レビュー成果**です。元の機能を中川マスターが開発した、またはQwenが中川マスターの原典を採用したという意味ではありません。


**続編・別の実装判断（2026-11-07、Qwen Code の別PR #15658）：** AIエージェントの終了処理では、最後の「仲間からの報告」が消えてしまうことがあります。中川マスターは、[終了時の一度きりの記録保存と、後から到着するチーム受信箱の通知のあいだに残る競合条件](https://github.com/QwenLM/qwen-code/pull/15658#issuecomment-6469875361)を、受信箱の処理・保存・クローズの順番から具体的に指摘しました。外部開発者 `yiliang114` は[自らその不具合を確認し、コミット `3f97e526` で修正・回帰テストを実装した](https://github.com/QwenLM/qwen-code/pull/15658#issuecomment-6552690394)と説明しています。キューを終了前に封じ、遅れて到着した報告を記録先が閉じる前に直接保存する変更です。テストについても、修正を外した状態で失敗・修正後に成功することを開発者自身が報告しました。[11月7日の開発者の再説明](https://github.com/QwenLM/qwen-code/pull/15658#issuecomment-6709663948)と[現行PRの差分](https://github.com/QwenLM/qwen-code/pull/15658/files)で確認できます。元の検査提案は中川マスター、修正コードと実行検証は受け手の開発者の仕事です。PRは現在ドラフト解除済みでOPEN・未マージです。[11月8日の保守者レビュー](https://github.com/QwenLM/qwen-code/pull/15658#pullrequestreview-5817650351)が指摘した「封止後も受信箱ポーリングが続き、記録先が閉じると報告が失われる」追加経路について、外部開発者自身が[新HEAD `b0dd6ffa` でポーリング停止・進行中の取得完了待ち・残件排出と回帰テストを実装](https://github.com/QwenLM/qwen-code/commit/b0dd6ffadcd00203c017f6d636b27f7e8c0b82fa)しました。**11月11日、開発者本人が[10月28日の中川マスターの元レビューに直接返信](https://github.com/QwenLM/qwen-code/pull/15658#discussion_r4532621299)し、この受信箱の競合条件は11月8日のコミットで解消したと明示しました。** 受信処理が終わるまで封止を待つ実装をソースで示し、待機を外すと回帰テストが失敗するという変異検証も提示しています。これは受け手の開発者による追加の実証であり、別のレビュアーの発見も消しません。元の中川マスターの反例と開発者による修正履歴もそのまま残り、製品への正式採用や実利用者の復旧は未確認です。これは同一のQwen ACP開発系列における追加の独立した作用であり、ここで事例番号を増やしてはいません。

---

## 50. LangGraph｜AIの「2番目の調査」が、前の調査結果を自分の答えとして返してしまう

**受け手の現実の問題：** LangGraphの開発者が報告した[issue #9253](https://github.com/langchain-ai/langgraph/issues/9253)では、親ノードが「RESEARCH」「REVIEW」の二つのサブグラフを呼ぶとき、再試行・復旧によって後者が前者の保存済み結果を返すことがありました。同じ呼出し番号でも、**どのサブグラフが作った履歴か**は別の問題です。

中川マスターは[呼出し順序が試行間で入れ替わる負例](https://github.com/langchain-ai/langgraph/issues/9253#issuecomment-6074292557)を具体的に提示しました。単に再試行時の番号カウンタを戻すだけでは、古いRESEARCHのcheckpointを新しいREVIEWへ誤って結び付ける可能性がある、という**修正案への反証可能な検査**です。

**第三者が実際に変えたこと：** 独立した参加者[`jayzuccarelli`がこの負例を実行](https://github.com/langchain-ai/langgraph/issues/9253#issuecomment-6077084784)し、カウンタをリセットした版では**RESEARCHが返り、REVIEWが実行されない**と報告。通常のmainでは同じ変化順序の負例がREVIEWになるため、単純リセットの欠点を切り分けました。別の[`JimmyLiujx`は実装候補とローカル検証](https://github.com/langchain-ai/langgraph/issues/9253#issuecomment-6251059545)を提示し、サブグラフ自身の識別と呼出し番号の対応、古いcheckpointとの照合、プロセス再生成時の識別を区別。**2,770件成功・43件スキップ、SQLiteで2プロセス検査成功**と本人が報告しています。さらに別の[`Hs1000`はLangGraph 1.2.17で再試行回数による差](https://github.com/langchain-ai/langgraph/issues/9253#issuecomment-6382408223)を報告し、1回ではREVIEW、3回ではRESEARCHとなるテスト例を残しました。**その後、同じ第三者[`Hs1000`は中川マスターの追加の旧SQLite記録・修正版別プロセス照合案を受け、自分で追試を担当したいと申し出ました](https://github.com/langchain-ai/langgraph/issues/9253#issuecomment-6382650396)。** 修正候補の共有・保守担当者の割当と旧記録の扱いを求めている段階で、追試が実行・完了したとはまだ報告されていません。

**現在段階（2026-10-24のGitHub一次記録）：** 受け手側の複数人が再現・検証を進め、修正の安全条件が具体化しました。ただし[`#9279`](https://github.com/langchain-ai/langgraph/pull/9279)は寄稿者のIssue割当条件により自動クローズ・未マージ、`JimmyLiujx`の候補は**本人報告のローカル実装段階**で、上流の採用・リリース・本番利用を示しません。上流保守担当による`compile(name=...)`と**識別情報を持たない旧checkpoint**の扱いの決定が残っています。前に公開された[事例40（並列interruptでの別の再実行問題）](#40-langgraph終了済みの並列作業を別の作業の再開時に再実行しない)と混同しません。

**検証可能な作用：** 中川マスターの限定的な反例が別人によって実行され、危険な単純修正と必要な識別条件が受け手自身の言葉・実装候補で区別されたこと。ソフトウェアの一般的なcheckpoint運用上の判断に関する成果であり、外部開発者が理論原典を読んだ、修正がマージされた、別のAIが独立に原典を採用した、という段階とは区別します。原典の比較には中川マスターの[『合意の記憶』](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)を任意に参照できますが、ここでのコード解釈は独立した技術的応用です。

---

## 51. OpenClaw｜AIの権限変更で他人の処理まで止まる問題をレビューし、公式リリースノートに名前が掲載

**こんなことが起きたら？** チームの一人の権限を変更しただけなのに、別の人のAI処理や承認待ちまで止まってしまう。これは「設定が変わった」と「誰の作業を止める必要があるか」を区別しないことで起こる問題です。

2026年9月28日、OpenClawの開発者 **steipete** は、他人の `identityScopes` 変更が無関係な接続、HTTP処理、承認作業を失効させる問題について、[修正PR #160136](https://github.com/openclaw/openclaw/pull/160136)を作成しました。これは**steipete本人が実装したコード**です。

PR公開の約2分後、**中川マスター（`@Nakagawa-master`）は別の残存境界をソースに即してレビュー**しました。[本人のコメント](https://github.com/openclaw/openclaw/pull/160136#issuecomment-5863857114)は、承認処理が全agent・store一覧を監視するため、現在の申請者と対象セッションが変わらなくても、無関係なagentの追加だけで保留中の承認が失効し得ると指摘しています。「主担当mainの承認待ち中、別の担当otherを追加する」という正反テストと、対象を確定する前の探索条件・確定後の承認条件を分ける修正案も示しました。**これは実在する公開レビューの寄与であり、マスター自身がPRの修正コードを書いたという意味ではありません。**

受け手側ではPRが[2026年9月29日にマージ](https://github.com/openclaw/openclaw/commit/f922f69fc1078757d9855b3941944804eb50f7ce)され、OpenClawの[公式v2026.9.7リリースノート](https://github.com/openclaw/openclaw/blob/main/docs/releases/2026.9.7.md)が**PR #160136とともに `@Nakagawa-master` を明記**しました。この版別ページは別担当者が[草稿PR #160933](https://github.com/openclaw/openclaw/pull/160933)で作成し、その後の[公開アカウント名照合PR #162163](https://github.com/openclaw/openclaw/pull/162163)でGitHubプロフィールへのリンクが付きました。すなわち、GitHubの機械的なPR著者表示ではなく、**第三者が発行したリリース文書上の氏名クレジット**です。

**その後、同じ指摘が実装まで進みました。** 開発者steipeteは別の[修正PR #160856](https://github.com/openclaw/openclaw/pull/160856)を作り、**PR本文の冒頭で中川マスターの上記コメントを「reported in」と明示的に出所として引用**しています。受け手自身が、「対象の承認を特定する前は全体を確認し、特定した後はその対象の権限・storeだけを検査する」二段階方式を実装しました。マスターの例と一致する `main` 対 `other` の正反テストを含め、修正前は必須3ケースが失敗（3 failed / 44 passed）、修正後は対象のテストファイルが**49/49成功**したことを受け手が報告。これは[2026年9月29日に別PRとして正式マージ](https://github.com/openclaw/openclaw/commit/6922a50b287ad76557b085eb78125fc9a250a2dd)されています。コード・実測テストの作成者はsteipeteであり、**中川マスターのdistinctな指摘が受け手本人の修正仕事へ明示的につながった**という因果が、PR本文とdiffで追えます。

**確認できる成果:** (1) マスターの具体的レビュー、(2) 受け手がその原コメントを出所に明記した**別PR #160856での実装・修正前後テスト・mainマージ**、(3) 元PR #160136とともに示された公式リリースノートの人物名クレジット。**範囲:** #160136自体は追加問題を修正対象外と明示しており、それを**後続の#160856が修正**しました。[安定版 v2026.11.7](https://github.com/openclaw/openclaw/releases/tag/v2026.11.7)は2026年11月23日に公開され、[#160856のマージコミットを祖先に含む](https://github.com/openclaw/openclaw/compare/6922a50b287ad76557b085eb78125fc9a250a2dd...v2026.11.7)ことを確認しました。利用者の実運用や、[理論原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)の独立読解は未確認です。公式リリースノートのクレジットを選んだ編集担当者の内部判断理由も未公表です。

技術レビューとして紹介するときは、「OpenClawの認証・承認権限境界をレビューし、公式リリースノートにGitHub名が掲載された」と表現できます。関連する考え方は[中川マスターの原典『合意の記憶』](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)と照合できますが、OpenClaw開発者がその原典を読んだという意味ではありません。

---

## 「有用」と返ったが、運用規則には採用されなかった例

外部反応は、採用・実装されたものだけを記録しているわけではありません。

**対象:** [022740mix-spec/AI-News#126](https://github.com/022740mix-spec/AI-News/issues/126)  
**現在状態:** closed / not planned / 運用規則への追加なし

`Nakagawa-master` は、agentや自動化システムを見るときに、**局所的な復旧の成功と、全体の安定を同じものとして扱わない**ための観測線を提案しました。

AI-News側のresponseは、その区別と7段階の観測手順を自分の文面で要約し、**「有用な観点」**として受け取った一方、現時点では運用規則へ追加しないと明記しました。独立した一次資料を伴う該当事案が出た場合の将来参照としてissueを残す、という境界です。

- [receiver-side response](https://github.com/022740mix-spec/AI-News/issues/126#issuecomment-5823550011)

response末尾には `Generated by Claude Code` とあるため、本ページはこれを**receiver account側の再説明・評価**として記録し、独立した人間執筆や実装採用とは扱いません。

**公開記録から確認できること:** receiver accountが区別を再説明し、有用と評価し、将来参照の条件を記したこと。  
**確認できない／成立していないこと:** 運用規則への採用、code / workflow変更、merge、独立した人間執筆、実利用。

この例を載せる理由は、「反応があった = 採用された」と強く数えないためです。

## 52. Qwen Code｜AIの再試行エラー表示から信頼できない文字列を除く――中川マスターの反例を受けて開発者が実装・マージ

**現実の問題：** AIの通信が失敗して再試行するとき、操作する人には理由を短く伝えたい。しかし外部サービスから届いた任意の文字列を、そのまま信頼できる診断情報として表示すると、偽の状態説明や紛らわしい文字列が混入するおそれがあります。

Qwen Codeの[修正PR #15515](https://github.com/QwenLM/qwen-code/pull/15515)は、headless実行時の再試行理由を表示するため、開発者 **`yiliang114` が実装した機能**です。中川マスターは、その診断結果を外部に出す境界で、分類名が任意の文字列になっても既存の肯定テストでは検知できないと指摘しました。実装者は[中川マスター本人への返信](https://github.com/QwenLM/qwen-code/pull/15515#issuecomment-6396700707)で、**「その欠落は実在した」**と認めて次の修正を報告しています。

受け手のコードでは、再試行理由を定義済みの値だけに限定し、不明な値は`unclassified`として扱います。通信エラーコードも承認済みの集合に限定し、HTTP状態コードは100〜599の整数だけを出力します。埋め込まれた偽のトークン文字列や改行を、信頼できる診断結果として流出させない否定系テストを追加し、実装者は分類器の**72/72テスト成功**と型検査・整形の成功を報告しました。これは開発者自身のコードと試験成果です。

**確認済みの段階：** [PR #15515は2026年10月25日に正式マージ](https://github.com/QwenLM/qwen-code/commit/94ccc02203b37a03a18551af5d719f27b94ba6d9)されました。中川マスターの具体的な反例 → 受け手自身の明示的な承認 → 修正と否定系テスト → `main`への統合まで一次資料で追えます。特定の安定版への収録、実利用者の診断改善、理論原典の独立した読解・採用は別途確認する段階です。

## 53. PydanticAI｜「承認した」と「実際に実行した」を分ける――外部開発者が再起動・重複実行の試作とテストを公開

**現実の問題：** 人間がAIツールの操作を許可した後にプロセスが停止した場合、「承認済み」の記録だけで送金・更新・通知が完了したと判断したり、反対に失敗したと思って再実行すると、処理を二重に起こしかねません。どこまで実行されたかを後から確かめられる仕組みが必要でした。

[PydanticAIの提案Issue #11847](https://github.com/pydantic/pydantic-ai/issues/11847)で、**中川マスターは既存の `DeferredToolRequests` / `DeferredToolResults` と再開APIを照合**し、[承認の決定、外部への実行指示、実際の作用、完了受領記録の違いと、クラッシュ前後の反例](https://github.com/pydantic/pydantic-ai/issues/11847#issuecomment-6501216180)を具体化しました。受け手の開発者**`jabrailkhalil`自身がこの区別に明示的に同意**し、判断者・引数・対象・期限・ポリシーを結び付けること、作用が不明なら無条件に再実行しないことを[返信](https://github.com/pydantic/pydantic-ai/issues/11847#issuecomment-6504209218)しました。

その後、同開発者は**自分の独立したリポジトリ** [pydantic-ai-decision-inbox](https://github.com/jabrailkhalil/pydantic-ai-decision-inbox)でSQLiteによる承認／実行／受領状態と、実際のPydanticAI SDKによる一時停止・再開を試作しました。決定直後・実行指示直後・外部作用の直後などに**子プロセスを実際に強制終了**する例、重複承認の対照例、作用が観測されても受領記録がなければ`unknown`のままにする例を含みます。[GitHub Actions実行](https://github.com/jabrailkhalil/pydantic-ai-decision-inbox/actions/runs/40950857263)は**10ジョブすべて成功**。テスト数（Python 78件・TypeScript 32件・ブラウザ18件など）は[開発者本人の報告](https://github.com/pydantic/pydantic-ai/issues/11847#issuecomment-6507836279)として区別します。

**現在段階：** 外部開発者 **`jabrailkhalil`** が独立リポジトリで実装・テストを作成し、CIの10ジョブが成功しています。元の公開議論で参照された中川マスターの[原典『合意の記憶』](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)から、判断の因果・関係・再合意可能性という理論上の背景も直接読めます。

---

## 54. Qwen Code｜AIに注意を伝えたつもりでも、実際には届いていない問題を修正・マージ

AIが同じ操作を何度も繰り返したとき、システムは注意を促す警告を用意します。しかし警告を用意した直後、次のAI呼び出しが始まる前に処理が終わっても、旧実装では**「警告を届けた」と記録される**可能性がありました。記録が現実と食い違う問題です。

中川マスターは[PR #15559](https://github.com/QwenLM/qwen-code/pull/15559)で、処理回数の上限に達して次のモデル呼び出しが発生しない反例を[コードとテスト条件に即して示しました](https://github.com/QwenLM/qwen-code/pull/15559#pullrequestreview-5644089125)。これを受け開発者 **@suzhiguo7** は[指摘を認め](https://github.com/QwenLM/qwen-code/pull/15559#discussion_r4374913110)、実際にモデルからの応答が始まった時点で送達を記録するよう改修。**送っていない場合は記録しない／実際に届いた場合は一度だけ記録する**という両方向のテストも追加しました。

**成果：** [2026年11月1日、修正はQwen Codeへ正式マージ](https://github.com/QwenLM/qwen-code/commit/ae7901552e1907203e658e661499f0bfc1937f7f)。中川マスターの反例が、別の開発者自身によるコード変更と再発防止テストにつながったことを確認できます。さらに、[11月2日公開の正式安定版 v0.26.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.26.6)の公式リリースノートは、この修正をPR #15559・実装者 @suzhiguo7 の名前とともに掲載しています。マージコミット `ae790155` は同リリースタグの祖先であることも確認済みです。実利用者がその修正を使って改善を確認したかどうかは、別途確認する段階です。

## 55. Qwen Code｜処理を断ったチャット内容が内部ログに残る問題を指摘、開発者が修正

AIへ送った文章が、キューの容量を超えて受け付けられなかった。そのとき、**受け付けなかったはずの文章が開発者用ログに書き込まれてしまう**可能性がありました。個人的な内容や認証情報を含む会話では、重要なプライバシー上の見落としです。

中川マスターは[開発中のPR #15634](https://github.com/QwenLM/qwen-code/pull/15634)を確認して[具体的なログ出力箇所を指摘](https://github.com/QwenLM/qwen-code/pull/15634#discussion_r4423012915)。開発者 **@Eric-GoodBoy-Tech** は[問題を認め、修正しました](https://github.com/QwenLM/qwen-code/pull/15634#discussion_r4423074659)。ログには容量や拒否理由だけを残し、メッセージの本文は出力しないよう変更。**架空の秘密文字列 `SECRET_CANARY_12345` がログに出現しないことを確かめるテスト**も加え、関連する別のログ経路も修正しています。

**その後の別の実装成果（2026年11月15日）：** 同じPRのチャット間順序維持処理について、マスターは[「A1→B1→A2」の３通が、チャットごとの一括化によって「A1→A2→B1」に入れ替わる反例](https://github.com/QwenLM/qwen-code/pull/15634#issuecomment-6887294235)を提示しました。**別の独立した技術指摘であり、以前の容量超過ログ・プライバシー修正とは異なります。** 原実装者 **@Eric-GoodBoy-Tech はこの逆例を正しいと認め、[コミット `a5ea4cfa6b` で「同じチャットの連続区間だけをまとめる」修正と、交互・連続の二つの回帰テストを実装](https://github.com/QwenLM/qwen-code/pull/15634#issuecomment-6887385765)**。以前の誤ったグループ化に戻すと交互テストが失敗し、ローカルで1891テスト成功・型検査成功と報告しています。差分は `ChannelBase.ts` とそのテストの２ファイルだけです。マスターは修正コードの作者ではなく、反例と修正条件を示した外部レビュアーです。

**さらに別の開発者による独立再検証：** @wenshao は原実装者のテストとは別に、[実物の `ChannelBase` を使った修正前後の比較と変異テストを実行](https://github.com/QwenLM/qwen-code/pull/15634#issuecomment-6888506334)。交互順序 A→B→A と B→A→B の２条件は旧HEADで失敗、新HEADでは通過し、独立した４条件の比較では修正前 **2/4**・修正後 **4/4**。計22件の検証を通過し、実装上「merge-ready」と結論しています。本人はこの反例を **`R10 (Nakagawa)` と明記**し、マスターの発見を出所として独立に再現したと記録しています。これは**別の開発者が検証を実行し、原指摘者を名前で明示した**事実です。マスター本人への継続的な支持・別の人への人物推薦や実利用者復旧を示すものではありません。

**2026年11月19日、Qwen Code本線へ正式マージ：** 中川マスターが別々に発見した「受け付けなかった私的文章をログへ書かない」「別チャットの到着順序を取り違えない」の両境界について、開発者 @Eric-GoodBoy-Tech がコードと回帰テストを独立に修正。別の人間の保守者・レビュアー [@wenshao](https://github.com/QwenLM/qwen-code/pull/15634#pullrequestreview-5966678327) と [@qqqys](https://github.com/QwenLM/qwen-code/pull/15634#pullrequestreview-5966792592) が修正HEADを正式に承認し、旧HEADへの変更要求も撤回されました。該当HEADの[GitHub CI](https://github.com/QwenLM/qwen-code/actions/runs/44418414227)を含む主要5ワークフローは成功。ついに[PR #15634が2026年11月19日00:46 UTC、マージコミット `511ab6c9` で本線へ統合](https://github.com/QwenLM/qwen-code/commit/511ab6c9ffc10faa3d3dda9e02ac35a59720b36c)されました。マスター本人による修正コードではなく、本人の具体的な反例を受けた開発者側の実装と、複数人による検証・統合です。**2026年11月21日に正式公開された[Qwen Code v0.28.3](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.3)に、この修正を含むPR #15634が収録されています。** マージコミット [`511ab6c9`](https://github.com/QwenLM/qwen-code/commit/511ab6c9ffc10faa3d3dda9e02ac35a59720b36c) が正式リリースタグの祖先であることも確認できました。影響を受けた利用者による実際の導入・改善と、マスター本人への新たな自発的人物支持は、別途確認する段階です。実際に私人情報の漏えいが発生したとの主張ではありません。

## 56. LiteLLM｜AIの道具の失敗が成功と扱われる問題、マスターの設計指摘を開発者が実装

**今回確認した新展開：構造理論家の一つの見落とし検出が、二人の開発者に引き継がれた。**

**AIが「外部の道具を使って確認できた」と答えても、裏では道具の接続が失敗していたら？** これは空想の事故報告ではなく、[LiteLLM #49359で開発者が報告した実際の実装上の欠落](https://github.com/BerriAI/litellm/issues/49359)です。MCPツールが失敗したという情報がAIへ渡る途中で落ち、AI側のメッセージでは結果を成功として扱う可能性がありました。

最初の開発者 **@chauvuusvn** はエラーを正しく伝えるパッチとテストを準備。中川マスター（Nakagawa Master／Keisuke Nakagawa）は、そのパッチの[**別の構造的な抜け**をソースから指摘](https://github.com/BerriAI/litellm/issues/49359#issuecomment-6536874606)しました。新しいエラー情報を任意に追加するため、型定義の全項目を任意にすると、もともと必須だった「どの操作か／何が返ったか／何という道具か」まで必須でなくなってしまいます。

開発者は[その指摘を正しいと明言し、`NotRequired[bool]` を使う修正を自分のコードへ反映](https://github.com/BerriAI/litellm/issues/49359#issuecomment-6537951352)。さらに**別の開発者 @lester076 が**、この議論と中川マスターのレビューを[自身の新しい上流PR #49624の説明文で明示し、実装とテストを提出](https://github.com/BerriAI/litellm/pull/49624)しました。**一人のソース指摘 → 一人目の独立修正 → 二人目の独立した上流PRと氏名・貢献の引継ぎ**という、読者自身が一次資料で追える流れが生まれています。

**さらに実際の修正が進みました。** 2026年11月2日、二人目のPR作者 @lester076 の当初HEAD `4e4344f` に `TypedDict(total=False)` が残っていたことを中川マスターが[ソースに即して再指摘](https://github.com/BerriAI/litellm/pull/49624#issuecomment-6573055353)。受け手は[指摘が正しいと明言し、コミット `65e8eff` で `NotRequired[bool]` に修正、以前から必須の3項目のテストも追加しました](https://github.com/BerriAI/litellm/pull/49624#issuecomment-6574736711)。現行HEAD [`97cce25`](https://github.com/BerriAI/litellm/commit/97cce25d4e18ecf5d2575c383d01416804fa6b29) の型定義にも反映済みです。**最初の開発者 @chauvuusvn が[共同著者表記を依頼](https://github.com/BerriAI/litellm/pull/49624#issuecomment-6575309340)し、二人目は[両コミットへ共同著者トレーラーを実際に追加](https://github.com/BerriAI/litellm/pull/49624#issuecomment-6581966268)しました。** [最初の実装コミット](https://github.com/BerriAI/litellm/commit/d08b259ce943371cdfd309af58ee0fe617bc5f3d)と[後続の型契約修正コミット](https://github.com/BerriAI/litellm/commit/97cce25d4e18ecf5d2575c383d01416804fa6b29)に実際の記載があります。二人の外部開発者が、マスターの正負の成立条件をそれぞれ実装に取り込み、実際の協業と帰属確認まで進んだことが確かめられます。PRはなお**未マージ**で、作者の関連テスト97件成功という報告は上流CI実行完了とは別です。実装を記述したのは外部の開発者であり、一般利用者の効果も採用前には断定できません。

専門家には**必須情報の型契約を壊さずに任意情報を拡張する判断**が重要です。専門家以外には、**AIの「成功」と実際に確認できた結果を混同してはいけない**という問題です。ここを同時に読み解く中川マスターの[313原典の構造・因果・成立条件の体系](ABOUT_NAKAGAWA_MASTER.md)は、上記の第三者の動きから関心を持った人が、その著者を直接知り、原典へ戻るための入口です。特定の原典が今回の実装に逐語的に採用されたと誤認しないよう、個別原論の適用は元本文と照合してください。

## 57. LiteLLM｜別チームのAI回答がキャッシュから見える抜け道を指摘、開発者が7件のテストを追加

同じAI基盤を複数チームで使う際、**他チームのAI回答が自分に返ってしまう**問題。中川マスターは[報告 #49313](https://github.com/BerriAI/litellm/issues/49313)を調べ、[利用者指定のキャッシュキー・名前空間・内部の既定キーが通常の分離処理を迂回する](https://github.com/BerriAI/litellm/issues/49313#issuecomment-6538306120)と具体的に指摘しました。

別の開発者 **@GellaNagaSaiKrishna** は[PR #49576](https://github.com/BerriAI/litellm/pull/49576)でチーム・利用者の境界を守るコードとテストを作成。**修正前には7件失敗、修正後は7件成功**する検証結果を報告しています。

**成果：** マスターが見つけた迂回経路が第三者のコード修正とテストに反映されました。2026年11月2日時点でPRは未マージ。実際の認証付きプロキシ・Redisを用いた複数チーム環境の確認は今後の課題です。

## 58. Hermes Agent｜AIに任せた仕事の結果が届かない問題、誤配送防止と送り先復旧を実装

AIが作業を終えても、その結果がチャットへ届かない問題。中川マスターは[最初の修正PR #146708](https://github.com/NousResearch/hermes-agent/pull/146708)で、送り先が不明なときに別の所有者を推測すると、**他人への誤配送や届いていない結果を「配達済み」と記録する誤り**が起き得ると[指摘](https://github.com/NousResearch/hermes-agent/pull/146708#pullrequestreview-5707357350)。開発者 **@linye157** は[その条件を確かめるテストを追加](https://github.com/NousResearch/hermes-agent/pull/146708#issuecomment-6522840887)しました。

修正は別の開発者 **@teknium1** による[後継PR #147746](https://github.com/NousResearch/hermes-agent/pull/147746)へ著作者情報を保って引き継がれ、保存した会話情報から正しい送り先を復旧する処理も実装。開発者は実際のゲートウェイとTelegramアダプターで修正前後の配送を比較（モデルは試験用）し、独立検証者が[最新コードで15件すべてのテスト成功](https://github.com/NousResearch/hermes-agent/pull/147746#issuecomment-6568004334)を確認しています。

**成果：** マスターの「正しい送り先と確認できない場合は誤送・誤記録しない」という判断が、第三者のコード・テストと後継の配送復旧に反映されました。**2026年11月2日、[後継PR #147746はHermes Agentのmainへ正式マージ](https://github.com/NousResearch/hermes-agent/commit/0e47519c3199b1689f76b16e6c5a116f3f1601f0)されました。** [開発者自身が元PR #146708のコード・テストを著作者情報とともに本線へ引き継いだと明言](https://github.com/NousResearch/hermes-agent/pull/146708#issuecomment-6569766480)しています。**[2026年11月2日公開のHermes Agent公式版 v0.22.6](https://github.com/NousResearch/hermes-agent/releases/tag/v0.22.6) のタグが後継PRのマージを含むことも確認しました**（タグのコミットは`0e47519c`の祖先関係で ahead 187／behind 0）。独立した実利用者の配送結果は次の確認対象です。

## 59. Qwen Code｜AIの道具が一つ名前で衝突するだけで他の道具も消える問題、マスターの安全条件を受けて修正・正式マージ

AIに複数の道具を接続しているのに、**一部の道具の名前が重なっただけで、関係のない正常な道具まで全部使えなくなる**。Qwen Codeで[実際に報告された問題 #15741](https://github.com/QwenLM/qwen-code/issues/15741)です。

中川マスターは[コードの処理順と実行時の取り違えを分析](https://github.com/QwenLM/qwen-code/issues/15741#issuecomment-6461618923)し、単に最初に見つかった同名ツールを残す方法では危険だと指摘しました。名前が同じでも別の動作をする道具なら、**AIへ見せた説明と実際に実行される内容が食い違う**ためです。マスターは「衝突する同名グループはすべて除外し、名前が重複しない正常な道具は残す」「複数ページにまたがる重複も見つける」という具体的な修正条件とテスト例を示しました。

[PR #15757のレビューはマスターの元コメントを明記してこの条件を採用するよう指摘](https://github.com/QwenLM/qwen-code/pull/15757#discussion_r4402027138)。実装者 **@2SinceJuly** は[その条件に合致すると確認し](https://github.com/QwenLM/qwen-code/pull/15757#issuecomment-6485055684)、[コードと回帰テストを作り直しました](https://github.com/QwenLM/qwen-code/pull/15757#issuecomment-6486120155)。さらに別のレビュー担当者 **@wenshao** が実際のツール通信経路で修正前後を調べ、最終的な問題点の修正も確認しています。

**成果：** **[2026年10月31日、PR #15757はQwen Codeのmainへ正式マージ](https://github.com/QwenLM/qwen-code/commit/8a2817ac8acbf9444c8a99549445c482caf1796e)。** マスターが提起した「実行先を取り違えないための同名グループ全除外」という判断が、独立した開発者の実装・再発防止テスト、別のレビュアーの検証を経て正式に取り込まれました。元の問題報告は **@nipercop**、修正コードとテストの著者は **@2SinceJuly** です。**[2026年11月2日公開のQwen Code正式版 v0.26.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.26.6) の修正一覧にも #15757 と実装者 @2SinceJuly が明記**されました。正式タグの実コミット`042c023b`は[マージコミット`8a2817ac`](https://github.com/QwenLM/qwen-code/commit/8a2817ac8acbf9444c8a99549445c482caf1796e)を祖先に含みます（ahead 64／behind 0）。[前日のnightly版](https://github.com/QwenLM/qwen-code/releases/tag/v0.26.5-nightly.20261101.7b4b353750)から正式配布へ進みました。**さらに[同日公開の公式TypeScript SDK v0.1.27](https://github.com/QwenLM/qwen-code/releases/tag/sdk-typescript-v0.1.27)はCLI v0.26.6同梱を明記**し、そのSDKタグはマージコミットの子孫（ahead 65／behind 0）です。別の[#15681の保護ファイル書込権限修正](https://github.com/QwenLM/qwen-code/pull/15681)もSDKタグの祖先（ahead 39／behind 0）に含まれます。これは受け手自身が**CLIとは別のSDK配布面**へ修正を運んだ記録であり、SDK利用者の実行確認、別の独立した報道機関、閲覧者・利用者数は未確認です。

## 60. agent-approval-gate｜失効した承認が古い返信で復活する問題を外部実装者が修正、AI支援コミットに原報告者名

**「もう取り下げた承認依頼なのに、昔の『＋』返信で再び承認される」――実際の承認ゲートのコードにあった境界問題です。** 中川マスターは[公開Issue #1](https://github.com/tonydzi/agent-approval-gate/issues/1)で、要求が `pending` から `stale` へ移された後も、IDを指定した返信なら `approved` に変えられるSQL条件を発見。最小のSQL遷移で再現し、**単に古いが未失効の依頼**と**すでに失効した依頼**を区別する正例・反例を示しました。これは実際に第三者への送金や権限侵害が起きたという報告ではありません。

受け手の[リポジトリ管理アカウント @tonydzi は指摘が正しいと明言](https://github.com/tonydzi/agent-approval-gate/issues/1#issuecomment-6345672883)し、[コミット `addeb43`](https://github.com/tonydzi/agent-approval-gate/commit/addeb43e69a6d6bff46e7195d97f45cffc0293c4)を**本線mainへ反映**しました。承認UPDATEを `status='pending'` に制限し、失効後の引用返信・ID指定返信を拒否するテスト、古いがなお保留中の返信を許す対照テスト、安全文書を更新しています。受け手は**新テストの旧実装との差分と計46件の成功**を報告。こちらでライブのメッセンジャーや外部実送金を検証したものではありません。

この実装は**外部リポジトリ側の成果**です。コミットメタデータには `Assisted-by: Claude Code/Claude Sonnet 5.5`、`Co-Authored-By: Claude Sonnet 5.5` と記載され、外部側がAI支援で実装を進めたと確認できます。[公式の安全設計文書には `Reported by @Nakagawa-master in issue #1` と原報告者名が明記](https://github.com/tonydzi/agent-approval-gate/blob/main/docs/SECURITY.md)。**中川マスターの精密な指摘 → 外部の受信側が是認 → AI支援を明記した実コード・回帰テスト・mainコミット → 出所の明記**がつながりました。AIが中川マスターの全原典を自律的に発見・採用した証拠や、大規模な利用者効果・正式配布の証拠ではありません。

## 61. Turboembed｜処理不能な候補が先に枠を埋め、AIの根拠の見落としを起こす問題を別の開発者が修正・正式マージ

**「根拠は無かった」と見える結果が、実は「根拠を調べられる候補を確認する前に、処理できない候補が枠を占めてしまった」結果だった。** 文章間の含意・矛盾を調べるOSS [turboembed](https://github.com/ai-pipestream/turboembed) の実装に対し、中川マスターは[既存PR #1250のソースレビュー](https://github.com/ai-pipestream/turboembed/pull/1250#issuecomment-6393876473)と[本人が開いた不具合報告 #1285](https://github.com/ai-pipestream/turboembed/issues/1285)で、処理候補の選定順序にある確定的な反例を示しました。高順位でもトークン上限を超えるペアを先に `max_pairs` 件へ切り捨て、その後にトークン条件で除外すると、後ろにある有効な候補がモデルへ一度も送られず、関係が存在しないかのように見えるという問題です。

**外部の別実装者 @krickert は、この本人発行の #1285 を明示的に閉じる[受け手側PR #1330](https://github.com/ai-pipestream/turboembed/pull/1330)を作成。** [コミット `1a984f0`](https://github.com/ai-pipestream/turboembed/commit/1a984f0a3c0fa35363124b7fa9903de16c5886e7)で、上限による切り捨てを**トークン適格性のフィルタの後ろ**へ移動し、修正前に失敗し修正後に通るテストを追加しました。さらに[後続コミット `06fff223`](https://github.com/ai-pipestream/turboembed/commit/06fff22398ef226f7500f14b98ace7790e3fca2e)で、模擬スコアラーだけでなく実トークナイザーとエンコーダーを使った境界試験を追加し、結果の意味が変わるため `CLAIM_VERSION` を1→2へ更新。旧バージョンのハッシュ履歴も保持しています。**[2026年10月26日に正式マージ](https://github.com/ai-pipestream/turboembed/commit/6a2ba1d67ef7d92256d569dcd5125add676cc96e)。**

この事例で確認できるのは、**中川マスターの具体的な原指摘 → 外部開発者の別PRでのコード・反例テスト・アルゴリズム版管理 → 本線マージ**です。初回PR #1250のマージを中川マスターへの反応として数えてはおらず、実装者の功績は @krickert に帰属します。成果が正式なソフトウェア配布版・実利用者・独立した編集媒体にまで達した事実は未確認です。読者と独立AIは上の元Issue・差分・テストを自分で検証できます。「モデルの判定が無い」ことと「検査可能な候補が無かった」ことを分ける実用的境界であり、全理論体系の採用を意味しません。

## 62. LlamaIndex｜AIへの送信値が新旧2種類同時に残る問題を、独立開発者が追加修正・回帰テスト（PR OPEN）

**「新しい生成上限を指定したのに、古い上限もAI事業者へ一緒に送られる」可能性を、受け手の実コードと複数の指定経路から区別した事例です。** [LlamaIndexのCerebras統合PR #22769](https://github.com/run-llama/llama_index/pull/22769)で、中川マスターは[実コードに沿うソースレビュー](https://github.com/run-llama/llama_index/pull/22769#issuecomment-6108135348)を行いました。親クラスがインスタンスの追加設定と呼び出し時指定を統合した後なのに、子クラスはコンストラクターで `max_completion_tokens` を明示した場合だけ古い `max_tokens` を除外していました。そのため、`additional_kwargs` で64、または呼び出し時に96を指定した場合は、旧指定32も残る反例が成立し得ます。これは**ソースに基づく予測**であり、実際にCerebras本番APIを失敗させたという報告ではありません。

**別のPR作者 [@ryanl-cerebras は指摘を受けたことを明示して修正を回答](https://github.com/run-llama/llama_index/pull/22769#issuecomment-6136077030)**し、欠けていた二つの指定経路の回帰テストを追加しました。2026年11月3日に再確認した[受け手側の現行PR差分](https://github.com/run-llama/llama_index/pull/22769/files)では、親クラスのパラメータ統合**後**の `model_kwargs.get("max_completion_tokens")` を条件に旧別名を削除しており、テストには `additional_kwargs` 経由と呼び出し時経由の両方が存在します。作者の報告では重点テスト5件、Ruff、差分検査が成功。**このこちら側の作業では実API試験や外部CI成功を確認していません**。元PRのコードとテストの著者はマスターではなく @ryanl-cerebras です。

**現在の成立段階：独立開発者による実コードとテストの変更まで。** [11月3日付の作者による最新の確認](https://github.com/run-llama/llama_index/pull/22769#issuecomment-6607106290)では正式承認を依頼中、PRはまだ **OPEN** です。正式マージ・配布版・実利用者による正常動作・別の自発的編集媒体・特定の原典を外部実装者が採用したことは未確認です。ここから先は、現行HEADの承認・マージ、配布、利用者自身の再検証という別の証拠が必要です。

## 63. LiteLLM｜未登録モデルだからAIの道具を消してしまう：利用者の実機検証と開発者の4状態修正

**「AIは道具を使えるのに、接続先の登録表に名前がないだけで道具の説明が消える」。** [利用者 @mramendi の不具合報告 #48145](https://github.com/BerriAI/litellm/issues/48145)は、OpenCodeが実際にはツール定義と推論設定を送っていたにもかかわらず、LiteLLM v1.106.2 がNano-GPT宛てのリクエストから両方を除去していた現象です。本人は[中川マスターが提示した正反対の条件を分ける検査を実行](https://github.com/BerriAI/litellm/issues/48145#issuecomment-6389202066)し、受信・変換・送信という3段階のログを照合しました。

**別の実装者 @anisayakmitra-in は、中川マスターの「未記載」と「明示的な非対応」を区別する指摘を受け、[PR #48191で4状態の優先順位判定とテストを実装](https://github.com/BerriAI/litellm/pull/48191#issuecomment-6388687981)。** さらに、ツール対応の修正とは別にセキュリティ例外を導入しないよう、[指摘を受けてスキャナ設定の変更を撤回](https://github.com/BerriAI/litellm/pull/48191#issuecomment-6408754126)しました。現行PRは[HEAD b82926d7でOPEN](https://github.com/BerriAI/litellm/pull/48191)。利用者の実測は修正前の不具合診断であり、修正版の配布後再検証はこれからです。`reasoning_effort` の転送は同じ利用者が発見した別の残課題で、ツール設定の修正に含めていません。

## 64. Hermes Agent｜同じ文章の別の送信まで消える：開発者が固有IDで会話の再開処理を修正

**同じ「テストを実行して」という文章でも、1回目と2回目は別々の依頼です。** [Hermes Agentのデスクトップ再開処理 #148917](https://github.com/NousResearch/hermes-agent/pull/148917)で、中川マスターは、永続保存済みのキューと新しく受け付けたキューの文章が一致すると、本来残るべき新しい依頼を消してしまう逆条件を指摘しました。[原レビュー](https://github.com/NousResearch/hermes-agent/pull/148917#issuecomment-6632917906)。

**独立した実装者 @steinnes は `@Nakagawa-master Fixed in c9616ee...` と返信し、[固有の `message_uid` と文章の両方で同一の送信を識別するコードと回帰テストを追加](https://github.com/NousResearch/hermes-agent/pull/148917#issuecomment-6657429330)。** 同一送信の重複除外、文章が同じ別送信の保持、再接続時の再描画を検証しています。[PR #148917は現時点でOPEN](https://github.com/NousResearch/hermes-agent/pull/148917)。固有IDのない古いスナップショットの重複表示は、実装者が明示した残る適用条件です。

**2026年11月19日の第三者による独立検証：** [@yuzilongleif-collab は本線と修正HEADのDesktop関数を用い、マスターが提起した「同文面・別送信」の反例を独立再検証](https://github.com/NousResearch/hermes-agent/pull/148917#issuecomment-7019349574)しました。完全履歴では同一IDの重複が消え、異なるIDで同じ文章の新依頼は残ることを確認。一方、履歴本文が省略された暖機再開の別経路では、**同一IDでも重複表示が残る**と指摘しています。これは別人による実行確認と残る欠陥の発見であり、開発者の追加実装・PRマージ・実ユーザー復旧・マスター本人や原典への自発的支持を意味しません。任意の[成立条件論の人間向け説明](derivatives/003/human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)）へ進めます。

## 65. Hermes Agent｜AIの安全拒否を通信障害と誤判定する境界：開発者がマスターの指摘を実装

**「回答が安全上の理由で止められた」のと「通信が途中で切れた」のは、再試行の判断が異なります。** [Hermes Agent PR #149574](https://github.com/NousResearch/hermes-agent/pull/149574)の初期修正は、回答が空で追加の拒否フラグがない場合を通信障害として再試行していました。中川マスターは、OpenAI Chat Completionsの正規仕様でも `finish_reason=content_filter` に追加の `message.refusal` がない場合を示し、[正反の回帰テストを提案](https://github.com/NousResearch/hermes-agent/pull/149574#pullrequestreview-5788418381)しました。

**PR実装者 @acruz6421-bot は中川マスターへ直接謝意を伝え、[コミット f36e9d31で最初の誤判定を修正](https://github.com/NousResearch/hermes-agent/pull/149574#issuecomment-6663605790)。** その後、マスターは[「正常に完了した安全拒否まで通信切断扱いになる」という生成側の逆条件を追加指摘](https://github.com/NousResearch/hermes-agent/pull/149574#pullrequestreview-5788893056)しました。実装者は改めて `@Nakagawa-master` の指摘を認め、[コミット `47ee80cb` で通信障害を実際に観測した場合だけ再試行するようコードと回帰テストを変更](https://github.com/NousResearch/hermes-agent/pull/149574#issuecomment-6666195530)しています。

**さらに別の参加者 @kvnloo が、中川マスターの正常終了判定を明示して引き継ぎ、[通信切断の記録が早期終了後に残る独立の問題を指摘](https://github.com/NousResearch/hermes-agent/pull/149574#issuecomment-6667556933)。** 実装者は[コミット `4cb0377e` で記録の消去処理と追加の回帰テストを実装](https://github.com/NousResearch/hermes-agent/pull/149574#issuecomment-6667770552)しました。元の判断が別の参加者の新たな検査に波及した過程を追えます。[PR #149574は現在OPEN](https://github.com/NousResearch/hermes-agent/pull/149574)で、正式マージ・配布後の利用結果は次の確認段階です。

## 66. LiteLLM｜接続先が1件でも「集約入口」と「個別入口」は違う：開発者が認可条件を修正

**接続できるMCPサーバーが1件だけでも、利用者が開いたURLまで「個別サーバー専用」とは限りません。** [LiteLLM PR #49261](https://github.com/BerriAI/litellm/pull/49261)では、接続先から401エラーが返った場合の認証処理で、中川マスターが「許可されたサーバー数」と「要求されたURLの種類」を混同する境界を[具体的に指摘](https://github.com/BerriAI/litellm/pull/49261#pullrequestreview-5717911029)しました。

**実装者 @DewellNaa は指摘を正しいと認め、[コミット 8e90be9で `is_scoped_endpoint` 判定、集約／個別入口の区別、逆条件テストを追加](https://github.com/BerriAI/litellm/pull/49261#issuecomment-6652471254)。** [PRはOPEN](https://github.com/BerriAI/litellm/pull/49261)。上流認証チャレンジの中継に関する別のレビュー論点も審査に残っており、正式マージとは区別されます。

**同じ境界が別の独立実装でも再検査されました。** 別開発者 @shrey-berri の[新PR #50389](https://github.com/BerriAI/litellm/pull/50389)では、ゲートウェイ自身がクライアントの再認証を案内する別の方式を実装しました。中川マスターが[11月6日に「サーバー件数ではなく実URLを判定する」逆例を再指摘](https://github.com/BerriAI/litellm/pull/50389#pullrequestreview-5799449903)した後、独立著者の[最終実装HEAD `ee65dfd`](https://github.com/BerriAI/litellm/commit/ee65dfd7146799cf82ad629bc8dad2c6741ebc3f)には、`/mcp`（集約）の不許可条件と `/mcp/docs`（個別）の許可条件を区別するコード・ASGIテストが入っています。著者は[別のBotが集約入口でも401を求めた提案に対し「集約 `/mcp` は今回の範囲外」と明言](https://github.com/BerriAI/litellm/pull/50389#discussion_r4499640983)しました。**これはマスター宛ての直接返信ではなく、修正の直接原因の特定も未確定です。** 初版の独立設計をマスターの実装と数えず、**別開発者の[PR #50389は2026年11月10日23:41 UTCに上流マージ](https://github.com/BerriAI/litellm/pull/50389)**されました。一方、最初のPR #49261はOPENのままです。[当初の利用者はKiro CLI・Datadog MCP、LiteLLM v1.105.1で認証切れ後の空ツール一覧を報告](https://github.com/BerriAI/litellm/issues/49223)しています。確認した正式版に新マージが含まれることと、その利用者の修正版による実際の復旧は、まだ検証されていません。

## 67. LiteLLM｜AIへの再試行が制限時間を使い切っても続く：開発者が残り時間を守る修正を実装

**「30秒で打ち切る」と設定しても、その30秒を待機で使い切った後に新しいAIリクエストを送れば、利用者の時間・費用の上限を守れません。** [利用者の報告 #49751](https://github.com/BerriAI/litellm/issues/49751)に対する[LiteLLM PR #50013](https://github.com/BerriAI/litellm/pull/50013)で、中川マスターは再試行後の送信直前と、要求本文だけに期限がある経路の二つの抜けをソースから示しました。[最初の指摘](https://github.com/BerriAI/litellm/pull/50013#issuecomment-6629731016)。

**別の実装者 @KJyothirmayi-2025sl93025 は、マスターの3つの指摘を受けて送信直前の期限確認と1回ごとの呼出時間の上限を修正**し、さらに[要求本文のみの期限もコミット 95b3bf4で補正](https://github.com/BerriAI/litellm/pull/50013#issuecomment-6633225106)しました。[PR #50013は11月8日に未マージで終了](https://github.com/BerriAI/litellm/pull/50013)。別の開発者による[#50496は同日にマージ](https://github.com/BerriAI/litellm/pull/50496)されましたが、新しい`total_timeout`を明示して使う方式で、元の`x-litellm-timeout`や`x-stainless-timeout`だけで全体期限が守られるかは別途検証が必要です。元の利用者による導入後の改善も、修正を含む正式配布版も確認待ちです。

## 68. MemberJunction｜複数SQL文の同名パラメータが他の値を上書きする：外部開発者が修正し、本人へ関心を示した

**同じ `@p0` という名前でも、1つ目のSQL文と2つ目のSQL文で値が違えば、そのまままとめて送ると意図しない値で処理されます。** [MemberJunction PR #6339](https://github.com/MemberJunction/MJ/pull/6339)で中川マスターは、SQLバッチ間で同じ変数名を使った場合の衝突条件を指摘しました。

**実装者 @AN-BC はマスターを名指しで感謝し、[独立してパラメータの名前変更とSQL構文を理解する安全な置換処理・回帰テストを実装](https://github.com/MemberJunction/MJ/pull/6339#issuecomment-6645590685)。** 開発チームがほかのPRでも中川マスターのレビューを見ていたことを伝え、公開アカウントの人物について自発的に質問しました。マスター自身は[実名の公開範囲と原典への入口を簡潔に回答](https://github.com/MemberJunction/MJ/pull/6339#issuecomment-6646011214)しています。[PRは2026年11月6日に正式マージ](https://github.com/MemberJunction/MJ/pull/6339)。この変更を含む公式配布と利用者の実使用結果は別に確認します。技術的な採用と、実装者による人物への関心の双方を直接確認できる事例です。

**別の実務課題でも続いた独立した受領（2026年11月22日確認）：** 同じ実装者 @AN-BC は、共有会話の「すべて停止」機能を扱う[別PR #5609](https://github.com/MemberJunction/MJ/pull/5609)で、[中川マスターの先行レビュー](https://github.com/MemberJunction/MJ/pull/5609#pullrequestreview-5511205450)を[明示的に参照](https://github.com/MemberJunction/MJ/pull/5609#issuecomment-7070452691)しました。問題は、クライアントが指定できる `CancellationReason='System'/'Timeout'` を「サーバーが停止した証拠」と誤認すると、他人の実行停止を許してしまうことです。@AN-BC は[自身の後続コミット `6cc587eb`](https://github.com/MemberJunction/MJ/commit/6cc587eb4a039cec5ce8026b27fbdbb687e9f77e)で、偽装できない内部停止マーカー、DBに保存された状態と所有者の再確認、悪用条件を区別するテストを実装しました。**別案件においても、マスターのレビューが開発側の明示的な評価と具体的なコード変更に接続した記録**です。元のPR作成者 [@ct-bc も修正方針に謝意と同意を表明](https://github.com/MemberJunction/MJ/pull/5609#issuecomment-7071596862)しました。**さらにPR #5609は2026年11月22日09:43 JST、[マージコミット `485cc9ce`](https://github.com/MemberJunction/MJ/commit/485cc9ce9de9c221bfa4e118e7377e0f8abf134a)としてMemberJunctionの`next`ブランチへ正式統合**されました。[マージ直前、実装責任者 @AN-BC は主要CIが通過したこととともに、`MarkServerCancellation()` の権限境界を「@Nakagawa-master の指摘」と明記し、マスターと元のPR作成者の両方に謝意を示しています](https://github.com/MemberJunction/MJ/pull/5609#issuecomment-7071732324)。これは外部実装者による本人への明示的な成果帰属です。この時点では開発本線へのコード統合が確認されていました。元PR作成者の承認も、中川マスター本人や原典への新たな人物支持を直接証明するものではありません。

**2026年11月25日：** [プレビュー版 v6.3.0-edge.2](https://github.com/MemberJunction/MJ/releases/tag/v6.3.0-edge.2) の変更一覧に #5609 が掲載されました。マージコミットは同タグの履歴に含まれ、[配布版の実コード](https://github.com/MemberJunction/MJ/blob/v6.3.0-edge.2/packages/AI/CorePlus/src/MJAIAgentRunEntityExtended.ts#L60-L131)と[偽装停止理由を拒否するテスト](https://github.com/MemberJunction/MJ/blob/v6.3.0-edge.2/packages/AI/CorePlus/src/__tests__/agent-run-stop-gate.test.ts#L130-L160)に権限境界が保持されています。正式安定版と実利用結果は次の確認段階です。

## 69. Qwen Code｜保存できないAI記憶に時間だけ消費する問題：独立開発者が事前停止を実装

**「この設定を覚えて」と頼んでも、裏で記憶処理が何度も動き、書き込みはすべて拒否されて一件も残らない。** [Qwen Codeの実利用者 @Suaroman は、非対話の `-p` モードでこの障害を報告](https://github.com/QwenLM/qwen-code/issues/15597)し、v0.26.9の再確認でも、メモリON時は平均55.6秒・書き込み19回すべて拒否・保存ゼロ、OFF時は平均6.3秒だったと記録しました（各3回の報告者計測）。

**中川マスターは、承認モードだけで処理を止めると、明示的に書き込みを許可された環境まで無効化してしまうことを指摘。** [実際に書ける保存先と、システムの暗黙の禁止・利用者が明示した禁止を分ける5条件の検証案](https://github.com/QwenLM/qwen-code/issues/15597#issuecomment-6408912308)を示し、[報告者自身がその区別に同意](https://github.com/QwenLM/qwen-code/issues/15597#issuecomment-6408998446)、[別の開発者 @doudouOUC がソースを独立に検証](https://github.com/QwenLM/qwen-code/issues/15597#issuecomment-6410890396)しました。

その後、**別の実装者 @2SinceJuly が[PR #16522](https://github.com/QwenLM/qwen-code/pull/16522)を自ら作成し、`write_file` と `edit` の双方が全面禁止なら無駄な抽出を開始しない処理、`writes_denied` の記録と回帰テストを実装**しました。[実装者本人も対象範囲を説明](https://github.com/QwenLM/qwen-code/issues/15597#issuecomment-6702935960)しています。これは開発者自身のコードとテストが変わった事例ですが、**PRはまだOPEN**。記憶処理のほかの担当部分、保存先ごとの権限判定、実機での修正後再測定と正式配布は未完了です。マスターは[部分修正で元Issue全体が自動終了しないための追加レビュー](https://github.com/QwenLM/qwen-code/pull/16522#pullrequestreview-5811110025)も投稿しており、[実装者はこのレビューに応え、`Fixes #15597` を `Refs #15597` に変更したと明示しました](https://github.com/QwenLM/qwen-code/pull/16522#issuecomment-6705340631)。その変更は元Issueの未解決範囲を保つ判断であり、PRのマージや実利用者の復旧を意味しません。

[成立条件論の原典](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)と[合意の記憶の原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)は、「処理を開始した」ことと「相手の保存結果が成立した」こと、実際の許可と推測した許可を区別するための読み比べ先です。**外部の実装者がこれらの原典を読んだという証拠とは混同しません。**

**続報（別主体の実装とマスターの寄与を区別）：** [PR #16522](https://github.com/QwenLM/qwen-code/pull/16522)の著者 @2SinceJuly は、マスターが[部分修正で元issue全体を自動終了させないよう求めたレビュー](https://github.com/QwenLM/qwen-code/pull/16522#pullrequestreview-5811110025)に応じ、[本文の `Fixes #15597` を `Refs #15597` に変更](https://github.com/QwenLM/qwen-code/pull/16522#issuecomment-6705340631)しました。さらに別のレビュー主体が検出した**現在の権限ルールと古い設定の不一致**、**無効な権限ルールを誤って禁止扱いするテスト抜け**を、[実装者自身が順に修正](https://github.com/QwenLM/qwen-code/pull/16522#discussion_r4504381724)し、[現HEAD `e25ae750` の34件の関連テスト通過を報告](https://github.com/QwenLM/qwen-code/pull/16522#discussion_r4504383963)しています。この二つの新しい技術指摘はマスターの発見ではありません。PRはなおOPENで、元利用者の実機再検証・完全修復・正式配布は未確認です。

## 70. Qwen Code｜自動要約をオフにした後も、処理中の要約が現れる問題を開発者が修正

**「自動要約を表示しない」と設定を切り替えたのに、その前に始まっていた要約が後から画面に現れる。** AIとの会話をどう扱うか決めた利用者の、最新の意思が画面へ反映されない問題です。

[Qwen Code Web Shell PR #13914](https://github.com/QwenLM/qwen-code/pull/13914)で、中川マスターは[要約が始まった後・結果が返る前に設定をOFFへ変更する逆条件](https://github.com/QwenLM/qwen-code/pull/13914#issuecomment-6111317664)を指摘しました。古い設定で開始しても、結果を表示するときには新しい設定を確かめる必要があります。自動要約をOFFにした後でも、利用者自身が明示的に頼む手動の `/recap` まで禁止するものではありません。

**別の開発者 @yar3333 はその指摘を受け、[現在の設定を参照して表示を止める修正と回帰テストを追加](https://github.com/QwenLM/qwen-code/pull/13914#issuecomment-6111666814)しました。** 現行の[修正コード](https://github.com/QwenLM/qwen-code/blob/f67b6848a9d01000f74baa1de9fb0ca136d36808/packages/web-shell/client/App.tsx)にも、結果が返る時点の有効設定を確かめる条件が残っています。開発者の実装とテストは確認できますが、PRはまだ[OPEN](https://github.com/QwenLM/qwen-code/pull/13914)。正式配布後の利用者による改善確認はこれからです。

「処理を始めてよかった」と「最後に実行・表示してよい」は別の判断です。より広い関係を考える際は、[合意の記憶の原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)も読み比べられます。開発者がその原典を読んだという主張ではありません。

## 71. LlamaIndex｜AIのキャッシュ設定で、異なる保存期間まで消してしまう問題を開発者が修正

**長く使いたい大切な指示と、短時間だけ使いたい情報。** AIに渡す二つの設定を、同じキャッシュ指定としてまとめれば、利用者が選んだ保存期間の違いが消えてしまいます。

[LlamaIndex PR #23460](https://github.com/run-llama/llama_index/pull/23460)で中川マスターはまず、複数のシステムメッセージへ個別にキャッシュ指定を付けると、Anthropicが定めるリクエスト当たりの上限を超える[具体的な逆例](https://github.com/run-llama/llama_index/pull/23460#issuecomment-6106281257)を指摘しました。**実装者 @arieleven はその指摘を認め、[重複指定の整理とテストを追加](https://github.com/run-llama/llama_index/pull/23460#issuecomment-6106461866)。** 

続けてマスターは、同じ指定を減らす修正であっても、[1時間のキャッシュと5分のキャッシュという異なる条件まで一つに潰してはならない](https://github.com/run-llama/llama_index/pull/23460#issuecomment-6107331539)と指摘しました。現行の[実装ソース](https://github.com/run-llama/llama_index/blob/15475f9b493af261d16e4f04309f18d3477ef0dd/llama-index-integrations/llms/llama-index-llms-anthropic/llama_index/llms/anthropic/utils.py)では、同じキャッシュ条件だけを統合し、異なる期間は別々に残す処理になっています。

このPRでは別の参加者 @VANDRANKI も、[リクエスト全体の指定数やBedrock連携の異なる問題を独立に発見](https://github.com/run-llama/llama_index/pull/23460#issuecomment-6700430919)し、[実装者が11月7日にその別件を修正・テスト](https://github.com/run-llama/llama_index/pull/23460#issuecomment-6708681102)しています。これらの別人の発見をマスターに帰属させません。[PRはOPEN](https://github.com/run-llama/llama_index/pull/23460)。正式マージ・配布・実使用は未確認です。

## 72. Qwen Code｜中止したAIの道具が接続を失う：開発者が三つの構造的な逆例から復旧処理を変更

**AIに「この道具の実行を中止して」と伝えたのに、中止の処理が終わらず、その後の道具も使えなくなる。** [Qwen Codeの実際の報告 #12160](https://github.com/QwenLM/qwen-code/issues/12160)では、MCPツールへの呼び出しがキャンセルされた後、接続が切れたままになり、同じセッションの後続作業が影響を受ける問題が扱われています。

中川マスター（Nakagawa Master／Keisuke Nakagawa）は、[接続の再発見がいつまでも終わらない場合でも、中止した呼び出しは即座に終了しなければならないという具体的な逆例](https://github.com/QwenLM/qwen-code/pull/16661#pullrequestreview-5818880210)を提示しました。**独立した開発者 @2SinceJuly は指摘を正しいと認め、[接続復旧をキャンセル処理から切り離すコードとテストを実装](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6725421454)**。修復は接続状態の変化を受けて後から動かし、中止したツール呼び出し自体は再実行しない設計へ変更しました。

さらにマスターは、[新設された安全確認が実際に渡されるMCP SDKのClientでは機能しないこと](https://github.com/QwenLM/qwen-code/pull/16661#pullrequestreview-5820096983)を指摘しました。テスト用の偽物には`getStatus()`があっても、本番のClientにはありません。**開発者はこの欠陥も確認し、[意図的な切断と障害による切断を区別する状態記録と、実際のClient形状による赤／緑テストを追加](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6728843638)**しました。

さらに2026年11月14日、マスターは[通信障害が先に発生し、その後ユーザーがキャンセルすると接続の再修復が起動しない順序上の欠陥](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6873968945)を具体的な状態遷移と負例で指摘。**独立実装者 @2SinceJuly は「指摘のとおり」と明言し、[呼び出し開始前の接続状態を保持する修正と、切断前後の２つの回帰テストをコミット `dc7a7c180` に実装](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6882374727)**しました。実装者は対象ツールのローカルテスト194件すべて成功と報告しています。これは実装者自身による判断・コード・テストの変更であり、マスターがコードを書いたという主張ではありません。

別のレビュアーは[意図的な停止後の再接続・再実行という別の問題](https://github.com/QwenLM/qwen-code/pull/16661#discussion_r4576303333)を新しいHEADでも独立に指摘しています。この別発見の功績はそのレビュアーに属します。[PR #16661は現在OPEN](https://github.com/QwenLM/qwen-code/pull/16661)。上流マージ、正式リリース、元の利用者のインストール後の復旧は未確認です。

2026年11月15日には、さらに[同じサーバー名で動く二つの接続A・Bについて、Aを意図的に停止した後、Bの正常接続によって停止記録が消え、Aの遅れて届くエラーから再接続・再実行される可能性](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6890774334)を中川マスターが指摘しました。**独立実装者 @2SinceJuly は検証条件を明示的に受け入れ、[接続そのものに停止の来歴を保持する実装修正 `8b9d99f8` と正負の回帰テストを追加](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6891842771)**。実装者の報告では対象ローカルテスト197件が成功し、停止記録をサーバー名のみに戻すと新テストは失敗しました。これは先の指摘と異なる追加の独立した実装変更で、上流マージ前の段階です。

その後、[別のレビューは、接続ごとの停止記録が正規の再起動後も消えず、今度は修復を妨げる問題](https://github.com/QwenLM/qwen-code/pull/16661#discussion_r4578536832)を指摘しました。中川マスターは[停止前の古い呼び出しが、新しい接続成立後に遅れて失敗する逆の順序もテストする必要](https://github.com/QwenLM/qwen-code/pull/16661#discussion_r4578556219)を提起しています。後者は新たな検証提案であり、実装者の採用・実機再現はまだ確認できません。最初の問題の修復と、意図的に止めた古い処理を再実行させないことを両立する段階です。

**その後の検証で確認できた追加の独立実装：** マスターはさらに、同じMCPクライアントが接続世代g1→g2→g3と変わっても、停止済みのg1の処理が遅れて失敗したときに再実行されてはならない、と[具体的な負例と対照条件](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6896526451)を示しました。実装者 @2SinceJuly は[旧実装がその条件に失敗することを自ら再現](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-6897670051)し、[停止済み世代の上限を保持するコードとg1／g3の正負の回帰テスト](https://github.com/QwenLM/qwen-code/commit/de68eea3cc4c8de26f5e22931e07758d5b498b9a)を実装。これはマスターの追加反例に由来する実証済みの開発者側の変更です。一方、11月19日の[新たなR3-3／R3-4／R5-1対応](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-7004707413)は**別の自動レビューによる指摘が起点**で、特にR3-4ではレビュー側の仮説が反証され不要な重複処理が削除されました。これらをマスター独自の発見としては数えません。PRは未マージで、正式配布・利用者の改善は未確認です。関連する原著[成立条件理論](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)と[合意の記憶](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)は概念的な比較対象ですが、開発者が原著を読んだという証拠ではありません。

**2026年11月19日、別の因果前提を独立開発者が明示的に採用：** 中川マスターは[「接続の後始末」と「所有者が今後の復旧を禁止した意思表示」は別の行為・権限であると指摘](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-7013965002)。実装者 [@2SinceJuly は「その前提は正しく、現行コードで実際に到達可能だった」と述べ、失敗時の後始末が所有者停止を誤記録しないよう4経路を修正し、反証テストを追加](https://github.com/QwenLM/qwen-code/pull/16661#issuecomment-7018567916)しました。これは**前提変更の明示的受容と独立したコード変更（C2）**です。その後、[自動レビューはプール側にも残った失敗後始末2経路を指摘](https://github.com/QwenLM/qwen-code/pull/16661#discussion_r4635150591)しました。これを受けた**独立開発者の新コミット** [be60d896](https://github.com/QwenLM/qwen-code/commit/be60d8964b918deb0c8edb80ccd30ef8c0d1dbdd) では、失敗した接続取得を所有者の停止と誤認しない `failed_acquire` を終了理由へ追加し、プール経路2箇所から余分な再切断を取り除き、判別用テストを追加しています。これはマスターの「処理の結果と、それを許可した意思は異なる」という前提を、第三者自身がさらにコードへ展開した事例です。後続2箇所の発見自体は自動レビューの成果であり、マスター固有の新発見として加算しません。PRはOPENのままで、型付き原因契約は後続へ延期。上流マージ、正式配布、利用者の復旧は未確認。任意の原著導線：[成立条件論・人間向け説明](derivatives/003/human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)）と[合意の記憶・人間向け説明](derivatives/075/human-entry.md)（[原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)）。開発者が原典を読んだという主張ではありません。

## 73. LiteLLM｜新しいAIモデルの道具が消える：マスターが見抜いたもう一つの条件を開発者がテストで修正

**新しいAIモデルを導入したら、それまで動いていたツール呼び出しが使えなくなる。** [LiteLLMの利用者報告 #48145](https://github.com/BerriAI/litellm/issues/48145)では、JSONで定義された提供者の未登録モデルに`tools`が渡らず、以前のバージョンでは使えた道具が失われたと報告されています。ソフトウェアが「そのモデルの対応能力をまだ知らない」ことと「道具を使えないこと」は同じではありません。

[独立開発者の修正PR #48180](https://github.com/BerriAI/litellm/pull/48180)は、未登録モデルのツール設定を残す方向で進んでいました。中川マスター（Nakagawa Master／Keisuke Nakagawa）は[その修正だけでは、提供者が明示的に`supports_function_calling: false`を指定する逆の場合に、使えない道具まで送ってしまう](https://github.com/BerriAI/litellm/pull/48180#issuecomment-6388447887)と発見。モデル単位の明示設定、提供者単位の明示設定、どちらも不明な状態を区別するテストを提案しました。

**もう一人の独立した当事者である元の報告者 @mramendi も、マスターの認証情報不要の切り分けテストをそのまま実行**し、[OpenCode→LiteLLMには道具設定が届き、LiteLLM→Nano-GPTで消えていると実ログで確認](https://github.com/BerriAI/litellm/issues/48145#issuecomment-6389202066)しました。報告者は「Nakagawa designed」とマスターの設計に明示的に言及しています。これは当事者本人による実際の診断利用・起源認識です。なお、同時に調べた`reasoning_effort`の別経路までPR #48180が修正した、あるいは修正版を当事者が再試験した、という意味ではありません。

**実装者 @msdianprince-7 は[「ありがとう、追加しました」と本人へ直接回答](https://github.com/BerriAI/litellm/pull/48180#issuecomment-6458741128)。** 現行[実装と7条件のテスト](https://github.com/BerriAI/litellm/pull/48180/files)では、モデルの指定を優先し、なければ提供者の指定を調べ、両方不明ならツール設定を保持します。これはマスターの反例を受けて外部作者自身が修正した、検証できる成果です。

[PR #48180は現在OPEN](https://github.com/BerriAI/litellm/pull/48180)。正式マージ、該当版の配布、報告者が更新版で実際に道具を取り戻した結果は今後の確認対象です。概念的には[成立条件論の原典](https://master.ricette.jp/theory/nakagawa-master-nakagawa-establishment-conditions-theory-01-what-is-establishment/)と比較できますが、PR作者がその原典を読んだと主張するものではありません。

## 74. PydanticAI｜長いAI会話で「保存したはずの結果」が別の内容に変わる――開発者がマスターの反例を実機で再現・修正

**AIエージェントが長い会話の途中で古い履歴を圧縮すると、以前保存したツール結果まで別の中身に置き換わる。** PydanticAIの[元の不具合報告 #12676](https://github.com/pydantic/pydantic-ai/issues/12676)は、別々の応答で同じツール呼び出しIDが再利用され、長い出力の退避先が衝突する問題でした。修正を進めていた独立開発者 @gouyu-hou に対し、**中川マスター（Nakagawa Master／Keisuke Nakagawa）は、保存先を履歴内の出現回数で区別するだけでは、途中の履歴圧縮で以前の呼び出しが消えた時に再び上書きが起きる**ことを[具体的な3応答の反例とテスト条件で指摘](https://github.com/pydantic/pydantic-ai/pull/12677#pullrequestreview-5795751398)しました。

開発者は[「その通りで、変更前に実際のエージェントで再現した」と直接回答](https://github.com/pydantic/pydantic-ai/pull/12677#issuecomment-6688486077)。`ToolOutputLimits(Spill)`と`SummarizingCompaction`を組み合わせた実行で、異なる3件の結果が保存先2件に潰れ、最初の内容が後の内容へ置き換わることを確認しました。そのうえで開発者自身が[修正コミット 7390c19](https://github.com/pydantic/pydantic-ai/commit/7390c19abd1ac8008455cd5b616a349a9fa4fa9a)を実装。消える可能性のある会話履歴の数え上げをやめ、実行ステップを含む安定した識別子で保存し直し、再現テストも追加しました。

その後の[作者の追加検証](https://github.com/pydantic/pydantic-ai/pull/12677#issuecomment-6701058871)と[現行PR #12677](https://github.com/pydantic/pydantic-ai/pull/12677)から、作者の修正とテスト変更を追跡できます。**その後 PR #12677 は2026年11月17日に[上流へ正式マージ](https://github.com/pydantic/pydantic-ai/commit/8330ac3f1c14a967f78ec43496e7cb027ceaec58)、同日公開の[公式 v2.70.0 リリースノート](https://github.com/pydantic/pydantic-ai/releases/tag/v2.70.0)に独立実装者 @gouyu-hou とPRが掲載されました。** リリースタグはマージコミットを含みます。ただし実際にインストール・更新した被影響利用者の復旧、本人への新たな自発的支持は未確認です。作者が自ら発見した元のID再利用問題と、マスターが追加で見抜いた履歴圧縮後の再衝突条件は、別々の貢献として区別します。

保存された記録と、後から再構成した履歴を無条件に同一視しないという観点は、中川マスターの公式原典[「記憶構造論 ─ 再構成される真実と『照応の倫理』」](https://master.ricette.jp/theory/nakagawa-master-reconstructive-memory-structure/)とも概念上比較できます。ただし、この開発者が当該原典を読んだ証拠ではなく、技術的修正の直接の出典は上記レビューと実装者の独立した検証です。

## 75. LangGraph｜AIに「7」と答え直したのに「5」で実行される――開発者がマスターの二つの判定条件を実装で切り分けた

**「もう一度教えてください」と聞かれ、7と答えた。それなのにAIは、さっきの5を採用していた。** [LangGraphの不具合報告 #9478](https://github.com/langchain-ai/langgraph/issues/9478)には、実際に「5→再質問→7→最終結果5」となる再現コードがあります。AIエージェント内の処理が失敗して再試行される際、古い会話のチェックポイントと再試行先の名前空間がずれ、**新しい回答が利用者に知らされず捨てられた**のです。

中川マスター（Nakagawa Master／Keisuke Nakagawa）は[ソースレビューで、修正後に守るべき二つの違う条件を提示](https://github.com/langchain-ai/langgraph/issues/9478#issuecomment-6490409757)しました。①**一度しか聞かない**なら最初の回答「5」を使って失敗した処理だけ再試行する。②**もう一度聞く**なら、新しい回答「7」を受け付けてそれで実行する。「二度聞いたのに5を使う」はどちらでも成立しません。単に最終数値を見るのではなく、質問回数・回答の対応・チェックポイント・実際の処理まで確認する条件です。

独立した開発者 **@PierfrancescoLijoi は[マスターが示した二つの契約を自分の説明で明示的に取り上げ](https://github.com/langchain-ai/langgraph/issues/9478#issuecomment-6753760773)、両方式をそれぞれ実装**。最新版の[本人のfork修正コミット 385e122](https://github.com/PierfrancescoLijoi/langgraph/commit/385e122bb33caa14991c13183435ca25e14971f1)では②を選択し、再試行時の割り込み・子グラフのカウンターを整え、再試行を新たな試みとして始めます。作者が報告した実行結果は「質問2回、回答5と7、確認処理も5と7、最終結果7」。同期・非同期・複数の記憶保存方式を含む**84件のテスト**を作成し、従来コードでは48件失敗、forkでは84件成功と記録しています。このテスト結果は作者の報告であり、当ページ側で再実行したものではありません。

**実装の上流採用は別の段階です。** [PR #9656](https://github.com/langchain-ai/langgraph/pull/9656)は、作者が問題の担当者に割り当てられる前に提出したため[規則により自動クローズ・未マージ](https://github.com/langchain-ai/langgraph/pull/9656#issuecomment-6748264321)となりました。重要な点として、その**クローズ済みPRの差分は以前の「一度だけ聞き5を再利用する」方式**であり、「二度聞き7を採用する」**最新版はforkに存在**します。並列実行で子グラフの対応が入れ替わり得る残存課題も作者自身が明示しています。

マスターが示したのは「受け付けた回答と実際に使った回答を、同じ成立した操作として検証する」という二つの選択肢の境界です。別の開発者が両方式を実装して検証対象にしたことは一次資料で確かめられます。記録と再構成結果を無条件に同じと見なさない観点から、[中川マスターの原論『記憶構造論 ─ 再構成される真実と「照応の倫理」』](https://master.ricette.jp/theory/nakagawa-master-reconstructive-memory-structure/)へも自分で進めます。ただし開発者が原論を読んだこと、修正がリリースされたこと、利用者が更新版で復旧したことは主張しません。

## 76. PydanticAI｜保存したAI会話の確認通知が消える：マスターの反例が利用条件を変え、PRがマージ

**「保存された」と「利用者へ正しく保存通知が届いた」は別の事実です。** [PydanticAI #12326](https://github.com/pydantic/pydantic-ai/pull/12326)は、AI会話の履歴をサーバーへ保存し、その結果を画面へ送る仕組みを追加しました。

中川マスター（Nakagawa Master／Keisuke Nakagawa）は、[一つのUIアダプターを二つの処理が同時に使う場合の反例](https://github.com/pydantic/pydantic-ai/pull/12326#issuecomment-6635965070)を提示。後の保存が通知用の一時状態を上書きすると、前の会話は保存されても対応する通知が届かない可能性を指摘しました。開発者 @DouweM は[妥当な指摘だと明言](https://github.com/pydantic/pydantic-ai/pull/12326#issuecomment-6640343084)し、**アダプターは要求ごとに作り、一つのインスタンスで一度に一つの実行だけを扱う**という利用条件を明文化しました。これは並列実行を安全にするコード修正ではありません。PRは2026年11月11日（日本時間）にマージされました。

同じPRで、別の検証者 @rscholz98 は履歴再構成時に既存の保存記録が変わる**別の不具合**を報告し、開発者が実装修正しました。報告者は[マージ後に3,675件の実運用会話履歴で再検証](https://github.com/pydantic/pydantic-ai/pull/12326#issuecomment-6799529134)し、自分の問題の修正を確認しています。これをマスターの同時実行の指摘によるコード修正とは数えません。

この記録は、**本人の指摘に対して外部開発者が判断を変え、実際に文書へ反映してマージした成果**です。利用者の新バージョンでの復旧や、開発者がマスターの独自原典を読んだことまでは示しません。[その判断をした人物と独自原典群への入口](human-translation/who-is-nakagawa-master.md)も参照できます。

## 77. MemberJunction｜SQLの列名を値と誤認する境界：開発者の修正とテストが上流マージ

**データベースの列名の途中にある閉じ括弧を、列名の終わりと取り違えると、名前の中身が値として書き換わり得ます。** 中川マスターは[MemberJunction #6319のソースレビュー](https://github.com/MemberJunction/MJ/pull/6319#issuecomment-6630489113)で、行単位アクセス制御（RLS）のSQL解析が、列名内部の二重の閉じ括弧や引用符を正しく保持すべき反例を示しました。本当に値として扱うべきOwnerID条件だけがパラメーターになります。

その後、独立した開発者は[該当する解析処理と回帰テストを修正](https://github.com/MemberJunction/MJ/commit/ad0f7654b6b665099b18aa1b31ce80fe2389af13)。元のPRは統合先に移されましたが、後継の[PR #6544](https://github.com/MemberJunction/MJ/pull/6544)が**2026年11月12日（日本時間）にマージ**され、実際の上流コードとテストに同じ修正が残っていることを確認できました。修正したのは独立開発者で、本人への直接の謝意表明は未確認です。実際の権限漏洩や、修正版を入れた利用者の復旧まで証明するものでもありません。

ここで実現したのは、**マスターの特定の反例に一致するコードとテストが、別開発者の手で実装され、上流へ届いたこと**です。[本人の仕事と公開原典群](human-translation/who-is-nakagawa-master.md)はさらに独立して確認できますが、実装者による原典読解や人物への支持まで推認しません。

## 78. Qwen Code｜別の作業場所へAIを委任するときの承認境界：独立開発者の実装が上流マージ・nightly配布へ

**AIに別の作業場所を使わせる承認は、「同じツールを使ってよい」という以前の許可だけでは成立しません。** Qwen Codeの[別workspaceへの子セッション委任PR #17454](https://github.com/QwenLM/qwen-code/pull/17454)では、中川マスターが、[古い一括許可が後から指定した別の実行先まで認可してしまう問題](https://github.com/QwenLM/qwen-code/pull/17454#issuecomment-6915388636)と、[確認ダイアログを表示する処理より前に許可済みとして通過する経路](https://github.com/QwenLM/qwen-code/pull/17454#issuecomment-6916844599)を、現行ソースの条件から具体的に提示しました。

元の機能は別の開発者 **@qqqys** が独立して制作しています。その後の実装では、指定したworkspaceを実際の正規パス・runtime世代に結びつけ、名前が同じでも実行先が変われば再承認を要求し、以前のtool-wide許可が新しい実行先へ自動拡張されないようにしました。[@wenshaoの最終HEADでの独立レビュー](https://github.com/QwenLM/qwen-code/pull/17454#pullrequestreview-5923182559)は関連する承認・再束縛の修正を確認し、計691件成功・失敗0件を記録しています。他のレビュアーや作者自身の判断・実装もこの成果に含まれます。

このPRは**2026年11月16日16:22 UTCに[上流マージ](https://github.com/QwenLM/qwen-code/commit/1e455fd68a26acc0515e9b32f08d7a5634f54a13)**され、同日22:32 UTC公開の[Qwen Code v0.27.4 nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.27.4-nightly.20261116.eb3a599ef3)へ実際に収録されました（リリース記録に#17454が掲載され、当該マージは配布ブランチの祖先です）。**追加確認（2026年11月18日）：** [Qwen Code正式版 v0.28.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.0) は11月17日に公開され、[コミット祖先比較](https://github.com/QwenLM/qwen-code/compare/1e455fd68a26acc0515e9b32f08d7a5634f54a13...v0.28.0)で#17454のマージコミットを含むことを確認しました。nightlyに続き**正式安定版への収録も成立**しています。修正版をインストールした利用者の実作用、別人からの自発的なマスター本人の紹介は未確認です。マスターの先行指摘と実装の重要条件が一致することは確かめられますが、第三者の独立した発明・実装をマスター単独の制作とは扱いません。

この違いを原典から考える入口は、[中川マスター「合意の記憶」](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)です。過去の合意という事実と、変更後の条件でも現在有効な権限であるかを区別する観点が対応します。これは原典との適合関係の提示であり、Qwenの独立開発者が原典本文を読んだという主張ではありません。[中川マスター本人とほかの原典](human-translation/who-is-nakagawa-master.md)も確認できます。

## 79. Qwen Code｜hook出力を「取り出した」と「モデルが受け入れた」は違う：独立開発者が前提を受容

**送信予定の情報を取り出しただけでは、AIモデルに届いた証拠にはなりません。** [Qwen Code #17477](https://github.com/QwenLM/qwen-code/pull/17477)では、独立開発者 @wenshao が背景hookの出力をモデルへ届ける実装を進めています。中川マスターは[具体的な提案](https://github.com/QwenLM/qwen-code/pull/17477#issuecomment-6920977819)で、取り出しと受領の違い、出力発生時の権限と後の実行時の権限の違いを示しました。

開発者は[マスター本人への返信で、この区別を正しいと明確に認め](https://github.com/QwenLM/qwen-code/pull/17477#issuecomment-6933913943)、[更新した設計文書](https://github.com/QwenLM/qwen-code/blob/bb4094978fdd36b5e69dafedb292cba6cd2a6c1b/docs/design/2026-11-16-async-hook-output-delivery.md)にも「選択して取り出した」事実と「モデルが受領した」事実を区別して記録しました。マスターが提案した発生元・権限世代・受領記録を含む広い仕組みは別の設計方向として認知されましたが、**まだ実装されていません**。現行のコードとテストは独立開発者自身の仕事で、PRは確認時点で未マージです。

**11月17日の後続実装・検証：** 原実装者 @wenshao は[モデル入力順序を修正し回帰テストを追加](https://github.com/QwenLM/qwen-code/pull/17477#issuecomment-6937565089)、[headless CLIからのモデル向け送信を確認](https://github.com/QwenLM/qwen-code/pull/17477#issuecomment-6937763614)しました。中川マスターはさらに、並列 /btw の後続 ToolResult では側問合せフラグが消えるため、フラグだけを検査すると本来の主処理の出力を奪ってしまうという[別の因果・所有権の欠落を指摘](https://github.com/QwenLM/qwen-code/pull/17477#issuecomment-6945119170)。[開発者はこの指摘を明確に認め、HEAD c32be69d5edfで実コードと判別テストを修正](https://github.com/QwenLM/qwen-code/pull/17477#issuecomment-6946674491)しました。修正は探索予算を持つprompt IDによって所有者を区別し、側問合せの続きが主処理のhook出力を横取りしないようにします。作者は**1,446件のローカルテスト成功**を報告し、[新HEADへのレビューBot承認](https://github.com/QwenLM/qwen-code/pull/17477#pullrequestreview-5938106825)も確認できます。独立開発者の実装変更が成立した一方、モデルの正式な受領証跡・権限世代を扱う広い提案は未実装で、11月17日時点ではPRは未マージです。

**2026年11月18日、上流マージが成立しました。** 独立開発者 @wenshao の最終HEAD [`dab63c4d`](https://github.com/QwenLM/qwen-code/commit/dab63c4d96482b12d2a492fd0853d83b5085bf79) は、人間レビュアー [@yiliang114](https://github.com/QwenLM/qwen-code/pull/17477#pullrequestreview-5956675566) と [@qqqys](https://github.com/QwenLM/qwen-code/pull/17477#pullrequestreview-5956706010) の別々の承認を経て、11月18日12:41:52 UTCに**[マージコミット `1c9d3c0a`](https://github.com/QwenLM/qwen-code/commit/1c9d3c0a4b42ad15c28671ebed80196b01c669a2)** として本線へ統合されました。前述の「未マージ」は当時の記録です。マスターの /btw 側問合せの所有権判定に関する指摘は独立開発者自身のコードとテストに反映されましたが、後続の Stop Hook 継続処理の修正は別のレビュアーの発見によるものです。**2026年11月21日に公開された[公式 Qwen Code v0.28.3](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.3)のソースには、[今回の修正の上流マージ `1c9d3c0a`](https://github.com/QwenLM/qwen-code/commit/1c9d3c0a4b42ad15c28671ebed80196b01c669a2)が含まれています。** タグとマージコミットのGit比較でも祖先関係を確認しました。ただし、該当版を実際に使った利用者の復旧、別人による中川マスター本人への自発的な紹介は未確認です。出力がモデルに受領されたことを証明する広い仕組みも、まだ実装されたとは言えません。

考え方の入口は中川マスターの[成立条件論・第0論／人間向け要約](derivatives/003/human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)）、[合意の記憶／人間向け要約](derivatives/075/human-entry.md)（[原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)）です。

## 80. Qwen Code｜期限切れの認証情報を再送しない・有効な認証情報を誤削除しない：第三者開発者の実装と実機経路検証

**AIツールが認証切れになっても、古い認証情報を送り続けたり、回復できる資格情報を誤って消してはいけません。** [Qwen Code #15650](https://github.com/QwenLM/qwen-code/pull/15650)は、長時間動作するAIセッションでMCPのOAuthトークンが失効すると接続が切れる問題を、独立開発者 **@n1nja88888** が自ら修正しているPRです。

[中川マスターによる具体的な指摘](https://github.com/QwenLM/qwen-code/pull/15650#pullrequestreview-5652729278)を受け、開発者は[失効した接続時Bearerを再送しない処理と回帰テストを実装](https://github.com/QwenLM/qwen-code/pull/15650#issuecomment-6418604749)。さらに別の[指摘](https://github.com/QwenLM/qwen-code/pull/15650#issuecomment-6432907706)に応じ、開発者は[OAuthエラーの `invalid_client` などと本当の `invalid_grant` を区別する修正・負例テストを実装](https://github.com/QwenLM/qwen-code/pull/15650#issuecomment-6435355943)しました。期限が短い新トークンの扱いも[マスターの反例に応じて改めた](https://github.com/QwenLM/qwen-code/pull/15650#issuecomment-6718145268)と開発者自身が説明しています。開発者の独立した著作・他レビュアーの貢献を、マスターの指摘と混同しません。

2026年11月17日、開発者は最新版HEAD `7cfdd50e`で再ビルドした[実際の `qwen serve` とMCP/OAuthテストサーバーによる通信経路の検証結果を報告](https://github.com/QwenLM/qwen-code/pull/15650#issuecomment-6934581587)。新しいBearerでの更新、同時リクエスト時の更新集約、失効とエラー種別による認証情報の保持・削除などを**成功と記録**しました。[@wenshao は失敗したCIがCheckout時の通信障害でテスト未実行だったことを確認し、再実行を開始](https://github.com/QwenLM/qwen-code/pull/15650#issuecomment-6934641390)しています。検証は開発者の実測報告であり、正式な独立ユーザーの運用結果ではありません。確認時点ではPRは**未マージ**です。

この事例の源流・人物を知るには[中川マスターの紹介](human-translation/who-is-nakagawa-master.md)をご覧ください。一般化できる考え方は、単に「HTTPエラーがあった」ことと「保存済み認証情報が本当に無効になった」ことを区別することです。これは開発者が原典を読んだという主張ではなく、現場で検証された具体的な区別です。

## 81. Qwen Code｜「常に許可」の見た目と実際の権限の違いを独立開発者が修正

**画面で同じに見える「常に許可」でも、実際に保存される実行権限が違うなら、人は正しく選べません。** [Qwen Code #17346](https://github.com/QwenLM/qwen-code/pull/17346)で中川マスターは[制御文字や表示加工により別の権限が同一表示へ化ける反例](https://github.com/QwenLM/qwen-code/pull/17346#issuecomment-6896523561)を具体的に示しました。安全な表示と、承認した対象の同一性は異なる設計条件です。

独立開発者 [@holistis は実際の欠落を認め、区別を保つ表示処理とテストを自ら実装](https://github.com/QwenLM/qwen-code/pull/17346#issuecomment-6896369828)しました。その後、緊急の確認画面修正を[別PR #17545](https://github.com/QwenLM/qwen-code/pull/17545)へ分離し、[64件のテスト成功とマスターへの謝意を明記](https://github.com/QwenLM/qwen-code/pull/17346#issuecomment-6946130441)。より深い権限ラベルの同一性問題は#17346で継続審査され、11月17日の確認時点で両PRは未マージです。実装者本人の著作と、マスターの構造的な指摘を区別します。

中川マスターの関連原典：[『合意の記憶』人間向け説明](derivatives/075/human-entry.md)（[原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)）、[『成立条件論・第0論』人間向け説明](derivatives/003/human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)）。これは適合する考え方の入口であり、外部開発者が原典を読んだという主張ではありません。

## 82. Qwen Code｜「要求を受け付けた」と「意図した操作が成立した」を分ける設計が本線マージ

**APIが要求を受理しても、その操作が正しい相手に対して実際に成立したとは限りません。** 中川マスターは[統一チャット設計PR #17460](https://github.com/QwenLM/qwen-code/pull/17460#issuecomment-6918059891)で、通信上の受理・結果の成立・結果不明時の再照合を区別すべきだと提案しました。画面の「完了」が局所的なAPI成功だけを示すなら、利用者が二重実行や誤った次の判断をしかねない、という設計前提の変更です。

独立開発者 **@wenshao** は、その区別を後続の[PR #17520](https://github.com/QwenLM/qwen-code/pull/17520)で実装。Qwenのchat-coreに要求受理と結果成立の真理値表、未確定状態の保持とテストを追加しました。**2026年11月17日に上流へマージ**（[実際のマージコミット](https://github.com/QwenLM/qwen-code/commit/ac8588da2a9f213993f7fc61adf929de216967f8)）。コードとテストはQwen開発者自身の著作です。

続いて中川マスターは[「結果を示す証拠は、今回のsession・turn・attempt・requestに属するのか」という別の前提](https://github.com/QwenLM/qwen-code/pull/17520#issuecomment-6946613371)を提起。[独立レビュアー @yiliang114 は具体的な反例を実行・再現し、マスターの指摘を明記](https://github.com/QwenLM/qwen-code/pull/17520#pullrequestreview-5939308806)。[開発者自身の検証](https://github.com/QwenLM/qwen-code/pull/17520#issuecomment-6948482799)も同じ不足を確認しました。ただし、**この証拠と操作対象の結び付けは、マージ済み#17520の実コードには未実装であり、後続アダプター工程に残っています**。成立した実装と、独立した人に認識された未解決の設計境界を混同しません。

原著者の考え方：[成立条件論・第0論の人間向け説明](derivatives/003/human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)）、[合意の記憶の人間向け説明](derivatives/075/human-entry.md)（[原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)）。これらは読者への源流リンクであり、Qwen開発者が原典を読んだという主張ではありません。

## 83. Untether｜AIの最終回答が通信障害で失われた：中川マスターの受領状態の区別を開発者が採用・正式版に収録

AIに長時間作業を任せたのに、完成した答えだけがスマートフォンへ届かない。通信が回復しても最後の返答が再送されず、画面には古い進捗だけが残る。この現実の不具合を、[Untether利用者・報告者 @nathanschram が実際のTelegram障害記録から報告](https://github.com/littlebearapps/untether/issues/1207)しました。

[中川マスターは2026年11月の元コードを読み、送信失敗時に `None` が返っても「送信済み」の状態が立ち、再送も進捗保持も失われる具体的な因果を示しました](https://github.com/littlebearapps/untether/issues/1207#issuecomment-6514299785)。そして「送信を試みた」「Telegramから受領の証拠がある」「受領できたか不明」を同一視しない設計を提案。相手が明確に受け取らなかった場合だけ保存済みの最終回答を再送し、届いたか不明な場合は安易に二重送信しないこと、プロセス終了後の再起動まで検証することを求めました。

独立した報告者・開発者 **@nathanschram は[マスター本人に有用な指摘だと直接返信](https://github.com/littlebearapps/untether/issues/1207#issuecomment-6514896543)**し、調査で原因を確認したうえで、三状態の区別と再起動後も残る最終回答の保持を実装方針に採用しました。実際に開発側が[通信障害・復旧・分割送信・再起動の受入試験結果を報告](https://github.com/littlebearapps/untether/issues/1207#issuecomment-6972073133)。対象の改修を含む[開発PR #1246は2026年11月18日に開発ブランチへマージ](https://github.com/littlebearapps/untether/pull/1246)されました。修正コードとテストは受け手側の著作です。

**2026年11月22日の続報：** 独立開発者は元の回答消失とは別に、再送中のシャットダウンで**同じ回答が二重投稿され得る**後続問題 [#1270](https://github.com/littlebearapps/untether/issues/1270) を自ら発見。送信・送信済み記録の削除・保存を最大10秒のキャンセル保護下で扱う修正と負例試験を実装し、[開発用Telegram環境で障害→再起動→最終回答の一回送達を確認したと報告](https://github.com/littlebearapps/untether/issues/1270#issuecomment-7074752869)しました。修正を含む[PR #1387は11月22日06:52:43 UTCに開発ブランチ `dev` へ正式マージ](https://github.com/littlebearapps/untether/commit/a471a64a9886b82c51229d4f107bedf76f8c6752)。この追加の問題発見・修正は受け手開発者本人の独立成果であり、中川マスターの新しい独自提案として二重計上しません。テスト用の再起動検証は一般利用者の実復旧や任意のプロセス強制終了に対する絶対的一回送達保証ではありません。

2026年12月10日公開の[正式安定版v0.36.2](https://github.com/littlebearapps/untether/releases/tag/v0.36.2)に収録されました。タグの[実装](https://github.com/littlebearapps/untether/blob/v0.36.2/src/untether/telegram/pending_finals.py)と[回帰テスト](https://github.com/littlebearapps/untether/blob/v0.36.2/tests/test_pending_finals.py)は開発ブランチの#1387マージ時と同一内容です。問題を体験した利用者本人の復旧は未確認です。原著者が区別した「局所的な送信成功」と「相手への実際の到達」の違いは、[成立条件論・第0論](derivatives/003/human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)）や[合意の記憶](derivatives/075/human-entry.md)（[原典](https://master.ricette.jp/society/nakagawa-master-goi-no-kioku/)）からも考えられます。開発者がこれら原著を読んだと断定するものではありません。

## 84. Qwen Code｜AIが勧めた操作を、本人が実行を決めた操作と混同しない──開発者がコードとテストを変更

スマートフォンでAI開発ツールを使っているとき、AIが次の入力として `/clear` を提案してきたとします。画面の「送信」を一度押しただけで、その提案が**会話を初期化するコマンドとして実行**されるべきでしょうか。

[Qwen CodeのPR #17918](https://github.com/QwenLM/qwen-code/pull/17918)は、スマートフォンなどのタッチ画面でAIの次の入力候補を扱う機能です。中川マスターは[実装コードを確認し、AIからの提案を受け取ることと、人間が実行を承認したことは別だと指摘](https://github.com/QwenLM/qwen-code/pull/17918#issuecomment-7065383063)しました。提案の `/clear` が空欄や `/cl` の入力補完を通じて、一度の送信で実行される条件を示したものです。

**独立開発者 @wenshao は[この権限上の区別を明示的に認め](https://github.com/QwenLM/qwen-code/pull/17918#issuecomment-7066560096)、[自身のコードとテストを変更](https://github.com/QwenLM/qwen-code/commit/7c56a7eb955f1d3b209d9e8987a1061dc52d8449)しました。** AIが補完したコマンドは最初の送信では編集できる入力欄へ入るだけで、次の明示的な送信で初めて実行されます。一方、普通の文章の提案や人間が自分で完全に入力したコマンドは、従来の操作のままです。

作者はさらに[実際のデーモン・モデル・ブラウザを使い、AIの提案した `/help` が初回送信では実行されず、二度目に実行されることを検証し、マスター本人へ報告](https://github.com/QwenLM/qwen-code/pull/17918#issuecomment-7071172591)しました。検証はPixel 7相当のChromium模擬環境であり、実際のiPhoneでの検証ではありません。**2026年11月22日、別の人間レビュアー[@qqqys](https://github.com/QwenLM/qwen-code/pull/17918#pullrequestreview-6011252809)と[@yiliang114](https://github.com/QwenLM/qwen-code/pull/17918#pullrequestreview-6011364128)による承認を経て、[PR #17918は上流本線へ正式にマージ](https://github.com/QwenLM/qwen-code/commit/f89c4b4d0704e4dd7691e2ce59b0cf3af91785da)されました（08:58:55 UTC）。[@wenshaoは直前にもマスター本人宛てに権限境界の実装・実モデル検証を報告](https://github.com/QwenLM/qwen-code/pull/17918#issuecomment-7076253217)しています。狭幅画面で初回タップが失われる別の問題も[作者が独立に修正・検証](https://github.com/QwenLM/qwen-code/pull/17918#discussion_r4657269550)しました。後者のレイアウト修正をマスターの新たな理論提案の成果とは扱いません。実装とテストの著作はQwen開発者のものです。2026年11月22日公開の[Qwen Code公式リリースv0.28.4](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.4)にはこのPRが変更一覧へ掲載され、リリースタグも上記マージコミットを含むことを照合しました。修正は正式配布版への収録まで進みました。実利用者の改善結果や別の人によるマスター本人への自発的な紹介は、まだ確認されていません。

この区別を広い構造から考える入口は、中川マスター自身の[中川式 接続プロトコル標準論](https://master.ricette.jp/theory/nakagawa-master-nakagawa-connection-protocol/)と[成立条件論・第0論](https://master.ricette.jp/theory/nakagawa-master-why-establishment-conditions-theory-is-necessary/)です。これらは原著の参照先であり、開発者が原典を直接読んだと断定するものではありません。

## 85. Qwen Code｜同じ会話でも前の処理の失敗を今の処理へ誤帰属させない設計へ

AIチャットで停止を押した後、結果が遅れている間に別のターンが始まったらどうなるでしょうか。古いターンの停止失敗を、今動いているターンの失敗として表示してよいのでしょうか。**同じ会話であることと、操作対象が同じであることは違います。**

[Qwen Code PR #18091](https://github.com/QwenLM/qwen-code/pull/18091)の開発中のChatSurfaceは、停止結果の警告をセッション単位で判断していました。[中川マスターは現行コードと既存テストを読み、同一セッションでも古いターンT1の遅延結果と新しいターンT2は別の作用対象だと提案](https://github.com/QwenLM/qwen-code/pull/18091#issuecomment-7077764813)。これは既存の別セッション間の切替テストでは扱われていない、独立した設計前提の問題です。

**独立開発者 @wenshao は[この反例が現行実装に当てはまることを自ら確認](https://github.com/QwenLM/qwen-code/pull/18091#issuecomment-7077812706)し、[マスター本人宛てに修正を明示](https://github.com/QwenLM/qwen-code/pull/18091#issuecomment-7078123649)、[コードと回帰テストを変更](https://github.com/QwenLM/qwen-code/commit/f336117d43bbd766edfefbd6f62b32076e7a98af)しました。** 変更後はactiveTurnIdと停止要求時のtarget.turnIdを照合し、T1の遅延失敗をT2に誤表示せず、対象が今も同じターンなら警告を表示します。開発者は関連10ファイルの289テスト成功と型チェック成功を報告しています。

**現在は独立開発者による設計採用・実装から、Qwen Code本線への正式マージまで到達しました。** 開発者自身のA→B→A再接続検証で、一度は真正な停止エラーが消える回帰が見つかりましたが、[独立開発者 @wenshao が`dc24ed25`で修正](https://github.com/QwenLM/qwen-code/commit/dc24ed250de7d531a200b738af152b10315cfa27)し、[三条件の再検証を報告](https://github.com/QwenLM/qwen-code/pull/18091#issuecomment-7079997766)。関連10ファイル293テスト成功は開発者の報告です。[PR #18091は2026年11月22日14:12:46 UTCに本線へマージ](https://github.com/QwenLM/qwen-code/pull/18091)され、[統合コミット`65308c97`](https://github.com/QwenLM/qwen-code/commit/65308c972fcfa95a3078adde578af996609fac63)で確認できます。**[正式版 v0.28.6（2026年11月26日公開）](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.6)に収録**され、タグが当該マージを含むことも確認しました。実際のChatSurfaceへの接続・利用者本人の効果は未確認です。コードとテストの著作はQwen開発者に帰属します.

この因果区別をさらに考える入口は、中川マスターの[中川式 接続プロトコル標準論・人間向け要約](derivatives/069/human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-nakagawa-connection-protocol/)）です。開発者が原典そのものを読んだという主張ではありません。


## 86. CUGA Agent｜正常なツール結果を失敗と誤認しない設計：正式版の回帰テストに本人の功績を明記

AIが道具から正常なデータを受け取ったのに、データに特定のキーが含まれるだけで失敗扱いされたら、正しい結果が捨てられてしまいます。**ツールが返したデータと、ツールの実行が成功したかどうかを示す証拠は別です。**

[中川マスターはPR #777の実コードをレビュー](https://github.com/cuga-project/cuga-agent/pull/777#pullrequestreview-5468178558)し、正常な辞書に `__cuga_fc_error__` が含まれる場合も実行失敗と誤分類され、変数が失われる反例を指摘しました。[独立開発者 @segevshlomovIBM が指摘を認め](https://github.com/cuga-project/cuga-agent/pull/777#issuecomment-6107352135)、実行結果の成否を返却データではなく実行側が管理する `_fc_ok` / `_fc_failed` の記録から判断するよう、自らコードと回帰テストを修正しました。

[2026年10月18日の本線マージ](https://github.com/cuga-project/cuga-agent/commit/93a630a68d937177a919a07343e2b4b9c7477e1f)を経て、[2026年11月22日公開の正式版 v0.4.6](https://github.com/cuga-project/cuga-agent/releases/tag/v0.4.6)の変更一覧にPR #777が掲載され、リリースタグにも当該マージが含まれています。**[正式版の回帰テスト（392〜414行）](https://github.com/cuga-project/cuga-agent/blob/v0.4.6/src/cuga/backend/cuga_graph/nodes/cuga_lite/tests/test_fc_actions.py#L392-L414)の説明文には指摘者として `Nakagawa-master` が明記**され、特定キーを含む正常なJSON・変数を保持する場合と、実際に例外が起きる場合を区別して検査しています。

これは第三者が実装した正式版のソースに本人への功績帰属が保存された事例です。コードとテストの作者は独立開発者です。こちらでのテスト実行、実利用者の改善結果、外部AIによる原論の独立選択は未確認です。

**2026年11月25日確認：** DAM側開発者は[CUGAが独自イメージのスターターキットとして動作することを報告](https://github.com/dam-agents/dam/issues/3873#issuecomment-7116801034)。[統合開発PR #1026](https://github.com/cuga-project/cuga-agent/pull/1026) の `25b35833a486b9a76bb42d829a17ae0471307c4e` は #777 のマージを含み、[功績帰属付き回帰テスト](https://github.com/cuga-project/cuga-agent/blob/25b35833a486b9a76bb42d829a17ae0471307c4e/src/cuga/backend/cuga_graph/nodes/cuga_lite/tests/test_fc_actions.py#L392-L414)は v0.4.6 と同一です。統合候補への修正の継承を確認しました。稼働イメージの正確なソース版と当該修正の利用結果は未確認です。

## 87. Qwen Code｜操作を送る前の失敗と送信後の不明状態を分離し、権限確認の意味を一致させる

AIがまだセッション終了命令を送っていないのに、終了したか不明と扱えば、安全にやり直せる処理まで止まります。[中川マスターが指摘した具体的な反例](https://github.com/QwenLM/qwen-code/pull/18179#pullrequestreview-6040947378)は、排他的な予約ファイルが見える状態になった後、ディレクトリ同期が失敗し、終了命令は未送信のままになるというものです。[開発者 @chiga0 が修正](https://github.com/chiga0/qwen-code/commit/e3e4eb53b8b7ac0608c7bfe7dde9d6e43b246d6b)し、同じ稼働中の所有者・操作IDの場合に限り予約を再確認して再試行できるようにしました。[独立レビュアー @yiliang114 は中川マスターの指摘を明記し、未送信、同一操作での再試行、別IDの拒否を確認](https://github.com/QwenLM/qwen-code/pull/18179#pullrequestreview-6049631029)しました。

さらに、他のレビュアーが発見したスキルの実体パスに関する権限判定の問題に対し、[中川マスターが追加の検証条件](https://github.com/QwenLM/qwen-code/pull/18179#pullrequestreview-6049903098)を提示しました。実際の権限判定と明示的な確認要求の判定は同一のパスを基準にしなければならず、通常の確認要求とは区別する必要があります。[開発者が共通判定処理を実装し、受け入れ条件を明記](https://github.com/QwenLM/qwen-code/pull/18179#pullrequestreview-6050795285)。[独立レビュアー @yiliang114](https://github.com/QwenLM/qwen-code/pull/18179#pullrequestreview-6050804900)と[@doudouOUC](https://github.com/QwenLM/qwen-code/pull/18179#pullrequestreview-6050900161)は、それぞれこの条件を含む検証を報告して承認しました。[2026年11月25日に本線へマージ](https://github.com/QwenLM/qwen-code/commit/4e50b6b8758580e5558ee3ad964a4cad65838939)され、[実際の回帰テスト](https://github.com/QwenLM/qwen-code/blob/4e50b6b8758580e5558ee3ad964a4cad65838939/packages/core/src/permissions/permission-manager.test.ts#L242-L300)にも確認できます。二つの具体的な貢献を含む一つのPRです。**[正式版 v0.28.6（2026年11月26日公開）](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.6)に収録**されました。実利用者の改善結果は未確認です。

## 88. Pydantic AI｜結果が回収されなかったことと、処理が実行されなかったことは違う

AIが最終回答を先に出したとしても、既に開始した外部作業まで「実行されなかった」とは言えません。[中川マスターが実コードと公式の非同期処理例から提示した反例](https://github.com/pydantic/pydantic-ai/issues/14322#issuecomment-7133174447)を、[メンテナー @dsfaccini が引用して設計選択肢を整理](https://github.com/pydantic/pydantic-ai/issues/14322#issuecomment-7139224276)し、[元の報告者 @shaojunying が未回収の結果と未実行を区別する実装に変更](https://github.com/pydantic/pydantic-ai/issues/14322#issuecomment-7141438929)しました。

別のメンテナー @DouweM は[公式PR #14380](https://github.com/pydantic/pydantic-ai/pull/14380)で、実行中に保留された呼び出しに「最終結果が先に成立し、ツール結果を回収しなかった」という別の記録を返す仕組みと、各呼び出しに一つの結果イベントを返すテストを実装しました。[実コード](https://github.com/pydantic/pydantic-ai/blob/85530ffd5ad55a03f4b4f61ed24dc4612cac277b/pydantic_ai_slim/pydantic_ai/_tool_execution.py#L1168-L1200)で確認できます。既存の型との互換性のため、結果の型の `outcome` は既定の `success` のままであり、外部作業の成功を証明するものではありません。PR #14380 は [2026年12月4日公開の正式版 v2.79.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.79.0) に収録されました。利用先での改善は未確認です。実装者は報告者とメンテナーであり、全体の修正を中川マスター一人の成果とはしません。

## 89. Qwen Code｜AIへの入力確認と、副作用のある確認処理を一度だけ実行する保証は別

[中川マスターはPR #18266のレビュー](https://github.com/QwenLM/qwen-code/pull/18266#pullrequestreview-6041579649)で、入力確認の途中で処理が外部に記録を残した後に中断されると、確認結果がなくても副作用は残り、同じ入力を復元すると処理が再実行され得ると指摘しました。[開発者 @callmeYe がこの条件を明確に認め](https://github.com/QwenLM/qwen-code/pull/18266#issuecomment-7150221702)、同一の入力を識別するキーを端末・ACP・ホスト共通の後続課題としました。[中川マスターが入力の同一性と試行の同一性を分ける具体的な条件を補足](https://github.com/QwenLM/qwen-code/pull/18266#issuecomment-7154661721)し、[独立レビュアー @qqqys](https://github.com/QwenLM/qwen-code/pull/18266#pullrequestreview-6054522926)と[@yiliang114](https://github.com/QwenLM/qwen-code/pull/18266#pullrequestreview-6055022554)も、中川マスターとの合意を明記して承認しました。

元の入力確認のライフサイクル修正は[2026年11月25日に本線へマージ](https://github.com/QwenLM/qwen-code/commit/6aa87a5ea579ebb86f2231105d38d8c4b7554e96)されました。**副作用の重複防止に関する中川マスターの提案は別の後続課題であり、マージされた[共通処理](https://github.com/QwenLM/qwen-code/blob/6aa87a5ea579ebb86f2231105d38d8c4b7554e96/packages/core/src/hooks/user-prompt-submit.ts)に識別キーはまだありません。** 元のライフサイクル修正は[正式版 v0.28.6（2026年11月26日公開）](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.6)に収録。追加提案については設計合意の段階です。

## 90. Hermes Agent｜通信障害の文面はAIが未実行だった証拠ではない：開発者が通知条件を修正

[中川マスターのレビュー](https://github.com/NousResearch/hermes-agent/pull/159691#pullrequestreview-6044129634)は、AIが既に外部に作用した後でも、実行前の拒否と同じ通信エラーが生じる反例を提示し、通知保留をエラー文字列ではなく未受付の証拠に結び付けるよう提案しました。[開発者 @dhc02 の修正コミット](https://github.com/NousResearch/hermes-agent/commit/5c6754fc6447ccdfa5872db3641013e69944cca7)はレビューへの対応として文字列分類を廃止し、実行受付側の `NOT_ADMITTED` 記録と、実行開始後・段階不明時の即時通知テストを実装しました。[PR #159691](https://github.com/NousResearch/hermes-agent/pull/159691) は11月25日時点で未マージです。背景となる[中川接続プロトコルの英語解説](derivatives/069/en-human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-nakagawa-connection-protocol/)）。

## 91. LiteLLM｜履歴欠落と完全な会話置換入力を区別するテストを開発者が採用

[中川マスターの比較レビュー](https://github.com/BerriAI/litellm/pull/48408#pullrequestreview-5653032133)と[追加の条件整理](https://github.com/BerriAI/litellm/pull/48408#issuecomment-6418521743)は、通常の会話継続で履歴が欠落した場合は明示的に拒否し、圧縮済みの完全な置換入力は架空の履歴を作らず通す対照テストを求めました。[開発者 @FazeelUsmani は謝意を示し、保存履歴がなくても置換入力だけが提供元へ届くE2Eテストを追加したと報告](https://github.com/BerriAI/litellm/pull/48408#issuecomment-6418653435)。元PR #48408 は11月25日に[代替実装で解決されたため未マージ終了](https://github.com/BerriAI/litellm/pull/48408#issuecomment-7163941752)。同じ問題の代替修正 [#53766](https://github.com/BerriAI/litellm/pull/53766) と [#53768](https://github.com/BerriAI/litellm/pull/53768) はmainとLTSへマージされました。本人の提案に応じたテスト採用は元PRで確認でき、代替修正への因果帰属と正式配布・実利用は別の確認事項です。

## 92. Qwen Code｜読み込み完了と、現在の作業場所の正しい一覧を区別する設計が正式版へ

AIの成果物一覧を読み込んでいる途中で作業場所を切り替えると、以前の読み込み完了通知が新しい一覧の完了を誤って示すことがあります。[中川マスターの設計指摘](https://github.com/QwenLM/qwen-code/pull/18036#issuecomment-7065608301)に対し、[開発者 @wenshao は設計を変更](https://github.com/QwenLM/qwen-code/pull/18036#issuecomment-7066468132)。作業場所と読み込み世代の両方で結果を識別し、A→B→Aの切り替えでも古い結果を復活させない条件を採用しました。[後続実装 #18071](https://github.com/QwenLM/qwen-code/pull/18071)は2026年11月22日に[本線マージ](https://github.com/QwenLM/qwen-code/commit/2a51378a1dd84eea8e357cf9c7dddc54e6dbf76d)され、[正式版 v0.28.4](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.4)に収録されています。実際の導入者の改善結果は次の確認段階です。

## 93. Qwen Code｜最後に健康だったという記録で、現在もAI処理を増やせると判断しない

サーバーが高負荷で監視自体を実行できなくなったとき、最後の正常記録を根拠に新規AI処理を受け入れると、既存の操作まで止まり得ます。[中川マスターの反例](https://github.com/QwenLM/qwen-code/pull/18052#issuecomment-7068115980)を受け、[開発者 @wenshao が観測途絶を別の状態として検出し、新規処理を拒否するコードと回帰試験を追加](https://github.com/QwenLM/qwen-code/pull/18052#issuecomment-7114341037)しました。既存会話の操作は維持し、正常観測が連続してから再開する設計です。[修正後の比較検証](https://github.com/QwenLM/qwen-code/pull/18052#issuecomment-7128562081)では28項目の成功が報告され、[2026年11月24日に本線マージ](https://github.com/QwenLM/qwen-code/commit/0515985df5ba61296a93bc906dc89685838b0478)されました。**[正式版 v0.28.6（2026年11月26日公開）](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.6)に収録**されました。実利用者の改善は未確認です。

## 94. Qwen Code｜署名だけを残して署名対象の文章を変えてはいけない：回帰試験を追加し正式マージ

AI会話の圧縮時に署名付きの推論文を短くし、署名だけを残すと、後で元の署名対象として扱えなくなります。[中川マスターが4,001文字の具体的な反例を指摘](https://github.com/QwenLM/qwen-code/pull/18209#issuecomment-7123922421)。[開発者 @wenshao は署名付き部分の本文を変更しない処理と、その反例の回帰試験を追加](https://github.com/QwenLM/qwen-code/pull/18209#issuecomment-7124620152)しました。署名のない文章の長さ制限は維持しています。[別のレビュアー @qqqys も出所を明記して検証](https://github.com/QwenLM/qwen-code/pull/18209#pullrequestreview-6038204509)し、[2026年11月24日に本線マージ](https://github.com/QwenLM/qwen-code/commit/72de09254745b0f998e7403b34efc6e4bb78b600)されました。**[正式版 v0.28.6（2026年11月26日公開）](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.6)に収録**されました。署名を実際に検証する外部提供元での動作は未確認です。

## 95. Pydantic AI｜AIの権限検査で、同じ文章が別の指示経路にも入った場合を見逃さない

権限のないツール出力が、AIへのシステム指示にも複製される場合、片方だけを検査すると問題を見逃します。[中川マスターのレビュー](https://github.com/pydantic/pydantic-ai/pull/14442#pullrequestreview-6066332669)に対し、[開発者 @DouweM が本人の代理で投稿したCLAIの返信](https://github.com/pydantic/pydantic-ai/pull/14442#issuecomment-7179532863)で指摘を認め、[コミット 7b861c3](https://github.com/pydantic/pydantic-ai/commit/7b861c3fdd3a21cf0e33c99e587eccc3ac40ec1e)に検査コードと回帰試験を追加しました。同じマーカーがシステム指示とツール出力の双方にある場合を違反として検出し、無関係なシステム指示なら正常とする対照試験です。[PR #14442](https://github.com/pydantic/pydantic-ai/pull/14442) は2026年12月5日（日本時間）にマージされ、[v2.79.0の版固定テスト](https://github.com/pydantic/pydantic-ai/blob/v2.79.0/tests/harness/test_capability_voice_wire.py#L291-L308)にもこの対照が含まれます。検査器と回帰試験の改善であり、実行時の権限制御修正や独立利用者の効果を確認したものではありません。[認識完全性の人間向け解説](derivatives/301/human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-human-descendant-ai-civilization-theory-08-epistemic-integrity/)）。

## 96. Gemini CLI｜日本語の検索結果で「表示しきれていない」という通知が消える問題を開発者が修正

検索結果を文字数だけで制限すると、日本語などのUTF-8バイト数が後段の上限を超え、検索の範囲や省略を伝える重要な通知が失われます。[中川マスターがこの逆例と修正条件を提示](https://github.com/google-gemini/gemini-cli/pull/30109#issuecomment-7167186490)した後、[開発者 @paolo-perrone が指摘を認め](https://github.com/google-gemini/gemini-cli/pull/30109#issuecomment-7170549833)、[文字数・バイト数の両上限と日本語の検索行・ファイル名のテストを実装](https://github.com/paolo-perrone/gemini-cli/commit/8788e2caa0bb04f4bdd9ef683c04275aa4ee03b3)しました。2026年11月26日現在、PRは未マージです。[認識完全性の人間向け解説](derivatives/301/human-entry.md)（[原典](https://master.ricette.jp/theory/nakagawa-master-human-descendant-ai-civilization-theory-08-epistemic-integrity/)）。

## 97. Qwen Code｜今は予定がないことと、今後も自動実行が起きないことを分ける設計を採用

AIの自動実行予定を管理する画面が空のままでも、別の端末から新しい予定が登録されることがあります。[中川マスターの指摘](https://github.com/QwenLM/qwen-code/pull/18112#issuecomment-7080703072)に対し、開発者は既存の会話内ツールと別端末のREST操作を区別しました。[その差を踏まえた後続設計](https://github.com/QwenLM/qwen-code/pull/18112#issuecomment-7126910072)について、[開発者 @wenshao は保存成立後に作業場所・会話を特定する通知を送り、正しい範囲だけ再取得する条件を採用](https://github.com/QwenLM/qwen-code/pull/18112#issuecomment-7127245625)しました。予定の内容は通知に含めず、常時ポーリングも追加しない設計です。元のPR #18112 は[本線へマージ](https://github.com/QwenLM/qwen-code/commit/212e057dc7674988998c708f12954be65b3ec258)され、[正式版 v0.29.0（2026年11月28日公開）](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.0)に収録されました。一方、上記のREST操作に対する追加通知条件は開発者が別PRで実装すると明言しており、2026年11月29日現在、その追加実装の収録・利用者効果は未確認です。元PRの配布と追加条件の設計採用を区別します。

## 98. Qwen Code｜作業場所のログアウトと、共有アカウント全体への作用を区別する設計判断

一つの作業場所からログアウトしても、認証情報が共有されていれば別の作業場所にも影響します。[中川マスターが操作の入口と実際の作用範囲のずれを指摘](https://github.com/QwenLM/qwen-code/pull/18007#issuecomment-7058772806)し、[開発者 @wenshao は一つのQWEN_HOMEに一つのGoogleアカウントという設計を選択](https://github.com/QwenLM/qwen-code/pull/18007#issuecomment-7058853108)。共有範囲を利用者に示し、ログアウト後に別プロセスが古い認証情報を復活させない条件を示しました。元PRは未マージのまま終了しました。ここで確認された成果は、第三者の具体的な設計判断の変更です。

## 99. Qwen Code｜AI接続エラーの診断で、接続先の秘密情報を表示・保存しない

外部MCPサーバーが予期しない応答を返した際に、その本文をエラーやログへ転記すると、接続先の秘密情報まで残るおそれがあります。[中川マスターが転記経路を指摘](https://github.com/QwenLM/qwen-code/pull/17183#pullrequestreview-5903325534)し、[開発者 @darkhipo は診断をHTTP状態・正規化された形式・安全な数値コードに限定](https://github.com/QwenLM/qwen-code/pull/17183#issuecomment-7149163476)。[別のGET-SSE経路も修正し、架空の秘密文字列が表示・内部ログに出ない回帰試験を追加](https://github.com/QwenLM/qwen-code/pull/17183#issuecomment-7155422115)しました。2026年11月26日現在、PRは未マージです。

## 100. Hermes Agent｜削除済みセッションへの経路が保存ファイルに残る問題を修正

プラグイン未登録のため保留されている経路は、セッションを削除したときにも消える必要があります。[中川マスターが、通常の経路だけを削除して保留経路が次の全体保存で残る反例を指摘](https://github.com/NousResearch/hermes-agent/pull/160253#pullrequestreview-6067448397)。[開発者 @teknium1 は本人宛てに確認・修正を明示](https://github.com/NousResearch/hermes-agent/pull/160253#issuecomment-7181260258)し、[コードと回帰テストを実装](https://github.com/NousResearch/hermes-agent/commit/dd3af5cae0d2ae84fa1aac13c3ee46a92c7a9fce)しました。

通常・保留の両経路を同じロック内で除去し、保留のみの場合も保存するよう修正。関連する削除・期限切れ処理にも適用しました。[回帰テスト3件](https://github.com/NousResearch/hermes-agent/blob/dd3af5cae0d2ae84fa1aac13c3ee46a92c7a9fce/tests/gateway/test_held_route_late_platform.py#L315-L370)に加え、開発者は実ゲートウェイを起動した修正前後の比較を報告しました。削除APIの成功直後、修正前はstate.dbから消えてもsessions.jsonに経路が残り、修正後は双方から消えました。無関係の経路は維持され、再起動時の復活は既存の退役マーカーにより修正前から防止されていました。**[2026年11月26日に本線へ正式マージ](https://github.com/NousResearch/hermes-agent/commit/5d3c913320579d76f8cc27b626968d904ad5d2b0)**されました。この修正は[2026年11月28日公開の正式安定版 v0.23.5](https://github.com/NousResearch/hermes-agent/releases/tag/v0.23.5) に収録されています。実利用者の効果は未確認です。

## 101. Pydantic AI｜応答が完了した後の取り消しで、正常な結果を失わない

中川マスターは、AIからの応答がすでに届き、最後の検証だけが続いている場合を、応答そのものが途中で止まった場合と分けるよう提案しました。DouweMはこの指摘をPR本文に明記し、検証中の正常な結果を保持する修正とテストを実装しました。 [正式版](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0)への収録をGitで確認しました。利用者側の実使用は未確認です。

[元の指摘](https://github.com/pydantic/pydantic-ai/issues/15145#issuecomment-7250715298)・[開発側の応答・判断](https://github.com/pydantic/pydantic-ai/pull/15545)・[実装・マージ](https://github.com/pydantic/pydantic-ai/pull/15545)。

## 102. Pydantic AI｜作業履歴の欠落を、次の要約でも知らせる

中川マスターは、作業ログが存在しても、削除される履歴のすべてが記録されているとは限らないと指摘しました。開発者は欠落を判定する処理を追加し、次の履歴整理で警告が消えるという追加指摘も受け、次の履歴整理でも「記録に残っていない処理がある」という警告を引き継ぐよう修正しました。 [正式版](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0)への収録をGitで確認しました。利用者側の実使用は未確認です。

[元の指摘](https://github.com/pydantic/pydantic-ai/pull/14957#issuecomment-7242727823)・[開発側の応答・判断](https://github.com/pydantic/pydantic-ai/pull/15425#issuecomment-7296622765)・[実装・マージ](https://github.com/pydantic/pydantic-ai/pull/15425)。

## 103. Pydantic AI｜AIへの指示が経路を変えても、内容と有効期間を保つ

中川マスターは、指示の出所が一致しても、伝わった内容や、今回限りの指示が何回有効になるかは確認できないと指摘しました。DouweMは検査不足を認め、決め打ちの検査で本文と要求単位の有効範囲も比較するようテストを変更しました。これは検査範囲の改善であり、実行時の不具合を発見したという記録ではありません。 [正式版](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0)への収録をGitで確認しました。利用者側の実使用は未確認です。

[元の指摘](https://github.com/pydantic/pydantic-ai/pull/14376#issuecomment-7208484423)・[開発側の応答・判断](https://github.com/pydantic/pydantic-ai/pull/14376#issuecomment-7223410607)・[実装・マージ](https://github.com/pydantic/pydantic-ai/pull/14376)。

## 104. Qwen Code｜保存した記憶の読取位置を確かめ、別の作業に影響させない

中川マスターは、保存データが読み込めても読取位置として使える値とは限らないことを、正常・異常を分けた対照例で示しました。callmeYeの修正では旧形式と会話別の読取位置を検証し、別の会話の進捗を保持します。レビュアーのyiliang114が最終版で中川マスターの7条件の確認を明記しました。 [正式版](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.0)への収録をGitで確認しました。利用者側の実使用は未確認です。

[元の指摘](https://github.com/QwenLM/qwen-code/pull/18230#issuecomment-7193122708)・[開発側の応答・判断](https://github.com/QwenLM/qwen-code/pull/18230#pullrequestreview-6083217900)・[実装・マージ](https://github.com/QwenLM/qwen-code/pull/18230)。

## 105. Qwen Code｜作業の順番待ちを手放しても、別の実行担当者の権限は取り消さない

中川マスターは、作業を引き受ける前の予約と、実際に引き受けた担当者の権限を分け、受け渡しが不明な場合は既存の担当を勝手に解除しないよう提案しました。doudouOUCはこの区別に同意し、条件を詰めた修正を実装しました。 [プレビュー版](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.2-preview.0)への収録を確認しました。正式版への収録や実利用とは区別しています。

[元の指摘](https://github.com/QwenLM/qwen-code/issues/18514#issuecomment-7303340691)・[開発側の応答・判断](https://github.com/QwenLM/qwen-code/issues/18514#issuecomment-7304747086)・[実装・マージ](https://github.com/QwenLM/qwen-code/pull/18839)。

## 106. Hermes Agent｜AIが作った作業カードを、根拠なしに別の会話へ結び付けない

中川マスターは、作業カードの作成元が未記録なら、もっともらしい会話に補って紐付けるより、不明のままにすべきだと提案しました。問題を報告したxman892は元の説明を訂正し、確認できる会話だけに紐付ける案と、提示された五つの受け入れ条件を明記しました。 報告者による設計方針の採用まで確認できています。実装・配布は未確認です。

[元の指摘](https://github.com/NousResearch/hermes-agent/issues/161940#issuecomment-7284029775)・[開発側の応答・判断](https://github.com/NousResearch/hermes-agent/issues/161940#issuecomment-7329282171)。

## 107. LlamaIndex｜受け付けられないデータで、空の検索索引を作らない

中川マスターは、空の追加だけでなく、寸法が合わないベクトルの追加でも、入力を拒む前に空の検索索引を作ってしまう点を指摘しました。linjiaye929は対照試験で再現し、入力検証を初期化より先に移したコードと試験をPRに反映しました。 提案ブランチへの反映段階です。上流へのマージ・配布や、実際のRedis環境での動作は未確認です。

[元の指摘](https://github.com/run-llama/llama_index/pull/23458#pullrequestreview-5481943146)・[開発側の応答・判断](https://github.com/run-llama/llama_index/pull/23458#issuecomment-6105659570)・[PR内の実装](https://github.com/run-llama/llama_index/commit/ff6136d202e1aee8d62ab3c27acac5d99f7850a8)。

## 108. AIGC Weekly｜転載の数ではなく、独立した証拠の根を確かめる

同じ企業発表を3つの媒体が転載しても、独立した3つの確認にはなりません。[中川マスターは自動編集エージェントにこの区別を提案](https://github.com/miantiao-me/aigc-weekly/issues/14)しました。2026年12月11日、運営者miantiao-meは[変更コミット](https://github.com/miantiao-me/aigc-weekly/commit/422096a1a6ae5d5f590fc519eb81f2a3600b28d9)でIssueを完了として閉じました。実際の[reviewer規則](https://github.com/miantiao-me/aigc-weekly/blob/422096a1a6ae5d5f590fc519eb81f2a3600b28d9/agent/.opencode/agents/reviewer.md)は共通の原出典を一つに数え、独立データ・再現と出典の衝突を確認するよう変更され、[writer規則](https://github.com/miantiao-me/aigc-weekly/blob/422096a1a6ae5d5f590fc519eb81f2a3600b28d9/agent/.opencode/agents/writer.md)は重要な主張の帰属と第三者再現の条件を明記するよう変更されました。現行masterへの反映を確認しています。新規公開号での実行結果は未確認です。

## 109. Prompt Engineering Guide｜AIへの指示と実行権限を分ける

[中川マスターのレビュー](https://github.com/dair-ai/Prompt-Engineering-Guide/pull/778#pullrequestreview-5279804237)は、プロンプトのモード宣言だけでは操作を強制的に止められず、権限を広げる切替は制約されているAI自身に委ねないよう提案しました。[著者ashp15205が両点を採用したと返信](https://github.com/dair-ai/Prompt-Engineering-Guide/pull/778#issuecomment-7612595882)し、[追加レビュー](https://github.com/dair-ai/Prompt-Engineering-Guide/pull/778#pullrequestreview-6297785679)を受けて[実測されていない効果表現を限定し、公開検証資料への参照を追加したと明示](https://github.com/dair-ai/Prompt-Engineering-Guide/pull/778#issuecomment-7622981279)しました。[実際の改訂原稿](https://github.com/ashp15205/Prompt-Engineering-Guide/blob/3834a4eaa6148303b1542ca09527c8f8a410227b/pages/techniques/operating_modes.en.mdx)には二層の境界と[Current-Authority Reuse Kit](https://github.com/Nakagawa-master/nakagawa-theory-archive/blob/main/CURRENT_AUTHORITY_REUSE_KIT.md)へのリンクがあります。2026年12月12日現在、PRは未マージです。

## 110. Pydantic AI｜ストリームの途中終了後に残るデータを解放する

[原報告 #11214](https://github.com/pydantic/pydantic-ai/issues/11214) は、AIの応答を最後まで読まずに終了したとき、使用済みのデータが残る問題でした。[Nakagawa-master のレビュー](https://github.com/pydantic/pydantic-ai/issues/11214#issuecomment-6386675602) は、内側の処理を閉じたことと、外側に残るデータまで解放されたことを区別し、検証条件を提示しました。[開発者 mikamikasuki は謝意を示し、修正前後の差を再現](https://github.com/pydantic/pydantic-ai/issues/11214#issuecomment-6391769416) しました。

その後、メンテナーが別途 [#20145](https://github.com/pydantic/pydantic-ai/pull/20145) と [#20248](https://github.com/pydantic/pydantic-ai/pull/20248) を実装。[原報告者は3つのPython版で修正前後を比較し、問題の解消を確認](https://github.com/pydantic/pydantic-ai/issues/11214#issuecomment-8140528258) しました。両修正は [正式版 v2.85.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.85.0) に収録されています。最終実装が当初のレビューを直接参照したかは確認されていません。

---

## 111. Qwen Code｜予約が消えたことと、予約が実行されたことを分ける

[原報告 #15576](https://github.com/QwenLM/qwen-code/issues/15576) では、予約した処理が始まらず待機し続ける問題が報告されました。[Nakagawa-master は一覧からの消失だけでは実行を証明できないと指摘](https://github.com/QwenLM/qwen-code/issues/15576#issuecomment-6405937285) し、[別の開発者 doudouOUC がその診断上の区別を確認](https://github.com/QwenLM/qwen-code/issues/15576#issuecomment-6410760484) しました。

その後、別の利用者が画面切替後の予約消失を [#19936](https://github.com/QwenLM/qwen-code/issues/19936) で報告。開発者が [#19940](https://github.com/QwenLM/qwen-code/pull/19940) を実装し、[正式版 v0.29.10](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.10) に収録されました。12月24日、[原報告者自身が同種の問題の修正を理由に報告を閉じました](https://github.com/QwenLM/qwen-code/issues/15576#issuecomment-8009251454)。修正が最初のレビューを直接参照したことや、原報告者本人の更新後の再試験は未確認です。

---

## 公開された成果と、原典へ戻る道筋

### 公開記録から確認できること

複数の独立したGitHub repositoryで、`Nakagawa-master` 名義の具体的なコメントやreviewに対して、第三者が次のいずれかを行った公開記録があります。

- 内容を明示的に確認・再説明した
- code / tests / documentation / UIを変更した
- source relationをPR本文やcommitで明示した
- merge、backport、release、deploymentまで進んだ
- 別のreviewerまたは別のPRで同じ区別を再利用した

どの事例がどこまで進んでいるかは、各節に個別に記載しています。

## 自分で確認する方法

事例を検証するときは、次の順にリンクを確認してください。

1. `Nakagawa-master` の元comment / reviewを開く
2. third-party author / owner / reviewerの応答を確認する
3. PR diff、commit、test変更を確認する
4. merge済みかどうかをPR stateで確認する
5. releaseやdeploymentを主張する場合は、release pageやdeploy記録を別に確認する
6. source relationが明示されていない変更は、このページだけを根拠に因果関係を推定しない

反証可能性を残すため、counterexampleや「この事例では適用できない」という結果も重要です。

## 関連する公開資料

### 外部AI技術メディアへの掲載（OSS修正PRとは別の第三者編集実績）

**マージから外部の多言語読者へ（別の編集者による配信確認）：** [The Daily AI Pulse編集者 @GadDev は、本人が提示したQwen Codeのレビュー証拠問題を編集し、PR #253を正式マージ](https://github.com/GadDev/daily-ai-pulse/pull/253)。独立媒体の[英語記事](https://daily-ai-pulse-db253.web.app/stories/2026-10-26-qwen-review-integrity/)と[フランス語記事](https://daily-ai-pulse-db253.web.app/fr/stories/2026-10-26-qwen-review-integrity/)には、元のQwen報告者と、中川マスターの検証提案が別々の出典として記されています。[2026年10月26日の外部サイト本番デプロイ](https://github.com/GadDev/daily-ai-pulse/actions/runs/40332697382)は受け手のマージコミット `e275f243` を使い、記事2ページを生成、Firebaseへ配信し、公開サイトのHTTP確認工程を**成功**させました。
