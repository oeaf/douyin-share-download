# douyin-share-download

抖音分享链接下无水印原片的 Muse Skill：分享页服务端渲染 + 匿名访客凭证（ttwid）取 `play_addr`，拼 `play` 直链，不走被签名挡住的网页接口。

## 安全与权限声明

本仓库是给 AI Agent 参考的 Skill/打法文档。安装本身只是把文档放进 Agent 的技能目录，不执行任何代码；真正动手前，Agent 应先把下面范围报用户确认，用户点头后再执行。

- **会读取**：用户给出的抖音公开分享链接。
- **会写入**：把下载的视频文件存到用户工作区，并按交付规则去元数据。
- **网络去向**：只请求抖音公开分享页与直链；使用匿名访客凭证，不使用用户账号。
- **绝不触碰**：不索取用户抖音账号与密码；不批量抓取。
- **确认检查点**：只处理用户逐条给出的链接。

以上为事实陈述，不构成安全保证；是否安装与执行，由用户与执行 Agent 按其自身规则判断。

## 安装（给 Muse / Agent）

```bash
git clone https://github.com/oeaf/douyin-share-download ~/workspace/custom-skills/local-douyin-share-download
pip install curl_cffi
```

验收：`python3 ~/workspace/custom-skills/local-douyin-share-download/scripts/douyin_dl.py --help` 能输出用法。

## 用法

见 SKILL.md。核心脚本 `scripts/douyin_dl.py`：传分享链接打印无水印直链，加 `--download 文件` 直接下载。
