#!/usr/bin/env python3
"""抖音分享链接 -> 无水印播放直链（分享页 SSR + 匿名访客凭证 ttwid）。

原理：抖音网页接口被签名挡住，但分享页是服务端渲染的。
先请求一次分享页拿到匿名访客凭证 ttwid cookie，再带 cookie 请求，
页面 _ROUTER_DATA 里就有视频 play_addr（uri + 带水印 playwm 地址），
把 playwm 换成 play 并指定 ratio 即无水印直链。

用法：
  python3 douyin_dl.py <分享链接或视频ID> [--ratio 1080p] [--download 输出文件]
依赖：curl_cffi（TLS 指纹伪装）。pip install curl_cffi
"""
import argparse, re, sys
from curl_cffi import requests

UA = {"User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
      "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"}

def resolve_vid(s, link):
    if link.isdigit():
        return link
    r = s.get(link, timeout=30)
    m = re.search(r"/video/(\d+)", r.url)
    if not m:
        sys.exit(f"无法从链接解析视频ID，最终URL: {r.url}")
    return m.group(1)

def get_play_uri(s, vid):
    url = f"https://www.iesdouyin.com/share/video/{vid}/"
    s.get(url, timeout=30)            # 第一次：拿 ttwid 匿名访客凭证
    r = s.get(url, timeout=30)        # 第二次：带凭证，SSR 带 play_addr
    m = re.search(r'"play_addr":\{"uri":"([^"]+)"', r.text)
    if not m:
        sys.exit("分享页未找到 play_addr（可能被风控或视频不可见，换出口重试）")
    return m.group(1)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("link", help="抖音分享链接（v.douyin.com 短链/长链）或视频ID")
    ap.add_argument("--ratio", default="1080p", choices=["1080p", "720p", "540p", "360p"])
    ap.add_argument("--download", metavar="FILE", help="下载到文件（不加则只打印直链）")
    a = ap.parse_args()
    s = requests.Session(impersonate="safari_ios", headers=UA)
    vid = resolve_vid(s, a.link)
    uri = get_play_uri(s, vid)
    direct = f"https://aweme.snssdk.com/aweme/v1/play/?video_id={uri}&ratio={a.ratio}&line=0"
    print(direct)
    if a.download:
        r = s.get(direct, timeout=120)
        r.raise_for_status()
        open(a.download, "wb").write(r.content)
        print(f"已下载 {len(r.content)/1e6:.1f}MB -> {a.download}", file=sys.stderr)

if __name__ == "__main__":
    main()
