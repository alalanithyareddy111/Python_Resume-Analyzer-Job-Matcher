from pypdf import PdfReader
from base_extractor import TextExtractor

class PyPDFExtractor(TextExtractor):

    def extract_text(self, file_path):

        text = ""

        reader = PdfReader(file_path)

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text