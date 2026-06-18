from pathlib import Path


DEMO_FOLDER = Path("demo/sample_files")


def create_text_file(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")


def create_pdf_file(path: Path) -> None:
    """
    Creates a very small dummy PDF file for demo purposes.
    """
    pdf_content = b"""%PDF-1.4
1 0 obj
<< /Type /Catalog /Pages 2 0 R >>
endobj
2 0 obj
<< /Type /Pages /Kids [3 0 R] /Count 1 >>
endobj
3 0 obj
<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 144] >>
endobj
trailer
<< /Root 1 0 R >>
%%EOF
"""
    path.write_bytes(pdf_content)


def main() -> None:
    DEMO_FOLDER.mkdir(parents=True, exist_ok=True)

    create_text_file(
        DEMO_FOLDER / "notes.txt",
        "This is a sample notes file for the file organizer demo.",
    )

    create_text_file(
        DEMO_FOLDER / "report.docx",
        "Dummy document file for demo purposes.",
    )

    create_text_file(
        DEMO_FOLDER / "sales.csv",
        "date,amount,category\n2026-06-18,25,food\n2026-06-18,40,travel",
    )

    create_text_file(
        DEMO_FOLDER / "presentation.pptx",
        "Dummy presentation file for demo purposes.",
    )

    create_text_file(
        DEMO_FOLDER / "image.svg",
        """
<svg width="200" height="100" xmlns="http://www.w3.org/2000/svg">
  <rect width="200" height="100" fill="lightgray"/>
  <text x="20" y="55" font-size="20">Demo Image</text>
</svg>
""",
    )

    create_pdf_file(DEMO_FOLDER / "invoice.pdf")

    create_text_file(
        DEMO_FOLDER / "video.mp4",
        "Dummy video file for demo purposes.",
    )

    create_text_file(
        DEMO_FOLDER / "archive.zip",
        "Dummy archive file for demo purposes.",
    )

    create_text_file(
        DEMO_FOLDER / "script.py",
        "print('Hello from demo script')",
    )

    print(f"Demo files created inside: {DEMO_FOLDER}")


if __name__ == "__main__":
    main()