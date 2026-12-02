from pathlib import Path

here = Path(__file__).resolve().parent
repo = here.parents[2]
text = (here / "template.html").read_text()
for section in ("machinery", "safety"):
    slot = f"<!-- {section.upper()} -->"
    assert text.count(slot) == 1
    part = (here / f"{section}.html").read_text().strip()
    if f'id="{section}"' not in part:
        part = f'<section id="{section}">{part}</section>'
    text = text.replace(slot, part)
(repo / "domain-sites/sidestreetmakers.com/research/manufacturing/index.html").write_text(text)
