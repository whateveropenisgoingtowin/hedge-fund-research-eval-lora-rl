from html import escape
from pathlib import Path
import re

from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parents[1]
REPOSITORY_URL = "https://github.com/whateveropenisgoingtowin/hedge-fund-research-eval-lora-rl"
DATASET_URL = f"{REPOSITORY_URL}/tree/main/dataset"


def render(source, output, language, switch_text, contents, data_text):
    markdown = MarkdownIt("commonmark").enable("table")
    tokens = markdown.parse((ROOT / source).read_text(encoding="utf-8"))
    title = next(
        tokens[index + 1].content
        for index, token in enumerate(tokens)
        if token.type == "heading_open" and token.tag == "h1"
    )
    pages = {"report.md": "index.html", "report.zh-CN.md": "zh.html"}
    sections = []
    for index, token in enumerate(tokens):
        if token.type == "heading_open" and token.tag == "h2":
            label = tokens[index + 1].content
            anchor = "section-" + str(len(sections) + 1)
            token.attrSet("id", anchor)
            sections.append(f'<li><a href="#{anchor}">{escape(label)}</a></li>')
        for child in token.children or ():
            if child.type == "link_open":
                href = child.attrGet("href") or ""
                if href.removeprefix("./") in pages:
                    child.attrSet("href", pages[href.removeprefix("./")])
                if href.removeprefix("./") == "dataset/README.md":
                    child.attrSet("href", DATASET_URL)
    body = markdown.renderer.render(tokens, markdown.options, {})
    body = re.sub(r"(<table>.*?</table>)", r'<div class="table-scroll">\1</div>', body, flags=re.S)
    other = "zh.html" if language == "en" else "index.html"
    document = f'''<!doctype html>
<html lang="{language}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)} | Hedge Fund Research Eval — LoRA RL</title>
  <link rel="stylesheet" href="assets/report.css">
</head>
<body>
  <header class="top">
    <div class="top-inner">
      <a class="brand" href="index.html">Hedge Fund Research Eval — LoRA RL</a>
      <nav aria-label="Hedge Fund Research Eval — LoRA RL">
        <a href="{DATASET_URL}">{data_text}</a>
        <a href="{REPOSITORY_URL}">GitHub</a>
        <a href="{other}" lang="{'zh-CN' if language == 'en' else 'en'}">{switch_text}</a>
      </nav>
    </div>
  </header>
  <main class="layout">
    <nav class="contents" aria-label="{contents}"><p>{contents}</p><ol>{''.join(sections)}</ol></nav>
    <article>{body}</article>
  </main>
</body>
</html>
'''
    (ROOT / output).write_text(document, encoding="utf-8")


if __name__ == "__main__":
    render("report.md", "index.html", "en", "中文", "Contents", "RL dataset")
    render("report.zh-CN.md", "zh.html", "zh-CN", "English", "目录", "RL 数据")
