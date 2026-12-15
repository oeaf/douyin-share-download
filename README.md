# douyin-share-download

抖音分享链接下无水印原片的 Muse Skill：分享页服务端渲染 + 匿名访客凭证（ttwid）取 `play_addr`，拼 `play` 直链，不走被签名挡住的网页接口。

## 安装（给 Muse / Agent）

```bash
git clone https://github.com/oeaf/douyin-share-download ~/workspace/custom-skills/local-douyin-share-download
pip install curl_cffi
```

验收：`python3 ~/workspace/custom-skills/local-douyin-share-download/scripts/douyin_dl.py --help` 能输出用法。

## 用法

见 SKILL.md。核心脚本 `scripts/douyin_dl.py`：传分享链接打印无水印直链，加 `--download 文件` 直接下载。
