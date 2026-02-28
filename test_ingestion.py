from src.ingestion.document_parser import parse_pdf

pdf_path = "sample_documents/sample.pdf"  # change to your actual PDF name

chunks = parse_pdf(pdf_path)

print(f"\nTotal chunks: {len(chunks)}\n")

for c in chunks:
    print(
        f"type={c['type']}, "
        f"page={c['page']}, "
        f"source={c['source']}, "
        f"content_preview={str(c['content'])[:60]}"
    )
