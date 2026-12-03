
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

txt_path = Path("data/sample_policies/second_health_policy.txt")
pdf_path = Path("data/sample_policies/second_health_policy.pdf")

text = txt_path.read_text(encoding="utf-8")

doc = SimpleDocTemplate(str(pdf_path), pagesize=A4)
styles = getSampleStyleSheet()

content = []

for line in text.splitlines():
    if line.strip():
        content.append(Paragraph(line, styles["Normal"]))
    else:
        content.append(Spacer(1, 10))

doc.build(content)

print("Second policy PDF created successfully!")
print("Saved at:", pdf_path.resolve())
