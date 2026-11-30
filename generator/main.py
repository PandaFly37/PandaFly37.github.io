# 这段代码是 AI 改的
import importlib.util
import os
import re
import json
from pathlib import Path
from . import config
from . import errors


def load_func_from_py(file_path: str, func_name: str):
    p = Path(file_path)
    spec = importlib.util.spec_from_file_location(p.stem, p)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    func = getattr(module, func_name)
    return func


def get_article_list_path(cfg) -> Path:
    root = Path(os.getenv("GITHUB_WORKSPACE", ".")).resolve()
    saveto_rel = cfg["generate"]["articles"]["saveto"]
    return root / saveto_rel / "article_list.json"


def reset_article_list(cfg):
    """构建开始，清空列表"""
    p = get_article_list_path(cfg)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8") as f:
        json.dump([], f, ensure_ascii=False, indent=2)


def append_article_item(cfg, title: str, href: str):
    """给模板调用，追加文章条目"""
    p = get_article_list_path(cfg)
    with p.open("r", encoding="utf-8") as f:
        lst = json.load(f)
    lst.append({"title": title, "href": href})
    with p.open("w", encoding="utf-8") as f:
        json.dump(lst, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    project_root = os.getenv("GITHUB_WORKSPACE", ".")
    cfg_file = Path(project_root) / "config.yaml"
    cfg = config.load_config(str(cfg_file))

    templates_root = Path(project_root) / cfg["generate"]["templates"]
    articles_source = Path(project_root) / cfg["generate"]["articles"]["source"]

    # ✅ 第一步：清空清单
    reset_article_list(cfg)

    # 遍历源文件（你原来的逻辑不动）
    for file in articles_source.rglob('*'):
        if not file.is_file():
            continue
        file_text = file.read_text(encoding='utf-8')

        split_pat = re.compile(r'----------\s*(.*?)\s*----------\s*(.*)', re.S)
        pat_sea = split_pat.search(file_text)
        if not pat_sea:
            continue

        block = pat_sea.group(1)
        main_text = pat_sea.group(2)

        title_match = re.search(r'title:\s*(.*?)\s*$', block, re.M)
        tmpl_match = re.search(r'templates:\s*(.*?)\s*$', block, re.M)
        if not title_match or not tmpl_match:
            continue

        title = title_match.group(1)
        tmpl_name = tmpl_match.group(1)

        func_file = templates_root / f"{tmpl_name}.py"
        func = load_func_from_py(str(func_file), 'main')
        func(cfg=cfg, title=title, html_body=main_text)

    # ✅ 全部文章生成完，调用 al.py 生成列表页
    al_func_file = templates_root / "al.py"
    al_main = load_func_from_py(str(al_func_file), 'main')
    al_main(cfg=cfg)
