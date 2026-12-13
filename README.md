# 演示导演 · Slide Director

把材料交给 AI，它先给你 **2～3 种讲法**，推荐最适合听众的一种。你选好后，它再从当前能用的演示工具中挑选合适的一款，制作并检查文件。

适用于 Codex 和 Claude Code。无需登录 GitHub 即可 [查看技能](skills/slide-director/SKILL.md) · [复制纯文本](https://raw.githubusercontent.com/RaymondLiu-co/slide-director/main/skills/slide-director/SKILL.md) · [下载 ZIP](https://github.com/RaymondLiu-co/slide-director/archive/refs/heads/main.zip)

## 先看一个例子

**你**

> 市图书馆要试行夜读，每周四开放到晚上十点，有 40 个座位。帮我做两页现场演示，让读者记住这件事。

**演示导演**

> 你想让读者先记住什么？
>
> **A · 周四晚上可以多读一会儿（推荐）**  
> 大屏上的时钟转到 22:00，停在「每周四开放至 22:00」。翻页后，40 把椅子依次亮起。先讲时间，方便大家安排下一次到馆。
>
> **B · 夜里还有一个读书的位置**  
> 先让一把椅子亮起来，再拉远看到全部 40 个座位。最后一页用「周四，读到晚上十点」收尾。

**你**

> 选 A。现场没网，用浏览器播放，按右方向键翻页。

选好后，它会按这个方向继续制作。你也可以混合两个方向，或者说「你定」。需要交给同事改稿时，直接提出「交付 PPTX，文字和图表要能编辑」。

## 安装

把下面这段话复制给可以访问 GitHub 和本地文件的 Codex 或 Claude Code。

```text
请从 https://github.com/RaymondLiu-co/slide-director 安装 skills/slide-director 到当前工具的个人技能目录。如果已有同名技能，先告诉我，不要覆盖。请保留 scripts、references 和 agents 目录，安装后运行本地检查，告诉我已有的能力和三种配置。未经我同意不要额外安装工具。
```

也可以[下载 ZIP](https://github.com/RaymondLiu-co/slide-director/archive/refs/heads/main.zip)，解压后将 `skills` 下的整个 `slide-director` 文件夹复制到对应目录。以下路径适用于 macOS 和 Linux。

| 工具 | 个人技能目录 | 新对话里这样试 |
| --- | --- | --- |
| Codex | `~/.agents/skills/` | `$slide-director 把这份材料做成五分钟的产品发布演示。` |
| Claude Code | `~/.claude/skills/` | `/slide-director 帮我把这份月报做成可编辑的 PPTX。` |

只想体验提问方式，可以打开[纯文本](https://raw.githubusercontent.com/RaymondLiu-co/slide-director/main/skills/slide-director/SKILL.md)，从「# 演示导演」开始复制正文，粘贴到 AI 对话里，再附上自己的材料。这样可以体验选讲法的过程。本机检查、保存偏好和安装引导需使用完整目录。

## 第一次怎么选

**只安装演示导演就能开始选讲法。** 制作文件需要相应工具。已有合适的工具，直接用即可。

| 常用配置 | 会检查哪些工具 | 适合谁 |
| --- | --- | --- |
| 轻量版 | 只用已有能力，不主动提议安装 | 工作环境固定，想马上开始 |
| 推荐版 | 归藏、Every Slide Is Code、Frontend Slides | 经常做现场演讲、产品发布或网页演示 |
| 完整版 | 全部六款和相关依赖，区分个人技能和独立工程 | 需要更多视觉风格、跨页转场或逐拍控制 |

选择配置不会自动安装。演示导演会说明缺什么、装到哪里、要执行哪些操作，等你同意再处理。你可以只选讲法，也可以直接说「把轻量版设为常用配置」「只检查完整版，先别安装」或「只补齐这次用得上的工具」。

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

- 每次新任务都会结合宿主的技能清单，比较新发现的演示工具。能否生成和检查成品取决于实际安装、依赖和权限。
- 自带的 [本地检查脚本](skills/slide-director/scripts/inventory.py) 只需 Python 3 标准库。默认不联网、不安装、不运行候选技能。没有 Python 时可由 AI 根据宿主清单手动核对。
- 明确选择常用配置后，本机的 Codex 和 Claude Code 共用 `~/.config/slide-director/profile`，只保存档位名称。偏好不会随安装包分发。
- [查看安装来源、依赖和验收方法](skills/slide-director/references/setup.md)。
