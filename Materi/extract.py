import fitz
import os
import pymupdf4llm

pdf_path = "1-Modul-PkM.pdf"
output_dir = "assets/images"
os.makedirs(output_dir, exist_ok=True)

doc = fitz.open(pdf_path)

# Extract images
for i in range(len(doc)):
    page = doc[i]
    image_list = page.get_images(full=True)
    
    for img_index, img in enumerate(image_list):
        xref = img[0]
        base_image = doc.extract_image(xref)
        image_bytes = base_image["image"]
        image_ext = base_image["ext"]
        
        image_name = f"img-page{i+1}-{img_index}.{image_ext}"
        image_path = os.path.join(output_dir, image_name)
        
        with open(image_path, "wb") as f:
            f.write(image_bytes)

# Extract text as markdown using pymupdf4llm
md_text = pymupdf4llm.to_markdown(doc)

with open("extracted_content.md", "w", encoding="utf-8") as f:
    f.write(md_text)

print(f"Extracted {len(doc)} pages of text to extracted_content.md")
print(f"Images saved to {output_dir}/")
