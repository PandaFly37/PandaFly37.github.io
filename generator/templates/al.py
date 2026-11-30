# 这段代码是 AI 写的
import json
from pathlib import Path
import os

SITE_TITLE = "PandaFly_37"
BUO_SCRIPT = '''var $buoop = {required:{e:-4,f:-3,o:-3,s:-1,c:-3},insecure:true,style:"bottom",api:2026.10 }; 
function $buo_f(){ 
 var e = document.createElement("script"); 
 e.src = "../update.min.js"; 
 document.body.appendChild(e);
};
try {document.addEventListener("DOMContentLoaded", $buo_f,false)}
catch(e){window.attachEvent("onload", $buo_f)}'''

NAV_LINKS = [("首页", "/"), ("文章", "/articles")]
FOOTER_LINKS = [("首页", "/"), ("项目仓库", "https://github.com/PandaFly37/PandaFly37.github.io")]
FRIEND_LINKS = [
    ("洛谷", "https://www.luogu.com.cn/"),
    ("SuYoKi's Blog", "https://suyoki-ayas.github.io/"),
    ("中央气象台", "https://www.nmc.cn/"),
]


def main(cfg):
    root = Path(os.getenv("GITHUB_WORKSPACE", ".")).resolve()
    saveto_rel = cfg["generate"]["articles"]["saveto"]
    out_dir = root / saveto_rel
    json_path = out_dir / "article_list.json"
    out_html = out_dir / "index.html"

    with json_path.open("r", encoding="utf-8") as f:
        articles = json.load(f)

    item_html = "".join(f'<li><a href="{i["href"]}">{i["title"]}</a></li>' for i in articles)
    nav_html = "".join(f'<a href="{h}">{n}</a>' for n, h in NAV_LINKS)
    foot_html = "".join(f'<li><a href="{h}">{n}</a></li>' for n, h in FOOTER_LINKS)
    friend_html = "".join(f'<li><a href="{h}">{n}</a></li>' for n, h in FRIEND_LINKS)

    page = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="utf-8">
    <title>{SITE_TITLE} - 文章列表</title>
    <link rel="stylesheet" href="/style.css">
</head>
<body>
    <div>
        <div class="header">
            <img src="/logo.svg" alt="[logo]" width="75" height="50" class="header-logo">
            <p class="header-title">{SITE_TITLE}</p>
            {nav_html}
        </div>
        <div class="breadcrumb">
            <p>当前位置：</p>
            <a href="/">(首页)</a>
            <p>/</p>
            <p>文章</p>
            <p>/</p>
            <a href="/articles">列表</a>
        </div>
        <div class="content">
            <div class="main-text">
                <h1>文章列表</h1>
                <ul class="article-list">
                    {item_html}
                </ul>
            </div>
            <div class="sidebar">
                <b>推荐文章</b>
                <p>无</p>
                <b>最新文章</b>
                <p>无</p>
                <b>这两个我还没做呢</b>
            </div>
        </div>
        <div class="footer">
            <div class="links-container">
                <div class="links">
                    <b>链接</b>
                    <ul>{foot_html}</ul>
                </div>
                <div class="links">
                    <b>友链</b>
                    <ul>{friend_html}</ul>
                </div>
            </div>
            <p class="copyright">©{SITE_TITLE}</p>
        </div>
    </div>
    <script>{BUO_SCRIPT}</script>
</body>
</html>'''
    with out_html.open("w", encoding="utf-8") as f:
        f.write(page)
