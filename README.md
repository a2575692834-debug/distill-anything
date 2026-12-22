# 蒸馏万物（distill-anything）

把书籍、课程、文章或成组资料蒸馏成有出处、可复用、可调用的知识与技能。当前仓库发布的是用户提供的 **v2** 技能包。

## 在豆包工作中一句话安装

把下面这段发给豆包工作：

> 帮我从 GitHub 安装技能到当前豆包工作的技能库：仓库 `https://github.com/a2575692834-debug/distill-anything`。克隆完整仓库并把仓库根目录作为一个独立技能安装，技能名为 `distill-anything`，保留 `SKILL.md`、`agents/`、`references/` 和 `scripts/` 全部文件。安装完成后确认技能库能看到“蒸馏万物 / distill-anything”，先不要执行蒸馏任务。

## 一次安装两个技能

如果需要同时安装“知识应用工坊”，把下面这段发给豆包工作：

> 帮我从 GitHub 安装以下两个技能到当前豆包工作的技能库：
>
> 1. `https://github.com/a2575692834-debug/distill-anything`
> 2. `https://github.com/a2575692834-debug/build-knowledge-app`
>
> 分别克隆完整仓库，并把每个仓库根目录作为一个独立技能安装。保留两个仓库中的 `SKILL.md`、`agents/`、`references/`、`scripts/`、`assets/` 全部文件，不要改动技能名 `distill-anything` 和 `build-knowledge-app`。安装完成后确认技能库能看到“蒸馏万物”和“知识应用工坊”，先不要执行任务。

上述安装方式依赖豆包工作对 GitHub 仓库和技能库的支持；如果你的客户端只能手动导入，可先下载本仓库 ZIP，再把整个 `distill-anything` 目录导入技能库。

## 安装后怎么用

上传本次要处理的资料，然后发送类似下面的请求：

> 使用“蒸馏万物”技能处理我上传的资料，目标是（说明你希望得到的能力或产物）。请从正文提炼，保留出处、适用条件、失败信号和能力边界。

典型流程是先蒸馏资料，再用“知识应用工坊”把审定后的结果制作成可离线使用的知识应用。

## 仓库内容

- `SKILL.md`：技能入口与执行规则
- `agents/openai.yaml`：技能显示名称与默认提示词
- `references/`：来源处理、输出契约与技能契约
- `scripts/`：打包与结构校验脚本

本仓库只做发布，不替代对具体资料来源、授权和事实的核查。
