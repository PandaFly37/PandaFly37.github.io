# 这段代码是 AI 改的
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


def get_list_path(cfg) -> Path:
    root = Path(os.getenv("GITHUB_WORKSPACE", ".")).resolve()
    saveto_rel = cfg["generate"]["articles"]["saveto"]
    return root / saveto_rel / "article_list.json"


def reset_article_list(cfg):
    p = get_list_path(cfg)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8") as f:
        json.dump([], f, ensure_ascii=False, indent=2)


def append_article_item(cfg, title: str, href: str):
    p = get_list_path(cfg)
    with p.open("r", encoding="utf-8") as f:
        lst = json.load(f)
    lst.append({"title": title, "href": href})
    with p.open("w", encoding="utf-8") as f:
        json.dump(lst, f, ensure_ascii=False, indent=2)


def render_single(title: str, html_body: str, rel_href: str) -> str:
    nav_html = "".join(f'<a href="{h}">{n}</a>' for n, h in NAV_LINKS)
    foot_html = "".join(f'<li><a href="{h}">{n}</a></li>' for n, h in FOOTER_LINKS)
    friend_html = "".join(f'<li><a href="{h}">{n}</a></li>' for n, h in FRIEND_LINKS)

    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="utf-8">
    <title>{SITE_TITLE}</title>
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
            <a href="/articles">文章</a>
            <p>/</p>
            <a href="{rel_href}">{title}</a>
        </div>
        <div class="content">
            <div class="main-text" style="width: 100%;">
                {html_body}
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


def main(cfg, title: str, html_body: str):
    root = Path(os.getenv("GITHUB_WORKSPACE", ".")).resolve()
    saveto_rel = cfg["generate"]["articles"]["saveto"]
    out_dir = root / saveto_rel
    out_file = out_dir / f"{title}.html"
    out_dir.mkdir(parents=True, exist_ok=True)

    rel = out_file.relative_to(root).as_posix()
    href = "/" + rel

    page = render_single(title, html_body, href)
    with out_file.open("w", encoding="utf-8") as f:
        f.write(page)

    append_article_item(cfg, title, href)
