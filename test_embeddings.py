from src.embeddings.model_loader import embed_text, embed_image

text_vec = embed_text("bar chart showing sales growth")
print("Text embedding size:", len(text_vec))

image_vec = embed_image("data/images/sample_page1_img0.png")
print("Image embedding size:", len(image_vec))

