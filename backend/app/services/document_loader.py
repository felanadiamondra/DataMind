
from dataclasses import dataclass, field
from io import BytesIO
from pathlib import Path

import fitz
from docx import Document
from openpyxl import load_workbook


@dataclass
class ExtractedSection:
    document_name: str
    source_type: str
    content: str
    metadata: dict = field(default_factory=dict)


class DocumentLoader:

    SUPPORTED_EXTENSIONS = {
        ".pdf", ".docx", ".xlsx"
    }

    def load(self, filename: str, file_bytes: bytes):

        extension = Path(filename).suffix.lower()

        if extension not in self.SUPPORTED_EXTENSIONS:
            raise ValueError(
                f"Unsupported file format: {extension}"
            )

        if extension == ".pdf":
            return self._load_pdf(filename, file_bytes)

        if extension == ".docx":
            return self._load_docx(filename, file_bytes)

        if extension == ".xlsx":
            return self._load_xlsx(filename, file_bytes)

    def _load_pdf(self, filename, file_bytes):

        sections = []

        with fitz.open(
            stream=file_bytes,
            filetype="pdf"
        ) as pdf:

            for page_index, page in enumerate(pdf):

                content = page.get_text("text").strip()

                if content:
                    sections.append(
                        ExtractedSection(
                            document_name=filename,
                            source_type="pdf",
                            content=content,
                            metadata={
                                "page_number": page_index + 1
                            }
                        )
                    )

        return sections

    def _load_docx(self, filename, file_bytes):

        sections = []

        document = Document(BytesIO(file_bytes))

        for index, paragraph in enumerate(document.paragraphs):

            content = paragraph.text.strip()

            if content:
                sections.append(
                    ExtractedSection(
                        document_name=filename,
                        source_type="docx",
                        content=content,
                        metadata={
                            "element_type": "paragraph",
                            "paragraph_index": index,
                            "style": paragraph.style.name
                        }
                    )
                )

        for table_index, table in enumerate(document.tables):

            for row_index, row in enumerate(table.rows):

                content = " | ".join(
                    cell.text.strip()
                    for cell in row.cells
                )

                if content.strip():
                    sections.append(
                        ExtractedSection(
                            document_name=filename,
                            source_type="docx",
                            content=content,
                            metadata={
                                "element_type": "table_row",
                                "table_index": table_index,
                                "row_index": row_index
                            }
                        )
                    )

        return sections

    def _load_xlsx(self, filename, file_bytes):

        sections = []

        workbook = load_workbook(
            BytesIO(file_bytes),
            read_only=True,
            data_only=True
        )

        try:
            for worksheet in workbook.worksheets:

                for row_index, row in enumerate(
                    worksheet.iter_rows(values_only=True),
                    start=1
                ):

                    values = [
                        str(value).strip()
                        for value in row
                        if value is not None
                    ]

                    if values:
                        content = " | ".join(values)

                        sections.append(
                            ExtractedSection(
                                document_name=filename,
                                source_type="xlsx",
                                content=content,
                                metadata={
                                    "sheet_name": worksheet.title,
                                    "row_number": row_index
                                }
                            )
                        )
        finally:
            workbook.close()

        return sections
