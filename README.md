# 6AM BBKING Agenda Skill

一个可公开安装的 Codex / WorkBuddy Skill：把 6AM BBKING 的角色接龙、会议通知、旧会单或表格，整理成经过时间线校验的英语优先 A4 会单图。

## 主要能力

- 解析 Standard、Speech Marathon、Workshop、Contest 等会议形式
- 一次收口日期、主题、角色、演讲、点评与特殊环节
- 区分当前确认、待确认和主动省略，不替成员报名或猜姓名
- 自动重算完整时间轴，检查日期/星期、连续性和结束时间
- 生成一份视觉提示词和一份逐字准确的会单内容块
- 有图片生成能力时制作一张插画式 A4 会单；没有时使用离线 HTML 兜底
- 支持用户提供当前官方 Logo、真实二维码和当前俱乐部资料
- 可选生成单页 A4 PDF

## WorkBuddy 安装

在 WorkBuddy 新任务中发送：

```text
请帮我下载安装这个 WorkBuddy Skill：

https://github.com/FelixMaofei/6am-bbking-agenda

Skill 位于仓库根目录，名称为 6am-bbking-agenda。
请直接安装到 ~/.workbuddy/skills/6am-bbking-agenda：目录不存在时 git clone；目录已存在且 origin 是同一仓库时只执行 git pull --ff-only；如果目录属于其他仓库，不要覆盖，先告诉我。
安装后确认 SKILL.md、assets、references、examples 和 scripts 均完整，并运行：
python3 ~/.workbuddy/skills/6am-bbking-agenda/scripts/build_agenda.py ~/.workbuddy/skills/6am-bbking-agenda/examples/valid-standard-meeting.json --validate-only
最后告诉我安装与验证是否成功，以及是否需要重启 WorkBuddy。

如果系统权限不允许你直接安装，请直接下载并准备好 ZIP，然后明确告诉我在“技能 → 添加技能 → 上传技能”中应该选择哪个文件。不要只讲安装原理。
```

手动备选：在 GitHub 页面选择 **Code → Download ZIP**，然后进入 WorkBuddy 的 **技能 → 添加技能 → 上传技能**。

## Codex 安装

在 Codex 中发送：

```text
请用 $skill-installer 安装这个公开 GitHub 仓库根目录里的 Skill：
https://github.com/FelixMaofei/6am-bbking-agenda

Skill path 是 .，安装名称为 6am-bbking-agenda。只安装，不制作会单。安装完成后告诉我。
```

也可以手动安装到当前用户：

```bash
git clone https://github.com/FelixMaofei/6am-bbking-agenda.git ~/.agents/skills/6am-bbking-agenda
```

或安装到单个项目：

```bash
git clone https://github.com/FelixMaofei/6am-bbking-agenda.git .agents/skills/6am-bbking-agenda
```

安装后开始一个新任务；如果 Skill 没有出现，再重启客户端。

## 第一次使用

上传本次会单、角色接龙、会议通知、旧会单图片或表格，然后发送：

```text
请使用已经安装的“6AM BBKING Agenda”技能，根据我上传的资料制作本次 6AM BBKING 会单。

第一步先提取会议日期、时间、主题、今日一词、会议形式、活动顺序、每个环节的负责人和时长。把缺失或冲突的信息一次性问我，不要猜姓名、角色或时间。

等我确认会议事实和完整时间线后，再制作一张英语优先、插画式、A4竖版会单。所有姓名、日期、时间和数字必须与确认稿一致，不要生成假 Logo 或假二维码。

完成后告诉我：
1. 时间线校验结果
2. 最终图片文件位置和尺寸
3. 已检查的文字与版式项目
4. 哪些信息被主动省略
```

使用者不需要手写 JSON。完整会单最好已有：会议日期与起止时间、主题、会议形式、按顺序排列的环节、每项时长和负责人；备稿演讲还要有演讲者、题目、时间和点评人。

## 随包内容

- `SKILL.md`：完整工作流与边界
- `scripts/build_agenda.py`：会议 JSON、时间线和资源校验，并生成离线 A4 HTML
- `scripts/make_a4_print_pdf.py`：把最终 PNG 转为单页 A4 PDF
- `assets/agenda-template.html`：没有图片生成能力时的可编辑兜底模板
- `examples/valid-standard-meeting.json`：匿名标准例会示例
- `examples/valid-speech-marathon.json`：匿名特殊例会示例
- `examples/invalid-meeting.json`：用于验证错误拦截的匿名反例
- `references/`：输入结构、会议规则和视觉工作流

## 品牌、隐私与依赖

- 仓库不包含真实会员名单、会议 ID、会议链接、二维码、联系方式、API 凭据或个人本机路径。
- 仓库不分发 Toastmasters 官方 Logo。使用者可通过 `logo_image` 提供自己有权使用的当前官方素材；未提供时使用文字品牌头部。
- Toastmasters International 的名称与标识属于其各自权利人。本项目是社区制作工具，不代表 Toastmasters International 官方背书。
- 时间线与 HTML 构建需要 Python 3；PNG 转 PDF 另外需要 Pillow（`pip install -r requirements-optional.txt`）。
- MIT License 只覆盖本仓库原创代码和文档，不授予任何商标或第三方素材权利。

欢迎通过 GitHub Issue 或 Pull Request 提交匿名化问题案例和规则改进。提交前请移除会议链接、会议 ID、联系方式、凭据及其他非必要个人信息。
