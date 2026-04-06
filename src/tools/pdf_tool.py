"""
PDF Ingestion Tool
Extracts text from pitch deck PDFs for agent consumption.
Uses PyMuPDF (fitz) for robust extraction.
"""
import os
from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class PDFIngestionInput(BaseModel):
    pdf_path: str = Field(description="Absolute or relative path to the PDF pitch deck file.")


class PDFIngestionTool(BaseTool):
    name: str = "PDF Pitch Deck Reader"
    description: str = (
        "Reads and extracts all text content from a startup pitch deck PDF. "
        "Returns structured text with page markers for analysis. "
        "Use this first before any analysis begins."
    )
    args_schema: type[BaseModel] = PDFIngestionInput

    def _run(self, pdf_path: str) -> str:
        try:
            import fitz  # PyMuPDF

            if not os.path.exists(pdf_path):
                return f"ERROR: PDF not found at path: {pdf_path}"

            doc = fitz.open(pdf_path)
            pages_text = []

            for page_num, page in enumerate(doc, start=1):
                text = page.get_text("text").strip()
                if text:
                    pages_text.append(f"--- PAGE {page_num} ---\n{text}")

            doc.close()

            if not pages_text:
                return "ERROR: No text content extracted. PDF may be image-only (scanned). Try an OCR-enabled pipeline."

            full_text = "\n\n".join(pages_text)
            word_count = len(full_text.split())

            return (
                f"PITCH DECK EXTRACTED — {len(pages_text)} pages, ~{word_count} words\n"
                f"{'='*60}\n\n"
                f"{full_text}\n\n"
                f"{'='*60}\n"
                f"END OF PITCH DECK"
            )

        except ImportError:
            return "ERROR: PyMuPDF not installed. Run: pip install PyMuPDF"
        except Exception as e:
            return f"ERROR extracting PDF: {str(e)}"
