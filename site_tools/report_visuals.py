"""Bilingual, responsive figures for the report. The Markdown retains static fallbacks."""
from decimal import Decimal
from html import escape


def caption(number, copy, zh):
    label = f"图 {number}" if zh else f"Figure {number}"
    return f'<figcaption><span>{label}</span> {copy}</figcaption>'


def outcome_strip(zh):
    outcomes = (
        ("win", 9, "胜" if zh else "Wins"),
        ("tie", 4, "平" if zh else "Ties"),
        ("loss", 4, "负" if zh else "Losses"),
        ("open", 1, "未决" if zh else "Unresolved"),
    )
    segments = "".join(
        f'<span class="{key}" style="--count:{count}"></span>'
        for key, count, _ in outcomes
    )
    legend = "".join(
        f'<div class="{key}"><dt>{label}</dt><dd>{count}</dd></div>'
        for key, count, label in outcomes
    )
    return f'<div class="segments" aria-hidden="true">{segments}</div><dl class="outcomes">{legend}</dl>'


def workflow(zh, demo, training):
    steps = (
        ("真实投研委托", "产业链分类太粗，漏掉一家合格的上游供应商。"),
        ("可评分的任务", "交初版清单，按追问复核，并注明入选与排除依据。"),
        ("在 Trajectory 执行", "核对实际交件，将奖励写回生成交件的轨迹。"),
        ("进入优化器", "候选清单题在第 5 步贡献 1 组、2 条轨迹。"),
    ) if zh else (
        ("Research brief", "A broad supply-chain category hid an eligible supplier."),
        ("Scored task", "Submit a shortlist, revisit it on follow-up and cite the evidence."),
        ("Run on Trajectory", "Verify the files and write the reward back to their trajectory."),
        ("Optimizer update", "The shortlist task contributed one group and two trajectories at step five."),
    )
    nodes = "".join(
        f'<li><strong>{title}</strong><p>{copy}</p></li>' for title, copy in steps
    )
    totals = (
        ("attempted_trajectories", "轨迹尝试", "Rollout attempts"),
        ("consumed_trajectories", "轨迹实际入组", "Trajectories used"),
        ("consumed_groups", "组实际入组", "Groups used"),
        ("optimizer_updates", "步 LoRA 更新", "LoRA updates"),
    )
    metrics = "".join(
        f'<div><dt>{local if zh else english}</dt><dd>{training[key]}</dd></div>'
        for key, local, english in totals
    )
    scope = "整轮训练" if zh else "Across the training run"
    link_text = "看交件、追问和评分回放" if zh else "Walk through the submission, follow-up and reward"
    note = "上方追踪一项真实委托。下方为整轮 Trajectory 优化器入组统计。" if zh else "The stages trace one real commission. The totals come from optimizer admission records for the full run."
    return f'''<figure class="evidence workflow" id="workflow">
  <ol class="workflow-steps">{nodes}</ol>
  <div class="run-summary"><p>{scope}</p><dl class="run-metrics">{metrics}</dl></div>
  {caption(1, f'{note} <a href="{demo}">{link_text}</a>。' if zh else f'{note} <a href="{demo}">{link_text}</a>.', zh)}
</figure>'''


def evaluation(zh):
    left = "配对胜负" if zh else "Paired outcomes"
    right = "交件可直接使用" if zh else "Deliverables ready to use"
    internal = "内部投研" if zh else "Internal research"
    external = "外部表格" if zh else "External spreadsheets"
    base = "基座" if zh else "Base"
    tuned = "训后" if zh else "Tuned"
    note = "4 次失利中有 3 处严重退化。" if zh else "Three of the four losses were severe."
    caption_copy = (
        "同一组 18 道留出题，每版每题各做一次。两位评审一致接受的交件才计为可直接使用。"
        if zh else "Both models ran each of the 18 held-out tasks once. A deliverable counted as ready to use only when both reviewers accepted it."
    )
    return f'''<figure class="evidence" id="evaluation">
  <div class="paired-chart">
    <section><h3>{left}</h3>{outcome_strip(zh)}<p class="chart-note">{note}</p></section>
    <section><h3>{right}</h3>
      <table class="readiness">
        <thead><tr><th scope="col">{"题集" if zh else "Tasks"}</th><th scope="col">{base}</th><th scope="col">{tuned}</th></tr></thead>
        <tbody><tr><th scope="row">{internal}</th><td>7/12</td><td>8/12</td></tr><tr><th scope="row">{external}</th><td>0/6</td><td>0/6</td></tr></tbody>
      </table>
    </section>
  </div>
  {caption(2, caption_copy, zh)}
</figure>'''


def trajectory(zh, demo):
    steps = (
        ("读取在途交件", "绑定同一轨迹和所属阶段"),
        ("检查内容并评分", "复算工作簿并逐项核验证据"),
        ("回写与回读", "核对平台记录与本地评分一致"),
    ) if zh else (
        ("Read the submission", "Bind each file to its trajectory and stage"),
        ("Check and grade", "Recalculate workbooks and review evidence"),
        ("Write and read back", "Reconcile the platform reward with the local grade"),
    )
    nodes = "".join(f'<li><strong>{title}</strong><span>{copy}</span></li>' for title, copy in steps)
    official = "https://www.trajectory.ai/field-notes/whats-shipping-2026-12-07#trajectory-goes-multimodal"
    note = (
        f'本实验的写分流程。<a href="{demo}#training">查看本轮训练记录</a> · <a href="{official}">Trajectory 官方界面示例</a>'
        if zh else f'How we wrote rewards back. <a href="{demo}#training">This run’s training evidence</a> · <a href="{official}">Trajectory’s official viewer example</a>'
    )
    return f'''<figure class="evidence" id="trajectory">
  <ol class="reward-flow">{nodes}</ol>
  {caption(3, note, zh)}
</figure>'''


def costs(zh):
    charges = (
        ("正式训练" if zh else "Successful training", Decimal("198.56")),
        ("配对评测" if zh else "Paired evaluation", Decimal("24.23")),
        ("两次零更新尝试" if zh else "Two zero-update attempts", Decimal("1.22")),
    )
    total = sum(amount for _, amount in charges)
    rows = "".join(
        f'<div><dt>{label}</dt><dd>${amount:,.2f}</dd><span class="cost-track" aria-hidden="true"><span style="--share:{amount / total:.3%}"></span></span></div>'
        for label, amount in charges
    )
    title = "平台已入账费用" if zh else "Posted platform charges"
    date = "截至 2026 年 12 月 10 日（北京时间）" if zh else "As of Dec 10, 2026, China time"
    note = "币种为美元。读回时训练费用仍待最终结算。" if zh else "All amounts in USD. The training charge was provisional at readback."
    return f'''<figure class="evidence cost-figure" id="costs">
  <div class="cost-chart"><div class="cost-total"><h3>{title}</h3><p>${total:,.2f}</p><span>{date}</span></div><dl>{rows}</dl></div>
  {caption(4, note, zh)}
</figure>'''
