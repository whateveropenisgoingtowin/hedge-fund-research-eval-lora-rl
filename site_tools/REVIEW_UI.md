# Bilingual review interface

The renderer produces separate Chinese and English task pages and reviewer pages. Task views show the brief, source previews and delivery contract. The reviewer area links the reference answers, error controls, scoring rules and staged follow-ups. Language switching preserves the selected case.

To build the pages, install Python 3.10 or later with `markdown-it-py` and `openpyxl`. Place the task directories under `dataset/research_tasks/`. Supply the reviewed catalog as `site_tools/dataset_cards.json` and its English text as `site_tools/dataset_cards.en.json`.

Each catalog entry declares the task ID and path, title, category, historical admission, assignment, source relationship, the two localized brief paths, attachment links, deliverables, reference links and grader path. The English catalog is keyed by case ID and provides English copy with matching attachment and control labels. Use a `learner/inputs/` directory for source files. Keep reference files and any second-stage handoff outside that directory.

Run `python3 -B site_tools/render_dataset.py`. The output includes four HTML pages and two archives. The learner archive contains inputs and first-stage briefs. Extract both archives together to run a grader locally. Expose only the learner archive to model actors, with the host brokering any second stage.
