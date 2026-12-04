import PyPDF2
from docx import Document
import os


def read_pdf(file_path):

    text = ""

    try:
        with open(file_path, "rb") as file:

            reader = PyPDF2.PdfReader(file)

            for page in reader.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        return text

    except Exception as error:

        print("PDF Reading Error:", error)
        return ""


def read_docx(file_path):

    text = ""

    try:

        document = Document(file_path)

        for paragraph in document.paragraphs:

            text += paragraph.text + "\n"

        return text

    except Exception as error:

        print("DOCX Reading Error:", error)
        return ""


def read_cv(file_path):

    if not os.path.exists(file_path):

        print("File not found.")
        return ""

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":

        return read_pdf(file_path)

    elif extension == ".docx":

        return read_docx(file_path)

    else:

        print("Unsupported file format. Use PDF or DOCX.")
        return ""


# Testing
if __name__ == "__main__":

    print("\n===== CV FILE READER =====")

    file_path = input("Enter CV file path: ").strip().strip('"')

    cv_text = read_cv(file_path)

    if cv_text:

        print("\n===== EXTRACTED CV TEXT =====")
        print(cv_text)

        print("\nTotal Characters:", len(cv_text))

    else:

        print("\nCould not extract CV text.")