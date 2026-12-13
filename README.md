# 演示导演 · Slide Director

把材料交给 AI，它先给你 **2～3 种讲法**，推荐最适合听众的一种。你选好后，它再调用已有的演示工具，制作并检查文件。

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
请从 https://github.com/RaymondLiu-co/slide-director 安装 skills/slide-director 到当前工具的个人技能目录。如果已有同名技能，先告诉我，不要覆盖。安装后检查 SKILL.md 能否读取，并告诉我可以用哪些已有工具制作演示。不要额外安装其他技能。
```

也可以[下载 ZIP](https://github.com/RaymondLiu-co/slide-director/archive/refs/heads/main.zip)，解压后将 `skills` 下的整个 `slide-director` 文件夹复制到对应目录。以下路径适用于 macOS 和 Linux。

| 工具 | 个人技能目录 | 新对话里这样试 |
| --- | --- | --- |
| Codex | `~/.agents/skills/` | `$slide-director 把这份材料做成五分钟的产品发布演示。` |
| Claude Code | `~/.claude/skills/` | `/slide-director 帮我把这份月报做成可编辑的 PPTX。` |

只想体验提问方式，可以打开[纯文本](https://raw.githubusercontent.com/RaymondLiu-co/slide-director/main/skills/slide-director/SKILL.md)，从「# 演示导演」开始复制正文，粘贴到 AI 对话里，再附上自己的材料。

## 制作文件需要什么

演示导演负责理解材料、确认讲法和选择工具。仓库只包含这套技能及其界面配置。生成文件和检查放映效果，需要当前环境具备相应的制作、渲染能力。

- **动态网页演示**可搭配 [Frontend Slides](https://github.com/zarazhangrui/frontend-slides) 等 HTML 演示工具。
- **可编辑 PowerPoint** 需要支持 PPTX 的制作工具。如有公司模板、原生图表或离线要求，请随材料说明。
- **在线协作**需要相应平台的工具和访问权限。演示导演不会自行安装额外技能或公开发布你的演示文件。
