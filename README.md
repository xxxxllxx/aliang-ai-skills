# Aliang AI Skills

这里开源我在真实内容生产中使用的 Codex Skills。第一项是一个以视频制作为主、发布为收尾的中文短视频工作流：在 ChatCut 中完成可编辑视频，导出并检查本地 MP4，再按用户授权发布到抖音和小红书。

## 已开源的 Skill

### `create-publish-chatcut-video-cn`

适合以下任务：

- 继续已有 ChatCut 项目，避免重复生成素材和浪费积分。
- 把中文口播做成 9:16 课件式 Motion Graphics 视频。
- 生成自然中文配音、逐句字幕、低音量背景音乐并完成视听检查。
- 导出本地 MP4，并在明确授权后发布到抖音和小红书。

它会优先复用现有项目资产，把配音作为时间轴主线，检查黑帧、断字、溢出、遮挡、旧配音误用和音量问题。发布阶段会先查重，再分别适配两个平台的标题和正文。

## 前置条件

- 已安装并登录 ChatCut Codex 插件。
- 发布时，Chrome 中已登录目标抖音和小红书账号。
- 本机有 `ffprobe`，或在 macOS 上可使用系统 `mdls`，用于导出文件预检。
- 发布是外部操作，必须由当前请求明确授权；Skill 不会把“做视频”自动扩大成“发布视频”。

## 安装

```bash
git clone https://github.com/xxxxllxx/aliang-ai-skills.git
mkdir -p ~/.codex/skills
cp -R aliang-ai-skills/skills/create-publish-chatcut-video-cn ~/.codex/skills/
```

重新打开 Codex 后，可以这样调用：

```text
使用 $create-publish-chatcut-video-cn 把当前选题做成完整视频，导出后发布到抖音和小红书。
```

也可以只要求制作或导出，Skill 会按当前请求缩小范围。

## 默认制作规格

- 画布：9:16，1080 × 1920，30 fps。
- 时长：通常 60–120 秒，当前请求优先。
- 视觉：课件式 MG 图解，强调漏斗、对比、表格、清单和聊天示例。
- 配音：默认推荐豆包 `yunzhou`（云舟），自然、克制、生活化。
- 音轨：人声 A1，背景音乐 A2，结尾 1 秒淡出。
- 字幕：简体中文逐句字幕，白字深色描边，底部安全区。

## 仓库结构

```text
skills/
└── create-publish-chatcut-video-cn/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/
    │   ├── production-defaults.md
    │   └── platform-publishing.md
    └── scripts/check_video.py
```

## 隐私与安全

公开版不包含个人电脑路径、平台账号、令牌、客户数据或项目素材。平台登录、验证码和发布权限仍由使用者自己的环境控制。请不要把 Cookie、访问令牌或私有素材提交到仓库。

## 贡献

欢迎提交 Issue 或 Pull Request，尤其是：

- 更自然的中文配音参数和试听判断方法。
- 更稳的 ChatCut 时间轴、字幕和导出检查。
- 抖音、小红书发布页面变化后的兼容改进。

## 许可证

[MIT](LICENSE)
