from docx import Document

doc = Document(r'd:\BaiduSyncdisk\Denny\Trae_boids\XL天线方向图.docx')

print("=== Document Content ===")
for para in doc.paragraphs:
    if para.text.strip():
        print(para.text)

print("\n=== Tables ===")
for i, table in enumerate(doc.tables):
    print(f"\nTable {i+1}:")
    for row in table.rows:
        row_text = [cell.text.strip() for cell in row.cells]
        print(' | '.join(row_text))
