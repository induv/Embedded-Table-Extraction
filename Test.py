import pdfplumber
import pandas as pd
import os
import re
import fitz

def clear_previous_outputs(output_dir):
    for filename in os.listdir(output_dir):
        if filename.endswith(".csv"):
            try:
                os.remove(os.path.join(output_dir, filename))
                print(f"Deleted: {filename}")
            except PermissionError:
                print(f"Failed to delete: {filename}. It may be open in another program.")

def extract_text_within_bbox(page, bbox):
    return page.within_bbox(bbox).extract_text()

def get_table_bboxes(page):
    table_bboxes = []
    for table in page.find_tables():
        table_bboxes.append(table.bbox)
    return table_bboxes

def extract_all_titles(pdf, page_number):
    extracted_titles = []
    page = pdf.pages[page_number]
    table_bboxes = get_table_bboxes(page)
    if table_bboxes:
        titles = extract_titles_above_tables(page, table_bboxes)
        if titles:
            extracted_titles.extend([title for title in titles])
    return extracted_titles

def extract_titles_above_tables(page, table_bboxes):
    titles = []
    for table_bbox in table_bboxes:
        title_bbox = (0, 0, page.width, table_bbox[1])
        title_text = extract_text_within_bbox(page, title_bbox)
        if title_text:
            title_lines = title_text.split('\n')
            collecting = False
            combined_title = []
            for line in title_lines:
                line = line.strip()
                if line.startswith("Table"):
                    collecting = True
                    combined_title = [line]
                elif collecting:
                    if line and not line.startswith("Table"):
                        combined_title.append(line)
                    else:
                        collecting = False
                        if combined_title:
                            titles.append(" ".join(combined_title))
                            combined_title = []
            if combined_title:
                titles.append(" ".join(combined_title))
    return titles

def get_text_from_fitz(fitz_page, bbox):
    rect = fitz.Rect(bbox[0], bbox[1], bbox[2], bbox[3])
    text = fitz_page.get_text("text", clip=rect)
    return text.strip()

def sanitize_filename(filename):
    sanitized = re.sub(r'[<>:"/\\|?.,*)(=-]', '_', filename)
    sanitized = re.sub(r'\s+', '_', sanitized)
    sanitized = sanitized.replace('__','_')
    return sanitized[:255]

def extract_tables_from_pdf(pdf_path):
    try:
        with pdfplumber.open(pdf_path) as pdf:
            document = fitz.open(pdf_path)
            for page_number in range(len(pdf.pages)):
                page = pdf.pages[page_number]
                tables = page.find_tables()
                fitz_page = document.load_page(page_number)
                titles = extract_all_titles(pdf, page_number)
                for table_index, table in enumerate(tables):
                    row_table = []
                    for row in table.rows:
                        row_cells = []
                        for bbox in row.cells:
                            if bbox:
                                _text = get_text_from_fitz(fitz_page, bbox)
                                row_cells.append(_text)
                            else:
                                row_cells.append('')
                        row_table.append(row_cells)

                    corrected_table = row_table.copy()
                    if corrected_table and len(corrected_table) > 1:
                        df = pd.DataFrame(corrected_table[1:], columns=corrected_table[0])
                        df.columns = [str(col) if col is not None else "Unnamed" for col in df.columns]
                        table_title = titles[table_index] if table_index < len(titles) else f"Table_{table_index+1}"
                        sanitized_title = sanitize_filename(f"{table_title}_Page{page_number + 1}_Table{table_index + 1}")
                        table_name = f"{sanitized_title}.csv"
                        file_path = os.path.join(output_dir, table_name)
                        print('File will be stored as:', file_path)
                        df.to_csv(file_path, index=False)
        return "Success", 200
    except Exception as e:
        print("An error occurred:", str(e))
        return "Error Occurred: " + str(e), 500

pdf_path = "Document.pdf"
output_dir = "extracted_tables"
os.makedirs(output_dir, exist_ok=True)
empty_output_dir = True
if empty_output_dir:
    clear_previous_outputs(output_dir)
extract_tables_from_pdf(pdf_path)
