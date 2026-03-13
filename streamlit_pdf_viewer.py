"""
Streamlit app for external users to view the ciATHENA Introduction PDF.
Deploy to Streamlit Cloud (or similar) and add the PDF to the repo for public access.
"""

import base64
import os
import streamlit as st

st.set_page_config(
    page_title="ciATHENA Introduction",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# PDF path: check project folder, then assets/, then env var, then default local path
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PATHS = [
    os.path.join(SCRIPT_DIR, "ciATHENA - Introduction_MS.pdf"),
    os.path.join(SCRIPT_DIR, "assets", "ciATHENA - Introduction_MS.pdf"),
    os.path.join(SCRIPT_DIR, "ciATHENA_Introduction_MS.pdf"),
]
PDF_PATH_ENV = os.environ.get("ATHENA_PDF_PATH", "")

try:
    import fitz  # PyMuPDF
    PYMUPDF_AVAILABLE = True
except ImportError:
    PYMUPDF_AVAILABLE = False


def get_pdf_path():
    if PDF_PATH_ENV and os.path.isfile(PDF_PATH_ENV):
        return PDF_PATH_ENV
    for p in DEFAULT_PATHS:
        if os.path.isfile(p):
            return p
    return None


def get_pdf_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def render_pdf_as_images(path):
    """Render each PDF page as PNG for broad browser support."""
    doc = fitz.open(path)
    for i in range(len(doc)):
        page = doc.load_page(i)
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
        img_bytes = pix.tobytes("png")
        st.image(img_bytes, use_container_width=True)
    doc.close()


def main():
    pdf_path = get_pdf_path()
    if not pdf_path:
        st.error(
            "PDF file not found. Place 'ciATHENA - Introduction_MS.pdf' in this app's folder "
            "or in an 'assets' subfolder. For local testing you can set ATHENA_PDF_PATH to your file path."
        )
        st.info(
            "Local path used for reference: "
            r"c:\Users\Sai\Downloads\ciATHENA - Introduction_MS.pdf"
        )
        return

    st.title("ciATHENA Introduction")
    st.caption("View and download the introduction document.")

    # Render as images (works everywhere) if PyMuPDF available; else embed iframe
    if PYMUPDF_AVAILABLE:
        render_pdf_as_images(pdf_path)
    else:
        pdf_b64 = get_pdf_base64(pdf_path)
        pdf_data_uri = f"data:application/pdf;base64,{pdf_b64}"
        st.markdown(
            f'<iframe src="{pdf_data_uri}" width="100%" height="800" type="application/pdf"></iframe>',
            unsafe_allow_html=True,
        )
        st.caption("If the PDF does not display, use the Download button or install pymupdf for image view.")

    with open(pdf_path, "rb") as f:
        st.download_button(
            label="Download PDF",
            data=f.read(),
            file_name="ciATHENA - Introduction_MS.pdf",
            mime="application/pdf",
        )


if __name__ == "__main__":
    main()
