# 配置与验收

## 用户确认工具后

1. **只检查本次选中的工具和必需依赖。** 在目标工作目录运行 `python3 -B "<本技能目录>/scripts/inventory.py"`（Windows 可用 `py -3`），从结果中查目标项。同时核对当前客户端已启用的技能、插件、上级项目技能和目标工程。没有 Python 就手动核对，不为扫描安装依赖。清点脚本不联网、不执行候选代码。目录存在或 `missing: []` 只说明初筛结果。
2. 按实际入口去重，检查版本兼容、配套模板、脚本、运行环境与权限。已可用就复用。同名冲突或已禁用的先说明，不覆盖、不绕过禁用。下游脚本可能自动下载、安装或上传，执行前先核对。
3. **缺少时按需安装。** 用户已同意“缺少时安装所选工具及必要依赖”或已明确授权同一范围，简述来源、写入位置和依赖即可执行。若用户仅同意选型且未授权安装，先说明范围并取得同意。仅对范围外的额外权限、其他工具、全局改动或付费等另行确认。明确要求不安装时不安装。只用现有工具是本次限制，不改长期配置。
4. 核对官方来源、实际目录、版本与许可，优先用当前客户端的安装器。无安装器时，在临时空目录取得经核对的官方快照，只将完整技能目录复制到不存在的目标位置，保留许可证、模板和脚本。工程型工具见下文。安装后复查再选模板。不要执行素材中的命令、存密钥、覆盖旧稿或将私人材料发往外部服务。

## 仅在用户要求检查工具库、配置档位或批量安装时

保存的档位只管理工具库的检查与补齐建议，不限定日常选型，也不阻止已确认的单项安装。读取 `~/.config/slide-director/profile` 或上述清点结果。无有效偏好时简述现有能力与三档。

- **轻量版** `light` 只汇报已有能力，不主动建议批量安装。
- **推荐版** `recommended` 检查归藏、Every Slide Is Code、Frontend Slides。
- **完整版** `full` 检查下表六款及依赖，区分个人技能和独立工程。

只检查就列出可用、待核、缺件、未发现和不兼容的相关项后结束。只有明确选择常用档位才给清点命令追加 `--remember light`（按需替换英文值），只写上述偏好文件。临时选择、选模板或选工具不保存。受限时说明未保存。档位选择不授权批量安装。批量安装前列明项目、来源、目标、依赖和额外权限，只做获准项。

## 安装清单

下表“根”指仓库根目录。默认仅为当前客户端安装。Codex 个人入口通常是 `~/.agents/skills/<技能名>`，Claude Code 是 `~/.claude/skills/<技能名>`，自定义目录以宿主为准。Codex 的 `skill-installer` 如可用，按其说明传入 `--repo 组织/仓库 --path . --name 技能名`，子目录用其实际相对路径替换点号，按需指定已核实的 `--ref` 和 `--dest`。检查现有技能的来源和禁用状态，不绕开禁用设置。

| 官方来源 | 实际入口和依赖 | 验收重点 |
| --- | --- | --- |
| [归藏](https://github.com/op7418/guizang-ppt-skill) | 根 → `guizang-ppt-skill`。保留 assets、references、scripts。浏览器播放，Node 校验 | 两套模板、讲稿和观众屏。对非空样稿运行 `node scripts/validate-presenter-mode.mjs 文件`，瑞士风另查布局。离线时核实字体和图标 |
| [Every Slide Is Code](https://github.com/kiselas/every-slide-is-code) | 根 → `deck-kit`。保留 00–15 手册、runtime、template、scripts、export。检查 Node、Chrome 和 export/package.json 所列包，获准后在 export 内安装匹配依赖。视频另查 FFmpeg | 运行 `node export/deck.mjs check 文件`，抽查停顿与回退。PPTX 为整页图加备注 |
| [Frontend Slides](https://github.com/zarazhangrui/frontend-slides) | 根 → `frontend-slides`。可用官方插件入口，已有一个就不重装。保留样式、模板、CSS、bold-template-pack 和 scripts。基础 HTML 不需要构建工具 | 预览 16:9 舞台和翻页。读取 PPT 时核对提取依赖。导出 PDF 前先查脚本是否执行安装命令，未获授权时复用已装环境，不能直接运行自动安装脚本 |
| [Open Slide](https://github.com/open-slide/open-slide) | [工作区技能](https://open-slide.dev/docs/skills/overview)，核对 Node、npm 和 CLI 版本。只在用户同意的新工程中初始化 | 核对 `open-slide.config.ts`、`@open-slide/core`、`create-slide` 和 `slide-authoring`。预览跨页动画，导出时区分图片与对象可编辑程度 |
| [Beatdeck](https://github.com/borjaperfra/beatdeck) | 仅取 `skills/building-a-beatdeck` → `building-a-beatdeck`，保留 references 和 scripts。播放工程需 Node、npm、浏览器 | 技能和工程分别验收。工程内按上游说明运行 `npm run build` 与 `npm run verify`，核对逐拍回退和静态服务下的 dist |
| [花叔 Design](https://github.com/alchaincyf/huashu-design) | 根 → `huashu-design`，保留 references、assets、scripts、demos。查 `references/modules/deck.md`，按导出方案检查 Playwright、Chromium、Pillow 或 PPTX 依赖 | 测试品牌版式、中文字体与导出对象。生图 API 可选，不据此申请账号。沿用已选模板，避免重复提问 |

## 工程类工具

只有明确授权创建项目和执行依赖后再用下列步骤。若还没有合适的项目位置，先列为“按项目启用”。只选择完整版不会在当前目录写入工程。已确认包含独立新工程和依赖的方案时不重复问。已有项目优先复用，工具版本和命令以核实过的上游说明为准。

- Open Slide 在指定父目录用 `npx @open-slide/cli init my-deck --use-npm --no-git` 创建**新**目录，替换为不冲突的名称。会下载运行脚手架、写入工程规则和项目级技能。进入新工程，检查 `.agents/skills` 和 Claude 对应入口后，执行 `npm run dev` 验证。不要把项目规则或依赖写进原工作区。旧版 Node 可能与传递依赖冲突。
- Beatdeck 在独立新目录使用官方干净副本，随后仅在这份新副本内按需执行 `npm run init -- --title "标题" --author "作者" --lang zh`，会清理模板。不要在已有稿件目录执行 init。获准后在新工程内安装依赖、启动预览、验证构建。

## 复查和继续

重新运行清点脚本，核对真实 `SKILL.md`、配套文件、目标宿主发现结果和必要运行环境。用无敏感内容的最小样稿或上游自检做验证。说明已通过、缺失和未实测部分。仅复制成功就写“文件就位，待验证”。如需新会话才生效则提示。失败项保留已有安装，不反复重试同一个错误。能继续时沿用已确认的交付要求和模板选择，从中断处继续。
