# 交付与应用适配

## 内容交付

独立蒸馏不要求使用某个软件的数据结构。根据任务保留来源及覆盖记录、知识与适用条件、实际成立的能力、验证结果；Markdown 或其他清晰格式均可。能力可单项、并列或主从组织，纯知识参考不要求生成 Skill。

成品 Skill 提供原生文件版与完整对话版，两者共享同一份审定内容。原生版所需的本地参考都在自身目录；对话版内嵌必要信息，不依赖缺失文件。来源原件、个人记录与对外包分开存放。目录名称和文件数量由实际内容决定。

## 需要衔接知识应用时

下面是现有知识应用的 v1 兼容格式，不是通用蒸馏模型。仅在目标应用采用此格式时生成 UTF-8 JSON：`{"format":"zhiyu-knowledge-library","version":1,"books":[book]}`。先完成内容与能力判断，再映射字段；不为字段制造知识、主能力、主题或步骤。使用其他应用时可选择它所需的适配方式。

一次独立产品通常一份资料；books 是兼容字段，不要求有书架。课程可把课次映射为章节，原定位另存 locator。

## book

- id：稳定英文/数字/连字符 ID；title、subtitle、authors、edition、summary、thesis、category：字符串，未知可为空，不伪造作者。
- sourceHash：原始材料哈希或明确版本标识；contentRevision：从 1 开始的内容修订号。classification：`type`、`reason`。
- chapters、knowledge、methods、terms、audit：数组。documents：`sources`、`boundaries`、`cheatsheet` 的 Markdown 字符串。
- cover：可选内嵌 `data:image/png|jpeg|webp;base64,...`。展示模板可用生成封面，不请求外部图片。
- framework：可选的整体能力，可能是方法、框架或路由；字段名为兼容用途，不代表认知框架是默认答案。没有整体能力则省略。skillFiles 由打包器生成，勿手工维护另一套内容。

## chapters[]

id 使用 ch01、ch02 等；number 为正整数；title、member（源文件/课次）和 markdown（章节提炼）为字符串；paragraphs 是 `{id,text,locator?}` 数组。段落 ID 可为 S001-P001；PDF/课程 locator 可另存原页码或时间范围，供解释和原文定位显示。正文为可复核文本，不在字段里存命令。

## knowledge[] 与 audit[]

每项包含：id、title、claim、kind（framework/principle/counterexample/case）、chapter、methods（关联方法 ID 数组）、source_status、actions_origin、disposition、reason、actions、conditions、boundaries、source_evidence。

- source_status 按本次来源说明其性质，不等于事实核验结论。兼容显示名称由目标应用维护，扩展类型时同步显示映射；不能为了既有选项改写来源的性质。
- disposition：retain（可迁移）、qualified（限定使用）进入 knowledge；context（解释素材）、reject（不采用为规则）进入 audit。
- actions、conditions、boundaries 是字符串数组。actions_origin 指明作者步骤还是编者转化；不适用的动作可为空数组。
- source_evidence 为非空数组，元素 `{paragraph_id,quote}`；quote 必须逐字存在于同章对应 paragraph.text 中。OCR 引文需要人工核对。
- 可选 lenses 为主题 ID 数组；同一知识跨主题/跨能力时复用 ID，不重复造节点。

## methods[] 与 framework

methods 每项有 id、title、headline、summary、icon、markdown、chapters 和可选 skill。它可承载并列能力，不要求是某个主 Skill 的子项，也不限定能力属于操作方法。仅解释用的资料可没有能力，methods 可为空；应用构建时隐藏空入口，不凑技能。

skill 契约：skillName（小写字母数字连字符）、title、summary、trigger、inputs[]、procedure[]、outputs[]、limits[]、sourceKnowledgeIds[]。可选 example 为根据本次材料构造的演示输入，keywords[] 为路由线索，guideMarkdown 为必要指南。没有演示时不填示例；所有这些字段都不代表执行时的用户事实。instructions 由契约生成原生入口。

framework 如存在则采用同样契约，id 固定 framework，增加 markdown；有真实主题关系时可加 lenses[]，否则省略或为空。每个 lens 为 `{id,title,knowledgeIds[],chapters[]}`。主题和能力数量没有默认值。

## terms[]

`{term,meaning,chapter,paragraph_id}`；出处必须存在。不需要概念表时为空。

## 内容与应用的边界

字段命名仅为兼容用途，UI 应按资料命名。适配器要求文本段落和可匹配的短引文；纯图像、音频或其他定位无法完整表达时，保留原定位和缺口，扩展适配器或改用合适格式，不能伪造文字凑校验。

`scripts/validate_bundle.py BUNDLE.json` 检查此兼容格式的结构、精确引文、关系和契约；不评定材料应该有多少能力或主题，也不证明观点正确。`scripts/emit_native_skills.py BUNDLE.json OUTPUT_DIR` 按数据生成独立技能及带 skillFiles 的资料包，输出目录需为空。它们只处理已经完成的分析，不负责蒸馏和设计。
