from html import escape, unescape
import json
from pathlib import Path
import re

from markdown_it import MarkdownIt

from report_visuals import costs, evaluation, outcome_strip, trajectory, workflow

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY_URL = "https://github.com/whateveropenisgoingtowin/hedge-fund-research-eval-lora-rl"
PAGES_URL = "https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/"
FIGURE = re.compile(r'<figure data-report-figure="([a-z]+)".*?</figure>', re.S)
REPORT_PAGES = {"report.md": "index.html", "report.zh-CN.md": "zh.html"}
RESEARCH_RECORD = ROOT / "dataset/workflow/training-evidence.json"
HTML_LINK = re.compile(r'<a href="([^"\n]+)">([^<]+)</a>')
SITE_LINK = re.compile(r'\]\((?:\./)?((?:dataset/)?[\w.-]+\.html(?:#[\w-]+)?)\)')


def render(source, output, language):
    zh = language == "zh-CN"
    dataset_url = "dataset/index.html" if zh else "dataset/en.html"
    demo = "demo.zh-CN.html" if zh else "demo.html"
    other = "index.html" if zh else "zh.html"
    title, _, _, purpose, method, text = (ROOT / source).read_text(encoding="utf-8").split("\n\n", 5)
    title = title.removeprefix("# ")
    method = method.split(" [", 1)[0]
    markdown = MarkdownIt("commonmark", {"html": True}).enable("table")
    tokens = markdown.parse(text)
    sections = []
    for index, token in enumerate(tokens):
        if token.type == "heading_open" and token.tag == "h2":
            label = tokens[index + 1].content
            anchor = "section-" + str(len(sections) + 1)
            token.attrSet("id", anchor)
            sections.append(f'<li><a href="#{anchor}">{escape(label)}</a></li>')
        for child in token.children or ():
            if child.type == "link_open":
                href = (child.attrGet("href") or "").removeprefix("./")
                if href in REPORT_PAGES:
                    child.attrSet("href", REPORT_PAGES[href])
                elif href == "dataset/README.md":
                    child.attrSet("href", dataset_url)
                elif href == "dataset/workflow/README.md":
                    child.attrSet("href", f"{REPOSITORY_URL}/blob/main/{href}")

    training = json.loads(RESEARCH_RECORD.read_text())["historical_optimizer_run"]
    figures = {
        "workflow": workflow(zh, demo, training), "evaluation": evaluation(zh),
        "trajectory": trajectory(zh, demo), "costs": costs(zh),
    }
    body = markdown.renderer.render(tokens, markdown.options, {})
    body = FIGURE.sub(lambda m: figures.get(m[1], m[0].replace('class="report-visual"', 'class="evidence billing-receipt"')), body)
    body = re.sub(r"(<table>.*?</table>)", r'<div class="table-scroll" tabindex="0">\1</div>', body, flags=re.S)
    switch = "English" if zh else "中文"
    contents = "文章目录" if zh else "Contents"
    demo_text = "任务演示" if zh else "Walkthrough"
    data_text = "RL 题库" if zh else "RL dataset"
    browse_text = "浏览六道投研题" if zh else "Browse the six research tasks"
    report_text = "技术报告" if zh else "Technical report"
    date = "2026 年 12 月 11 日" if zh else "December 11, 2026"
    outcome_heading = "18 道留出题的配对结果" if zh else "18 held-out comparisons"
    outcome_note = "两版模型每题各做一次。4 次失利中有 3 处严重退化。" if zh else "One submission per model per task. Three of the four losses were severe."
    eval_text = "看盲评结果与代表案例" if zh else "See the evaluation and examples"
    description = (
        "看真实投研委托如何改成 RL 任务并进入 Trajectory 训练。浏览六道实际入组任务的题面和证据。"
        if zh else "Follow a real investment research brief into LoRA RL training on Trajectory. Explore six training-linked tasks and their exhibits."
    )

    document = f'''<!doctype html>
<html lang="{language}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)} | Hedge Fund Research Eval — LoRA RL</title>
  <meta name="description" content="{escape(description)}">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta name="twitter:card" content="summary">
  <link rel="stylesheet" href="assets/research-report.css">
</head>
<body class="research-report">
  <a class="skip" href="#article">{"跳到正文" if zh else "Skip to the report"}</a>
  <header class="site-header">
    <div class="page-width header-inner">
      <a class="project" href="index.html"><span>Hedge Fund Research Eval</span><span class="project-kind">LoRA RL</span></a>
      <nav aria-label="{"站点导航" if zh else "Site navigation"}">
        <a href="{demo}">{demo_text}</a>
        <a href="{dataset_url}">{data_text}</a>
        <a href="{REPOSITORY_URL}">GitHub</a>
        <a class="language" href="{other}" lang="{"en" if zh else "zh-CN"}">{switch}</a>
      </nav>
    </div>
  </header>
  <main>
    <div class="hero">
      <div class="page-width hero-inner">
        <div class="hero-copy">
          <p class="issue">{report_text}<span></span><time datetime="2026-12-11">{date}</time></p>
          <h1>{escape(title)}</h1>
          {markdown.render(purpose)}
          <div class="hero-links"><a class="primary-link" href="{dataset_url}">{browse_text}<span aria-hidden="true">↗</span></a><a class="secondary-link" href="{demo}">{demo_text}<span aria-hidden="true">→</span></a></div>
        </div>
        <aside class="hero-result" aria-labelledby="result-heading">
          <h2 id="result-heading">{outcome_heading}</h2>
          {outcome_strip(zh)}
          <p>{outcome_note}</p>
          <a href="#section-2">{eval_text}<span aria-hidden="true">↓</span></a>
        </aside>
      </div>
    </div>
    <div class="page-width report-layout">
      <nav class="contents" aria-label="{contents}"><p>{contents}</p><ol>{''.join(sections)}</ol></nav>
      <article class="report-article" id="article">
        <div class="article-lead">{markdown.render(method or "")}</div>
        {body}
      </article>
    </div>
  </main>
</body>
</html>
'''
    (ROOT / output).write_text(document, encoding="utf-8")


