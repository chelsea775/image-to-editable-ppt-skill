# Image to Editable PPT Skill

**简体中文** · [English](README_en.md) · [한국어](README_ko.md)

[![文档](https://img.shields.io/badge/%E6%96%87%E6%A1%A3-%E4%BD%BF%E7%94%A8%E6%8C%87%E5%8D%97-111827)](https://ningzimu.github.io/image-to-editable-ppt-skill/#/) [![支持](https://img.shields.io/badge/%E6%94%AF%E6%8C%81-%E8%8E%B7%E5%8F%96%E5%B8%AE%E5%8A%A9-2CA5E0)](https://t.me/CodexPPT) [![GitHub stars](https://img.shields.io/github/stars/ningzimu/image-to-editable-ppt-skill?style=flat&logo=github&label=stars)](https://github.com/ningzimu/image-to-editable-ppt-skill/stargazers) [![GitHub forks](https://img.shields.io/github/forks/ningzimu/image-to-editable-ppt-skill?style=flat&logo=github&label=forks)](https://github.com/ningzimu/image-to-editable-ppt-skill/forks)

![Image to Editable PPT 项目概览](assets/image-to-editable-ppt-overview.png)

一个用于把图片、PDF、图片版PPT 转成可编辑 PowerPoint 的 skill。它先把输入归一化为逐页任务，再重建为 `.pptx`：可读文字尽量恢复为原生文本框，简单几何尽量恢复为 PowerPoint 形状，复杂视觉元素保留为带来源记录的独立图片资产。

它适合把截图式或图片式幻灯片变成更容易二次编辑的 PPT，让文字、简单形状和视觉素材尽量分开调整。

> [!IMPORTANT]
> **建议在 Codex 中使用“完全访问权限”执行本 skill。**
>
> 本 skill 会执行 OCR、文件读写、页面重建和结果校验。先进封装模式对简单几何优先使用 PPT 原生形状，只有确实需要时才调用内置图片工具，因此比通用全量图片重建流程更轻量。
>
> 如果配置了百度 OCR Token，skill 会用它校正文字框、字号和字号分组；没有 Token 也可以使用离线文字框检测继续运行。
>
> 先进封装模式只使用 Codex 内置 `image_gen.imagegen` 进行必要的局部图片清理或复杂资产处理，不读取图片服务密钥，也不会自动切换其他图片后端。内置工具失败时直接停止对应页面，避免生成内容改变芯片、封装层或设备结构。
>
> ![Codex 完全访问权限设置示意](assets/codex-full-access-permission.png)

> [!WARNING]
> 先进封装模式采用“**结构分类 → 原生形状重建 → 一次预览对比 → 必要时一次定向修正**”的流程。立方体、圆柱体、封装层、焊球阵列、键合线和设备框架不会被无必要地重新生成，从而减少等待时间和 token 消耗，同时保留更高的可编辑性和结构准确性。
>
> 多页输入仍可能需要 page worker 并发处理；单张封装示意图通常可以直接走单页流程。
>
> 对你的常见任务，建议优先使用 `advanced-packaging` profile；只有真实照片、SEM 图或复杂 3D 渲染才保留为独立图片资产。
>
> 该模式的目标不是把每个像素都重新生成，而是把能结构化的部分变成可编辑 PPT 对象，同时对不可拆分的真实图像保持原图保真。
>
> 如果只需要一张不可编辑的修订图片，可以使用普通图片编辑工具；如果需要导师后续调整文字、层厚、箭头或封装结构，则使用本 skill 的先进封装模式。

> [!TIP]
> 本 skill 不负责从文章、报告、大纲或想法直接生成全新 PPT。如果你要做的是“生成一份 PPT”，可以使用 [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill)。
>
> 关于 `codex-ppt` 和 `image-to-editable-ppt` 这两个技能的详细介绍，参见 [skill_duo_intro.pdf](assets/skill_duo_intro.pdf)。该 PPT 由 `codex-ppt` skill 生成，提示词为：“请分别阅读 Codex PPT和 Image to Editable PPT 这两个技能的内容，然后用 Codex PPT 帮我做一个PPT吧，20页，每个技能的介绍10页。”
>
> 另外，关于这个可编辑 PPT Skill 设计和调优的实践经验，可以看这篇文章：[2000 个 GitHub Star 换来的经验：好的 AI Skill 是调出来的，不是写出来的](https://mp.weixin.qq.com/s/LaxWBX-nogHPpSxlk-Vs8Q)。

## 转换效果示例

<table>
  <tr>
    <th>原图</th>
    <th>转换后可编辑效果</th>
  </tr>
  <tr>
    <td><img src="assets/showcase-origin-investment-platform.png" alt="投资平台信息图原图" width="420"></td>
    <td><img src="assets/showcase-editable-ppt-result-investment-platform.png" alt="投资平台信息图转换后可编辑效果" width="420"></td>
  </tr>
  <tr>
    <td><img src="assets/showcase-origin-market-snapshot.png" alt="市场概览原图" width="420"></td>
    <td><img src="assets/showcase-editable-ppt-result-market-snapshot.png" alt="市场概览转换后可编辑效果" width="420"></td>
  </tr>
  <tr>
    <td><img src="assets/showcase-origin-status-report.png" alt="项目进展汇报原图" width="420"></td>
    <td><img src="assets/showcase-editable-ppt-result-status-report.png" alt="项目进展汇报转换后可编辑效果" width="420"></td>
  </tr>
  <tr>
    <td><img src="assets/showcase-origin-mdt-kidney-cancer.jpg" alt="肾癌 MDT 信息图原图" width="420"></td>
    <td><img src="assets/showcase-editable-ppt-result-mdt-kidney-cancer.png" alt="肾癌 MDT 信息图转换后可编辑效果" width="420"></td>
  </tr>
</table>

## 特点

- 适用场景广泛，支持多种输入：单张图片、多张图片、多页 PDF、图片版PPT 到可编辑 `.pptx`。
- 单页/单图输入可由主 agent 本地执行同一页面重建流程；多页输入由主 agent 分派给 page worker/subagent，并按 `max_concurrent_pages` 并行处理。
- 先进封装模式优先用 PPT 原生形状重建可拆分结构，不把简单几何交给图片生成。
- 先进封装模式只使用 Codex 内置 `image_gen.imagegen` 处理必要的局部清理或复杂图像；失败时停止页面，不切换其他图片后端。
- 文字大小与位置由测量驱动：prepare 阶段为每页生成文字标注（框坐标 + 字号 + 字号分组），模型按测量值还原文字，同级文字字号自动保持一致。
- 多张图片按提供顺序生成页面；PDF 和 `.pptx` 保留原页码顺序。
- `.pptx` 输入的页面备注会复制到输出对应页，备注内容不改动。
- 根据具体页面情况决定是否通过已确认 image backend 做图片分层抽取；需要时用稀疏 asset sheet 合并前景素材，优先把图标放在一个素材板上，并保留充足间隙便于后续分离。
- 支持复杂视觉页的混合策略：可编辑文字 + 简单形状 + 独立图片资产。

## 先进封装技术示意图模式

如果输入主要是芯片封装剖面、封装层、立方体/圆柱体、焊球阵列、键合线、工艺流程或封装设备示意图，使用专门的 profile：

```text
editppt prepare package-diagram.png --profile advanced-packaging
```

该模式的核心优化是“原生形状优先、真实图像保真、图片工具严格收敛”：

- 立方体用三个自由形状面重建；圆柱体用矩形主体加上下椭圆重建。
- 芯片、基板和封装层用矩形、透明矩形和线条重建；焊球阵列用重复椭圆；键合线用线条或自由形状。
- 封装设备的框架、平台、旋钮、管路和标签用矩形、圆形、线条及文本组合。
- SEM 图、设备照片和真实 3D 渲染不强制拆解，作为明确记录的原图图片保留；周围文字、箭头和标注仍使用可编辑对象。
- 只有复杂背景被文字遮挡、需要局部清理，或确实不可拆分的复杂资产，才调用 Codex 内置 `image_gen.imagegen`。
- 内置工具失败时直接停止对应页面，不调用其他图片后端。

推荐流程是：一次 OCR（如已配置 Token）→ 结构分类 → 原生形状重建 → 一次预览对比 → 必要时一次定向修正。

## 适用场景

- 把一张或多张 slide 图片重建成可调整文字和元素位置的 PPT。
- 把多张图片或多页 PDF 转成一个多页 `.pptx`。
- 把图片版PPT页面转换为更容易二次编辑的 `.pptx`，并保留原页面备注。
- 复刻单页视觉设计，同时保留文本可编辑性。
- 对比源图与输出页面，定位缺字、错位或资产缺失。

## 运行要求

- 单页/单图输入不需要创建 page worker，但仍必须走同一页面 prompt、产物和 `editppt run record` 校验流程。多页输入需要 agent 能分派 page worker/subagent；如果不能创建 page worker，应换到支持 page worker 的环境执行。
- 先进封装模式要求使用内置 `image_gen.imagegen`；它只服务于必要的局部清理和复杂图像资产，不作为几何结构的默认绘制方式。
- 先进封装模式不需要配置图片服务密钥，也不会调用其他图片后端。
- 百度 OCR Token 是可选项，用于提高中文/英文文字识别、文字框定位和字号分组的准确性；未配置时使用离线检测。

## 图片处理策略

先进封装模式采用严格的内置图片工具策略：

- 新图片只需要描述性 `prompt`；编辑已有图片时必须先查看输入图，再提供 `prompt` 和本地绝对路径 `referenced_image_paths`。
- 不为内置工具虚构 `mask`、`model`、`size`、`quality` 或 `out` 等参数，也不扫描目录猜测“最新文件”。
- 只导入工具明确返回且经过文件有效性验证的结果。
- 内置工具失败时停止页面并报告原因，不调用其他图片后端。
- 因此，先进封装模式不需要配置图片服务密钥。

几何对象始终优先由 PPT 原生对象完成，避免图片生成改变芯片、封装层、设备结构和尺寸关系。

## 文字校正与 OCR Token（推荐）

本 skill 可通过百度 PaddleOCR-VL **校正文字的大小和位置**：转换开始时批量识别输入，为每页生成文字框、字号、字号分组和文字内容，AI 在重建时以这些测量值为准。它只负责文字识别和定位，不负责生成图片。

Token 是可选的。需要更准确的中英文识别时，到百度 AI Studio 申请 Access Token：<https://aistudio.baidu.com/account/accessToken>。具体额度和服务条款以申请页面当前显示为准。

配置 Token 后，使用 `editppt config --paddle-ocr-token <token>` 保存到用户级配置；不要把 Token 写进项目目录、README、提交记录或聊天内容。没有 Token 也能运行，但文字识别和定位精度可能下降。

百度 OCR 不参与几何重建，也不替代 PPT 原生形状策略。

## 已知问题

- 其他 agent 需要支持 skill 加载、文件读写和 CLI 执行；多页任务还需要 page worker/subagent 分派机制。
- 先进封装模式依赖当前 agent runtime 提供 `image_gen.imagegen`；该工具不可用或失败时，相关页面会停止，不会切换其他图片后端，也不会用近似图形替代。
- 先进封装模式通过原生形状优先、一次预览对比和最多一次定向修正降低时间与 token 消耗；复杂照片、SEM 图和真实渲染仍可能需要人工确认。
- 受限于模型基础理解能力和对 skill 的遵循能力，**不保证 gpt-5.5 以下模型的使用效果**。
- 部分图片元素和文字位置可能会有轻微偏移，**不能保证 100% 复刻原始页面**。

## 安装

```text
安装 image-to-editable-ppt 这个 skill，地址是 https://github.com/ningzimu/image-to-editable-ppt-skill
```

安装 skill 后，先进封装模式默认使用原生 PPT 形状和内置 `image_gen.imagegen`；不需要配置图片服务密钥。你可以按需配置百度 OCR Token 来提高文字识别质量。

## 更新

```text
更新 image-to-editable-ppt 这个 skill，地址是 https://github.com/ningzimu/image-to-editable-ppt-skill
```

## 使用方式

在支持显式选择 skill 的 agent 里，可以用对应语法选中 `image-to-editable-ppt`；Codex 中可使用 `$image-to-editable-ppt`。图片、PDF 和 `.pptx` 可以直接粘贴或附加到对话框，也可以提供本地路径：

```text
$image-to-editable-ppt 把这张图片转成可编辑 PPT。
$image-to-editable-ppt 把这些图片转成一个可编辑 PPT。
$image-to-editable-ppt 把 <path-to-deck.pdf> 转成可编辑 PPT。
$image-to-editable-ppt 把 <path-to-image-based.pptx> 转成可编辑 PPT。
```

skill 通常会完成这些步骤：

1. 创建独立任务目录，把输入归一化为 `pages/page_NNN/source.png`；使用 `advanced-packaging` profile 时写入严格的内置图片工具配置。
2. 如果只有 1 页，主 agent 先用 `editppt run dispatch --local` 认领页面，再按同一页面 prompt 本地重建；如果有多页，则按 `max_concurrent_pages` 分批分派给 page worker 重建。
3. 页面重建者（主 agent 本地模式或 page worker）负责自己的页面目录，完成页面重建、自检和 page-local 修正。
4. 每页创建 manifest，重建可编辑文本、简单形状和图片资产。
5. 用 `editppt` 命令记录 dispatch、page result 和 accepted 状态。
6. 主 agent 用 `editppt run finalize` 按页顺序读取已记录的 `manifest.json` 重建最终 `.pptx`，复制 `.pptx` 页面备注，并运行 deck validation。

## 输出结构

输出始终是 PowerPoint `.pptx`：

| 输入      | 输出                                           |
| --------- | ---------------------------------------------- |
| 1 张图片  | 1 页 `.pptx`                                 |
| 多张图片  | 多页 `.pptx`，每张图片 1 页，按提供顺序排列  |
| 多页 PDF  | 多页 `.pptx`，PDF 第 N 页对应输出第 N 页     |
| 图片版PPT | 页数一致的 `.pptx`，原第 N 页对应输出第 N 页 |

只有 `.pptx` 输入会处理页面备注。备注由主 agent 按页原样复制到输出 PPTX：不翻译、不摘要、不改写，也不交给 page worker 处理。

每次转换必须使用一个独立输出目录，所有中间文件和最终结果都保存在其中：

```text
output/image-to-editable-ppt/{job-id}/        # 单次转换任务目录
├── input/                                    # 原始输入文件副本
├── deck_manifest.json                        # 整个 deck 的页面清单和输出配置
├── page_jobs.json                            # 每页分派和完成状态
├── run_state.json                            # 当前任务的整体运行状态
├── notes_manifest.json                       # PPTX 页面备注提取与映射记录
├── final/                                    # 最终输出目录
│   ├── {origin}_edited.pptx                  # 最终可编辑 PPTX
│   ├── validation.json                       # 最终 deck 校验结果
│   └── run_summary.json                      # 本次转换摘要
└── pages/                                    # 按页拆分的重建工作区
    ├── page_001/                             # 第 1 页工作目录
    │   ├── source.png                        # 归一化后的页面源图
    │   ├── page_request.json                 # 页面请求和 image backend
    │   ├── worker-prompt.md                  # 生成给页面重建者的提示词
    │   ├── imagegen-jobs.json                # 本页图片生成/编辑调用和结果记录
    │   ├── assets/                           # 本页拆出的独立图片资产
    │   ├── page.pptx                         # 本页单页 PPTX；record 阶段用于校验和交付性检查
    │   ├── preview.png                       # 本页重建预览图
    │   ├── split_assets_contact.png          # 本页资产切分检查图
    │   ├── manifest.json                     # 本页文本、形状和资产描述；finalize 的权威输入
    │   ├── validation.json                   # 本页校验结果
    │   └── page_result.json                  # 本页产物索引
    └── page_002/                             # 后续页面工作目录
        └── ...
```

## 边界

- 这个 skill 面向输入页面的可编辑重建，不是从零生成整套 PPT 内容。
- 单页/单图输入可由主 agent 本地重建；多页输入通过 page worker/subagent 并行重建。
- 复杂视觉资产在先进封装模式下需要可用的内置图片工具；如果工具不可用，对应页面会校验失败，不会切换其他图片后端，也不会用近似图形替代。
- 对照片、插画、纹理、手绘装饰等复杂视觉元素，通常只能作为独立图片资产移动，不能保证内部对象可编辑。
- 对表格、图表、流程图等结构化区域，会优先保留可编辑语义，但低置信度时应保留为资产并在验证报告里说明。
- 视觉相似不等于可编辑。最终判断应同时看 PPTX 结构、文本覆盖、资产来源和预览/diff。

## 仓库结构

```text
.
├── .github/                              # GitHub 工作流和仓库检查配置
├── skills/                               # Skill 安装包目录
│   └── image-to-editable-ppt/            # 可安装的 image-to-editable-ppt skill
│       ├── SKILL.md                      # skill 入口说明和执行规则
│       ├── agents/                       # Agent 展示用的 skill 元数据
│       ├── cli/                          # 自包含 `editppt` CLI 和确定性 runtime 模块
│       ├── references/                   # 页面重建、状态机、QA 等参考规范
│       ├── prompts/                      # 页面重建 prompt 模板
│       └── scripts/                      # skill 内 prompt 组装脚本
├── AGENTS.md                             # 仓库级协作和编辑规则
├── CHANGELOG.md                          # 用户可见变更记录
├── LICENSE                               # 开源许可证
├── README.md                             # 中文说明文档
├── README_en.md                          # 英文说明文档
└── README_ko.md                          # 韩文说明文档
```

## 支持

遇到问题？请查看[使用文档](https://ningzimu.github.io/image-to-editable-ppt-skill/#/)，加入 [CodexPPT](https://t.me/CodexPPT)，或[提交 Issue](https://github.com/ningzimu/image-to-editable-ppt-skill/issues/new)。

## 许可证

MIT
