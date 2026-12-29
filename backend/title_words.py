"""動画の題名から「驚き」「驚異的」「驚愕」「驚く」などを外す（2026-12-27・12-30 利用者の指示）。

ニュースの元記事の見出しや AI の作る題名に入っていても、ページの題名・見出し・サムネイルに出さない。
言葉を消すだけでは文が切れるので、よくある言い回しは意味の通る言葉に置き換える（上から順に当てる）。
"""
from __future__ import annotations

import re

_RULES: list[tuple[str, str]] = [
    (r"【驚き】", ""),
    (r"驚きの(声|反応)", "反響"),
    (r"に驚いた話", "の話"),
    (r"も驚き", "も反応"),
    (r"に驚きの", "の"),
    (r"に(?:驚き|驚愕)", "が話題"),
    (r"が驚愕", "が注目"),
    (r"[^！？!?、。｜「」『』\s]{1,8}も驚く", ""),   # 「東宝も驚く異例の…」→「異例の…」（元に無いことを足さない）
    (r"驚くべき", "思いがけない"),
    (r"驚くほど", "とても"),
    (r"が驚異的(?:な|に)?", "が高い"),
    (r"驚異的(?:な|に)?", ""),
    (r"驚異の", ""),
    (r"驚愕の", ""),
    (r"驚きの", ""),
    (r"驚愕", "注目"),
    (r"驚き", "反響"),
    (r"驚いた", "注目した"),
    (r"驚かせる", "引きつける"),
    (r"驚く", "注目する"),
]

# ジョブの中で題名として表に出る欄
TITLE_KEYS = ("title", "display_title", "summary_title", "article_title", "generated_title",
              "source_title", "tweet_author_name", "seo_title")


def clean_title(text: object) -> object:
    if not isinstance(text, str) or "驚" not in text:
        return text
    out = text
    for pat, rep in _RULES:
        out = re.sub(pat, rep, out)
    out = re.sub(r"[ 　]{2,}", " ", out).strip()
    return out or text


def clean_job_titles(data: dict) -> dict:
    """ジョブの題名の欄と script.title から外す（その場で書き換えて返す）。"""
    if not isinstance(data, dict):
        return data
    for key in TITLE_KEYS:
        if key in data:
            data[key] = clean_title(data[key])
    script = data.get("script")
    if isinstance(script, dict) and "title" in script:
        script["title"] = clean_title(script["title"])
    return data
