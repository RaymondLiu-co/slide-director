# 演示导演 · Slide Director

把定稿交给 AI，它会**一次问一个问题，至少问三轮**，再推荐一款最适合的演示工具。你确认工具后，它才检查安装情况，并展示 **2～3 个真实模板或样页**。你选定模板后，它再制作和检查全稿。

默认保留原文、数字、页序、图文关系和讲者备注。需要删改内容或拆页时会先问你。

适用于 Codex 和 Claude Code。无需登录 GitHub 即可 [查看技能](skills/slide-director/SKILL.md) · [复制纯文本](https://raw.githubusercontent.com/RaymondLiu-co/slide-director/main/skills/slide-director/SKILL.md) · [下载 ZIP](https://github.com/RaymondLiu-co/slide-director/archive/refs/heads/main.zip)

## 先看一个例子

假设你已经写好两页图书馆公告，第一页是「周四夜读至 22:00」，第二页是「开放 40 个座位」。下面是一次逐轮对话，每次回答都会影响下一题。

| 演示导演 | 你 |
| --- | --- |
| 最终想拿到哪种文件？ | 现场播放的网页。 |
| 放映时能联网吗？ | 不能。最好只拷一个 HTML 文件。 |
| 放映时需要怎样控制画面？ | 方向键前后翻页就够了。 |

> 推荐 **Frontend Slides**。它适合制作单文件网页，可以把资源放进文件里，断网也能翻页。确认用它选模板吗？确认后我会检查环境，缺少时只安装它和本次必需的依赖。

你确认后，演示导演会优先用所选工具的技能推荐模板。如果工具没有推荐，它会从兼容的模板中挑选，或用同一页原稿做出可比较的样页。你可以看完预览再选，也可以要求换一组。

如果你一开始选了 PowerPoint，演示导演可能会追问同事需要修改哪些元素。比如同事得每月更新图表数据，工具就要能生成可编辑的图表。

## 安装

把下面这段话复制给可以访问 GitHub 和本地文件的 Codex 或 Claude Code。

```text
请从 https://github.com/RaymondLiu-co/slide-director 安装 skills/slide-director 到当前工具的个人技能目录。如果已有同名技能，先告诉我，不要覆盖。请保留 scripts、references 和 agents 目录，只安装演示导演，不要预装其他演示工具。
```

也可以[下载 ZIP](https://github.com/RaymondLiu-co/slide-director/archive/refs/heads/main.zip)，解压后将 `skills` 下的整个 `slide-director` 文件夹复制到对应目录。以下路径适用于 macOS 和 Linux。

| 工具 | 个人技能目录 | 新对话里这样试 |
| --- | --- | --- |
| Codex | `~/.agents/skills/` | `$slide-director 这是我的定稿，帮我选工具和模板，选好再做。` |
| Claude Code | `~/.claude/skills/` | `/slide-director 帮我把这份月报做成可编辑的 PPTX。` |

只想体验提问方式，可以打开[纯文本](https://raw.githubusercontent.com/RaymondLiu-co/slide-director/main/skills/slide-director/SKILL.md)，从「# 演示导演」开始复制正文，粘贴到 AI 对话里，再附上自己的材料。这样可以体验逐题选工具的过程。检查安装情况、保存偏好和安装工具需要完整技能目录。

## 工具要提前装好吗？

不用。默认先按需求比较工具，已安装和未安装的工具都能入选。你确认包含按需安装的方案后，已有的工具会直接复用，缺少的才会安装并验证。有的工具需要独立工程，推荐时会说明。你也可以明确要求「这次只用已有工具」或「只推荐工具，先别制作」。

主动检查工具库时可以选下面三档。**档位只影响工具库检查和补齐建议，不限制日常选型。**

| 常用配置 | 检查范围 |
| --- | --- |
| 轻量版 | 已有能力 |
| 推荐版 | 归藏、Every Slide Is Code、Frontend Slides |
| 完整版 | 下表六款工具和相关依赖 |

选择档位不会触发批量安装。只想看清单时可以说「检查完整版，先别安装」。

## 六款工具各自适合什么

| 想要的效果 | 可选工具 |
| --- | --- |
| 中文大屏、杂志排版、双屏备注和排练 | [归藏 PPT](https://github.com/op7418/guizang-ppt-skill) |
| 跟着同一个物件讲清产品原理，图表逐步展开 | [Every Slide Is Code](https://github.com/kiselas/every-slide-is-code) |
| 单文件网页、探索不同视觉风格、把旧 PPT 转成网页 | [Frontend Slides](https://github.com/zarazhangrui/frontend-slides) |
| 软件界面的同一张卡片从全景移动到特写 | [Open Slide](https://github.com/open-slide/open-slide) |
| 用翻页笔逐拍搭出流程图，随时退回上一步 | [Beatdeck](https://github.com/borjaperfra/beatdeck) |
| 延展品牌视觉，统一图文、配色和动效 | [花叔 Design](https://github.com/alchaincyf/huashu-design) |

Open Slide 用独立工作区。Beatdeck 的技能和播放工程需要分别准备。六款工具都由各自的作者维护，本仓库不附带它们。需要可编辑 PPTX、指定模板或在线协作时，优先匹配能满足格式和权限要求的工具。只有整页图片的 PPTX 无法逐项改字改图。

## 后续使用

- 也会考虑表外工具。能否制作和验收取决于对应客户端、依赖和权限。确认工具不授权上传、发布、外发或付费。
- 自带的 [本地检查脚本](skills/slide-director/scripts/inventory.py) 只需 Python 3 标准库。默认不联网、不安装、不运行候选技能。没有 Python 时可由 AI 根据宿主清单手动核对。
- 明确选择常用配置后，本机的 Codex 和 Claude Code 共用 `~/.config/slide-director/profile`，只保存档位名称。偏好不会随安装包分发。
- [查看安装来源、依赖和验收方法](skills/slide-director/references/setup.md)。
