import fitz
import json
import time
import os
import statistics


# Input and output folders
INPUT_FOLDER = "input"
OUTPUT_FOLDER = "output"

PDF_FILE = os.path.join(INPUT_FOLDER, "policy.pdf")


def detect_headings(page):
    """
    Detect headings based on font size.
    Returns a list of heading texts.
    """

    page_data = page.get_text("dict")

    font_sizes = []
    text_spans = []

    # Collect font sizes and text spans
    for block in page_data["blocks"]:
        if "lines" not in block:
            continue

        for line in block["lines"]:
            for span in line["spans"]:
                text = span["text"].strip()

                if text:
                    font_size = span["size"]
                    font_sizes.append(font_size)
                    text_spans.append((text, font_size))

    if not font_sizes:
        return []

    # Calculate normal body font size
    body_font_size = statistics.median(font_sizes)

    headings = []

    # Heading font size should be larger than body text
    for text, font_size in text_spans:

        if font_size >= max(12, body_font_size + 2):
            if text not in headings:
                headings.append(text)

    return headings


def extract_pdf():

    # Check whether PDF exists
    if not os.path.exists(PDF_FILE):
        print("Error: PDF file not found!")
        print("Please place policy.pdf inside the input folder.")
        return

    # Create output directory
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    # Open PDF document
    document = fitz.open(PDF_FILE)

    total_pages = len(document)

    print("\nDigital PDF Extraction Started")
    print("--------------------------------")

    if total_pages < 10:
        print("Warning: PDF contains fewer than 10 pages.")

    all_headings = []
    total_start_time = time.perf_counter()

    # Process each page
    for page_index in range(total_pages):

        page_start_time = time.perf_counter()

        page = document[page_index]
        page_number = page_index + 1

        # Extract complete page text
        page_text = page.get_text("text")

        # Extract layout blocks
        blocks = page.get_text("blocks")

        # Print first 3 blocks of page 1
        if page_number == 1:
            print("\nFirst 3 Layout Blocks of Page 1:")
            for block in blocks[:3]:
                print(block)

        # Detect headings
        headings = detect_headings(page)

        # Store headings with page number
        for heading in headings:
            all_headings.append((heading, page_number))

        # Create JSON structure
        page_data = {
            "source": os.path.basename(PDF_FILE),
            "page": page_number,
            "text": page_text,
            "headings": headings
        }

        # Save each page separately
        json_file = os.path.join(
            OUTPUT_FOLDER,
            f"page_{page_number}.json"
        )

        with open(json_file, "w", encoding="utf-8") as file:
            json.dump(
                page_data,
                file,
                indent=4,
                ensure_ascii=False
            )

        # Calculate page extraction time
        page_end_time = time.perf_counter()
        extraction_time = page_end_time - page_start_time

        print(
            f"Page {page_number}: "
            f"{extraction_time:.4f} seconds"
        )

    total_end_time = time.perf_counter()
    total_time = total_end_time - total_start_time

    document.close()

    # Print final summary
    print("\n--------------------------------")
    print("PDF EXTRACTION COMPLETED")
    print("--------------------------------")

    print(f"Pages: {total_pages}")
    print(f"Total Time: {total_time:.4f} seconds")

    print("\nHeadings:")
    print(all_headings)

    print(f"\nJSON files saved in: {OUTPUT_FOLDER}")


if __name__ == "__main__":
    extract_pdf()