from pypdf import PdfReader
def extract_text(file_path):
    text=""
    render=PdfReader(file_path)
    for page in render.pages:
        page_text=page.extract_text()
        if page_text:
            text+=page_text+"\n"
    return text        