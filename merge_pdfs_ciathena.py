import os
from PyPDF2 import PdfMerger


def main():
    base_pdf = r"c:\Users\Sai\OneDrive - CustomerInsights.AI, Inc\Athena-Deck\assets\ciATHENA - Introduction_MS.pdf"
    append_pdf = r"c:\Users\Sai\Downloads\Azure-deployment-setup-ciAthena.drawio.pdf"
    output_pdf = r"c:\Users\Sai\OneDrive - CustomerInsights.AI, Inc\Athena-Deck\assets\ciATHENA - Introduction_MS_merged.tmp.pdf"

    merger = PdfMerger()
    merger.append(base_pdf)
    merger.append(append_pdf)

    with open(output_pdf, "wb") as f:
        merger.write(f)

    merger.close()

    os.replace(output_pdf, base_pdf)
    print("Merged PDF written to", base_pdf)


if __name__ == "__main__":
    main()

