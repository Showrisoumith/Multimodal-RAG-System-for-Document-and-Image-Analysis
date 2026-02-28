import os
from src.ingestion.document_parser import parse_pdf
from src.embeddings.model_loader import embed_text, embed_image
from src.vector_store.chroma_manager import add_to_index



def ingest_folder(folder_path: str):
    doc_counter = 0

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if file.endswith(".pdf"):
            chunks = parse_pdf(file_path)
        else:
            continue

        for i, chunk in enumerate(chunks):
            try:
                if chunk["type"] == "image":
                    embedding = embed_image(chunk["content"])
                else:
                    embedding = embed_text(chunk["content"])

                doc_id = f"{file}_{doc_counter}_{i}"

                add_to_index(
                    embedding=embedding,
                    metadata=chunk,
                    doc_id=doc_id
                )

            except Exception as e:
                print("Error indexing chunk:", e)

        doc_counter += 1
    

    print("✅ Ingestion and indexing complete.")