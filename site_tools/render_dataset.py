"""Render a browsing interface for the release's six standalone tasks."""

import csv
import json
from html import escape
from pathlib import Path
from urllib.parse import quote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile

from markdown_it import MarkdownIt
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "dataset"
MARKDOWN = MarkdownIt("commonmark", {"html": False}).enable("table").disable("image")


def table(rows):
    if not rows:
        return ""
    header = "".join(f"<th>{escape(str(cell or ''))}</th>" for cell in rows[0])
    body = "".join(
        "<tr>" + "".join(f"<td>{escape('' if cell is None else str(cell))}</td>" for cell in row) + "</tr>"
        for row in rows[1:]
    )
    return f'<div class="table-scroll"><table><thead><tr>{header}</tr></thead><tbody>{body}</tbody></table></div>'


def sheet_preview(sheet):
    rows = [row for row in sheet.iter_rows(max_row=8, max_col=6, values_only=True)
            if any(value is not None for value in row)]
    width = max((i + 1 for row in rows for i, cell in enumerate(row) if cell is not None), default=0)
    return table([row[:width] for row in rows])


def markdown_preview(path, contents):
    tokens = MARKDOWN.parse(contents)
    for token in tokens:
        for child in token.children or ():
            if child.type != "link_open":
                continue
            parsed = urlsplit(child.attrGet("href") or "")
            if not parsed.scheme and not parsed.netloc and parsed.path:
                source = (path.parent / parsed.path).resolve()
                if source.is_relative_to(DATASET):
                    relative = quote(source.relative_to(DATASET).as_posix())
                    child.attrSet("href", relative + (f"#{parsed.fragment}" if parsed.fragment else ""))
    return MARKDOWN.renderer.render(tokens, MARKDOWN.options, {})


def preview(path, english):
    if path.suffix == ".xlsx":
        book = load_workbook(path, read_only=True, data_only=False)
        try:
            return "".join(
                f'<details class="sheet"><summary>{escape(sheet.title)}</summary>'
                + sheet_preview(sheet)
                + "</details>"
                for sheet in book
            )
        finally:
            book.close()
    contents = path.read_text(encoding="utf-8")
    if path.suffix in (".csv", ".tsv"):
        rows = list(csv.reader(contents.splitlines(), delimiter="\t" if path.suffix == ".tsv" else ","))
        note = (f"Showing 6 of {len(rows) - 1} rows." if english else f"预览前 6 条，完整版共 {len(rows) - 1} 条。")
        return table(rows[:7]) + (f"<p>{note}</p>" if len(rows) > 7 else "")
    if path.suffix == ".md":
        return markdown_preview(path, contents)
    lines = contents.splitlines()
    excerpt = "\n".join(lines[:14])
    return f"<pre>{escape(excerpt)}{('…' if len(lines) > 14 else '')}</pre>"


def href(case_path, rel):
    target = DATASET / case_path / rel
    if not target.is_file():
        raise FileNotFoundError(target)
    return quote(f"{case_path}/{rel}")


def attachment(case_path, label, path, english):
    local = DATASET / case_path / path
    filename = escape(local.name)
    label_open = "Open source file" if english else "打开完整底稿"
    note = "Source language and submission keys are kept as supplied." if english else "底稿内容及机器读取字段沿用原文件。"
    return f'''<details class="attachment">
  <summary><span class="format">{escape(local.suffix[1:].upper())}</span><span>{escape(label)}</span></summary>
  <div class="attachment-body">
    <p class="file-link"><a href="{href(case_path, path)}">{label_open}</a> <span>{filename}</span></p>
    <p class="file-link">{note}</p>{preview(local, english)}
  </div>
</details>'''


