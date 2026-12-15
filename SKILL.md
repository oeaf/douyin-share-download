---
name: douyin-share-download
description: 抖音分享链接下无水印原片。Use when 用户发抖音链接要下载视频/取直链/去水印，或要抖音视频素材。分享页 SSR + 匿名访客凭证 ttwid 取 play_addr，拼 play 直链，不走被签名挡住的网页接口。
---

# 抖音分享页直链下载

## 原理
抖音网页接口被签名挡住，但分享页（iesdouyin.com/share/video/<ID>/）是服务端渲染的。
第一次请求分享页拿到匿名访客凭证 `ttwid` cookie，带 cookie 再请求一次，
页面 `_ROUTER_DATA` 里就有视频 `play_addr`（uri + 带水印的 playwm 地址）。
把 `playwm` 换成 `play` 并指定 `ratio`，即无水印播放直链。

## 用法
```bash
pip install curl_cffi   # TLS 指纹伪装，必需
python3 scripts/douyin_dl.py "https://v.douyin.com/xxxx/"            # 只打印 1080p 直链
python3 scripts/douyin_dl.py "https://v.douyin.com/xxxx/" --download out.mp4
python3 scripts/douyin_dl.py 7715072094724354771 --ratio 720p        # 也可直接给视频ID
```

## 要点
- 移动端 UA（iPhone Safari）+ curl_cffi impersonate=safari_ios；桌面 UA 容易被导去 www 页拿不到数据。
- 必须请求两次：第一次只为拿 ttwid，第二次才有 play_addr。只请求一次是空的。
- ratio 可选 1080p/720p/540p/360p；原片没有的档位会回落，下载后看文件大小判断。
- 直链是 CDN 签名地址，有时效，现取现下，不要存着以后用。
- 拿不到 play_addr 多半是出口被风控，换干净出口重试；不要去硬刚网页接口签名。
- 下载的视频交付给用户前按纪律去元数据（video-scrub）。

## 实测
2026-12-15 实测通：分享短链解析 ID → 两次请求取 uri → 1080p 直链 27.2MB mp4（206 分段可下）。
