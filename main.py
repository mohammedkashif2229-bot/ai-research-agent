from src.extractor import extract_text_from_pdf
from src.memory import save_summary
from src.summarizer import summarize_paper


def main():
    print("\n=== Kestrel AI Research Agent v1 ===")
    pdf_path = input("Enter the path to the PDF file: ").strip().strip('"')

    try:
        print("\n[1/3] Extracting text from PDF...")
        paper_text = extract_text_from_pdf(pdf_path)

        print("[2/3] Generating summary with Gemini...")
        summary = summarize_paper(paper_text)

        print("[3/3] Saving summary to history.json...")
        save_summary(pdf_path, summary)

        print("\n--- SUMMARY ---")
        print(summary)
        print("\nDone! Summary saved to 'history.json'.")

    except Exception as e:
        print(f"\nError: {e}")


if __name__ == "__main__":
    main()