def panel_header(case):
    case_id = case["id"].lower()
    history = "Historical admission" if case["english"] else "历史入组"
    return f'''<header class="case-heading">
  <div class="case-meta"><span class="case-id">{case["id"]}</span><span>{escape(case["category"])}</span></div>
  <h2 id="{case_id}-title">{escape(case["title"])}</h2>
  <p class="run-proof"><strong>{history}</strong> {escape(case["evidence"])}</p>
</header>'''


def case_panel(case, referee, reference_page):
    english = case["english"]
    case_id = case["id"].lower()
    path = f'research_tasks/{case["path"]}'
    card = DATASET / path
    if referee:
        examples = "".join(f'<li><a href="{href(path, example)}">{escape(label)}</a></li>'
                           for label, example in case["samples"])
        guide = "README.zh-CN.md" if not english and (card / "README.zh-CN.md").is_file() else "README.md"
        score, grader, guide_label = ("Reference and controls", "Grader", "Evaluation notes") if english else ("金标与错卷", "评分器", "评分及复跑说明")
        body = f'''<section class="case-section answer">
    <h3>{score}</h3><p>{escape(case["review"])}</p><ul>{examples}</ul>
    <ul><li><a href="{href(path, guide)}">{guide_label}</a></li><li><a href="{href(path, case["grader"])}">{grader}</a></li></ul>
  </section>'''
        if (card / "followup.md").is_file():
            body += f'<section class="case-section"><a href="{href(path, "followup.md")}">{"Second-stage prompt for the operator" if english else "第二轮追问（供评审按时发出）"}</a></section>'
    else:
        brief = case["brief"] if english else case["brief_zh"]
        title, expand, materials, output, link = (
            ("Assignment", "Read the full brief", "Source files", "Deliverables", "Open the separate reviewer area")
            if english else ("委托", "展开完整题面", "题面附件", "交付要求", "打开独立评审区")
        )
        files = "".join(attachment(path, label, name, english) for label, name in case["inputs"])
        deliveries = "".join(f'<li>{escape(description)}</li>' for description in case["delivery"])
        body = f'''<section class="case-section">
    <h3>{title}</h3><p>{escape(case["assignment"])}</p>
    <details class="text-detail"><summary>{expand}</summary><div class="attachment-body">{preview(card / brief, english)}</div></details>
  </section>
  <section class="case-section">
    <h3>{materials} <span class="small-count">{len(case["inputs"])}</span></h3>
    <div class="attachments">{files}</div>
  </section>
  <section class="case-section"><h3>{output}</h3><ul>{deliveries}</ul></section>
  <p class="source-note"><a href="{reference_page}#{case_id}">{link}</a></p>'''
    return f'''<article class="case" id="{case_id}" data-case aria-labelledby="{case_id}-title">
  {panel_header(case)}{body}
  <p class="source-note">{escape(case["input_relation"])}</p>
</article>'''


def translated_case(case, translation, english):
    localized = dict(case, english=english)
    if english:
        localized.update(translation)
        localized["inputs"] = list(zip(translation["input_labels"], (p for _, p in case["inputs"]), strict=True))
        localized["samples"] = list(zip(translation["sample_labels"], (p for _, p in case["samples"]), strict=True))
    return localized