def readme_figure(match, language):
    kind, fragment = match[1], match[0]
    zh = language == "zh-CN"
    caption = re.search(r"<figcaption>(.*?)</figcaption>", fragment, re.S)[1]
    caption = unescape(HTML_LINK.sub(r"[\2](\1)", caption))
    if kind == "workflow":
        path = f"assets/figures/workflow.{language}.png"
        alt = (
            "从投研委托、可评分任务和奖励写回，到实际优化器入组。整轮尝试 196 条轨迹，使用 112 条、32 组，完成 8 步更新。"
            if zh else "Research brief, scored task, verified reward and optimizer admission. The full run tried 196 trajectories and used 112 in 32 groups for eight updates."
        )
    elif kind == "trajectory":
        path = f"assets/figures/reward-flow.{language}.png"
        alt = (
            "按阶段保存交件，独立复算并核验证据，把奖励写回原轨迹，再核对平台记录。"
            if zh else "Capture files by stage, recalculate and check evidence, write the reward back to the same trajectory, and verify the recorded value."
        )
        official = re.search(r'href="([^"]+)"', fragment)[1]
        caption = (
            f"图 3 · 本实验的交件核对与写分流程。 [查看 Trajectory 官方轨迹界面示例]({official})"
            if zh else f"Figure 3 · Submission checks and reward writeback in this run. [Trajectory’s official viewer example]({official})"
        )
    else:
        path = re.search(r'<img src="([^"]+)"', fragment)[1]
        alt = unescape(re.search(r' alt="([^"]+)"', fragment)[1])
    if not (ROOT / path).is_file():
        raise FileNotFoundError(path)
    return f"![{alt}]({path})\n\n*{caption}*"


def render_readme(source, output, language):
    zh = language == "zh-CN"
    title, date, _, purpose, method, body = (ROOT / source).read_text(encoding="utf-8").split("\n\n", 5)
    if zh:
        navigation = (
            f"[English](README.md) · **[浏览六道投研题]({PAGES_URL}dataset/index.html)**"
            f" · [互动演示]({PAGES_URL}demo.zh-CN.html) · [题库与来源](dataset/README.md)"
        )
        cover = "![Hedge Fund Research Eval — 投研委托、可评分任务与 LoRA 更新](assets/figures/readme-cover.zh-CN.png)"
        license_text = "代码采用 [MIT 许可](LICENSE)。报告和合成数据采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。"
    else:
        navigation = (
            f"[中文报告](README.zh-CN.md) · **[Browse the six research tasks]({PAGES_URL}dataset/en.html)**"
            f" · [Walkthrough]({PAGES_URL}demo.html) · [Dataset and provenance](dataset/README.md)"
        )
        cover = "![Hedge Fund Research Eval — research brief, scored task and LoRA update](assets/figures/readme-cover.png)"
        license_text = "Code is available under the [MIT License](LICENSE). The report and synthetic data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)."

    body = FIGURE.sub(lambda match: readme_figure(match, language), body)
    report = "\n\n".join((title, date, purpose, method, body.rstrip()))
    report = SITE_LINK.sub(lambda match: f"]({PAGES_URL}{match[1]})", report)
    (ROOT / output).write_text("\n\n".join((cover, navigation, report, license_text)) + "\n", encoding="utf-8")


def render_followups():
    markdown = MarkdownIt("commonmark")
    folder = ROOT / "dataset/follow-ups"
    for source in sorted(folder.glob("*.md")):
        case, language = source.stem.split(".", 1)
        zh = language == "zh-CN"
        brief = source.read_text(encoding="utf-8")
        label = brief.splitlines()[0].removeprefix("# ")
        viewer, back = ("index.html", "返回题面") if zh else ("en.html", "Back to the task")
        other, switch = ("en", "English") if zh else ("zh-CN", "中文")
        page = f'''<!doctype html>
<html lang="{language}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{case} · {escape(label)}</title>
  <link rel="stylesheet" href="../assets/report.css">
</head>
<body>
  <header class="top"><div class="top-inner">
    <a class="brand" href="../{viewer}#{case.lower()}">{case} · {back}</a>
    <a href="{case}.{other}.html" lang="{other}">{switch}</a>
  </div></header>
  <main class="layout dataset-layout"><article>{markdown.render(brief)}</article></main>
</body>
</html>
'''
        source.with_suffix(".html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    render("report.md", "index.html", "en")
    render("report.zh-CN.md", "zh.html", "zh-CN")
    render_readme("report.md", "README.md", "en")
    render_readme("report.zh-CN.md", "README.zh-CN.md", "zh-CN")
    render_followups()