def render_view(cases, english, referee):
    if english:
        title = "Research task reviewer" if referee else "Investment research tasks"
        intro = ("Reference submissions, controls, scoring rules and follow-up prompts."
                 if referee else "Six investment research tasks linked to historical LoRA RL updates. Read the source material and prepare the specified deliverables.")
        switch_label, nav_label, docs_label = "中文", "Cases", "Data and code"
        report, report_label = "../index.html", "Technical report"
    else:
        title = "投研任务评审区" if referee else "投研 RL 任务阅卷室"
        intro = ("参考交件、错误对照、评分细则和第二轮追问。"
                 if referee else "六道来自历史 LoRA RL 实验的投研任务。先读委托与附件，再按要求交件。")
        switch_label, nav_label, docs_label = "English", "任务清单", "数据与代码"
        report, report_label = "../zh.html", "技术报告"
    task_page = "en.html" if english else "index.html"
    referee_page = "reviewer.en.html" if english else "reviewer.html"
    filename = referee_page if referee else task_page
    switch = (("reviewer.html" if english else "reviewer.en.html") if referee else ("index.html" if english else "en.html"))
    target = task_page if referee else referee_page
    target_label = (("Tasks" if referee else "Reviewer area") if english else ("题目区" if referee else "评审区"))
    archive = "reviewer-materials.zip" if referee else "learner-materials.zip"
    archive_label = (("Download evaluation materials" if referee else "Download learner materials")
                     if english else ("下载金标与评分包" if referee else "下载纯学员包"))
    navigation = "".join(
        f'<a class="case-link" href="#{c["id"].lower()}" data-case-link>'
        f'<span class="case-id">{escape(c["id"])}</span><span>{escape(c["title"])}</span></a>'
        for c in cases
    )
    panels = "\n".join(case_panel(c, referee, referee_page) for c in cases)
    document = f'''<!doctype html>
<html lang="{"en" if english else "zh-CN"}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Hedge Fund Research Eval</title>
<link rel="stylesheet" href="../assets/report.css"><link rel="stylesheet" href="../assets/dataset.css">
</head>
<body class="review-page">
  <header class="top"><div class="top-inner">
    <a class="brand" href="{report}">Hedge Fund Research Eval — LoRA RL</a>
    <nav aria-label="{nav_label}"><a href="{target}">{target_label}</a><a href="README.md">{docs_label}</a><a href="{report}">{report_label}</a><a href="{switch}" data-locale-switch>{switch_label}</a></nav>
  </div></header>
  <main class="review-shell">
    <header class="review-intro"><h1>{title}</h1><p>{intro}</p><p class="bundle-link"><a href="{archive}">{archive_label}</a></p></header>
    <div class="review-grid">
      <nav class="case-nav" aria-label="{nav_label}"><h2>{nav_label}</h2>{navigation}</nav>
      <div class="cases">{panels}</div>
    </div>
  </main>
  <script src="../assets/dataset.js" defer></script>
</body>
</html>'''
    (DATASET / filename).write_text(document, encoding="utf-8")


def write_bundles(cases):
    with ZipFile(DATASET / "learner-materials.zip", "w", ZIP_DEFLATED) as learners, ZipFile(DATASET / "reviewer-materials.zip", "w", ZIP_DEFLATED) as reviewers:
        learners.writestr("README.txt", "Learner files only. The operator releases any second-stage prompt separately.\n")
        reviewers.writestr("REVIEWER.txt", "Extract both archives into the same directory. Keep this archive out of the learner environment.\n")
        for case in cases:
            folder = DATASET / "research_tasks" / case["path"]
            learner_paths = {folder / case["brief"], folder / case["brief_zh"]}
            learner_paths.update(p for p in (folder / "learner" / "inputs").rglob("*") if p.is_file() and not p.is_symlink())
            for path in sorted(folder.rglob("*")):
                relative = path.relative_to(folder)
                if (not path.is_file() or path.is_symlink() or "__pycache__" in relative.parts
                        or "prior_rc_inputs" in relative.parts or path.name == ".DS_Store"):
                    continue
                if relative.parts[0] == "learner" and path not in learner_paths:
                    continue
                bundle = learners if path in learner_paths else reviewers
                bundle.write(path, Path(case["path"]) / relative)


def render_dataset():
    cases = json.loads((ROOT / "site_tools/dataset_cards.json").read_text(encoding="utf-8"))
    translations = json.loads((ROOT / "site_tools/dataset_cards.en.json").read_text(encoding="utf-8"))
    for english in (False, True):
        localized = [translated_case(case, translations[case["id"]], english) for case in cases]
        for referee in (False, True):
            render_view(localized, english, referee)
    write_bundles(cases)


if __name__ == "__main__":
    render_dataset()
