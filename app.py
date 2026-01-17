import os
import csv
from PyPDF2 import PdfReader
import spacy
from textblob import TextBlob
from fpdf import FPDF

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")

# Folder containing resumes
RESUME_FOLDER = "resumes"

# Output CSV file
OUTPUT_FILE = "results.csv"

# ---------------------------
# Function to create a dummy PDF if folder is empty
# ---------------------------
def create_dummy_pdf(path):
    os.makedirs(RESUME_FOLDER, exist_ok=True)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    text = """
John Doe
Machine Learning Student
Skills: Python, NLP, Computer Vision, Chatbots
Experience: Resume Analysis, AI Projects
"""
    pdf.multi_cell(0, 10, text)
    pdf.output(path)
    print(f"📝 Dummy PDF created at {path}")

# ---------------------------
# Extract text from PDF
# ---------------------------
def extract_text_from_pdf(pdf_path):
    if os.path.getsize(pdf_path) == 0:
        print(f"⚠️ Skipping empty file: {pdf_path}")
        return ""
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

# ---------------------------
# Analyze a single resume
# ---------------------------
def analyze_resume(file_path):
    text = extract_text_from_pdf(file_path)
    if not text.strip():
        return None  # Skip empty or unreadable PDF

    # NLP processing
    doc = nlp(text)

    # Extract keywords (nouns + proper nouns)
    keywords = [token.text for token in doc if token.pos_ in ("NOUN", "PROPN")]

    # Named Entities
    entities = [(ent.text, ent.label_) for ent in doc.ents]

    # Sentiment
    blob = TextBlob(text)
    sentiment = {"polarity": blob.sentiment.polarity, "subjectivity": blob.sentiment.subjectivity}

    # Print to console
    print(f"\nAnalyzing {os.path.basename(file_path)}")
    print("🔑 Extracted Skills / Keywords:", keywords)
    print("🏷️ Named Entities Found:", entities)
    print("📊 Sentiment Analysis:", sentiment)

    return {
        "file": os.path.basename(file_path),
        "keywords": ", ".join(keywords),
        "entities": ", ".join([f"{e[0]} ({e[1]})" for e in entities]),
        "polarity": sentiment["polarity"],
        "subjectivity": sentiment["subjectivity"]
    }

# ---------------------------
# Main function
# ---------------------------
def main():
    os.makedirs(RESUME_FOLDER, exist_ok=True)
    files = [f for f in os.listdir(RESUME_FOLDER) if f.endswith(".pdf")]

    # If folder is empty, create dummy PDF
    if not files:
        create_dummy_pdf(os.path.join(RESUME_FOLDER, "resume1.pdf"))
        files = ["resume1.pdf"]

    results = []

    for file in files:
        path = os.path.join(RESUME_FOLDER, file)
        if os.path.getsize(path) == 0:
            print(f"⚠️ Skipping empty file: {file}")
            continue
        result = analyze_resume(path)
        if result:
            results.append(result)

    # Save results to CSV
    if results:
        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=results[0].keys())
            writer.writeheader()
            writer.writerows(results)
        print(f"\n✅ Analysis complete. Results saved to {OUTPUT_FILE}")
    else:
        print("⚠️ No valid resumes found to analyze.")

# ---------------------------
# Run the program
# ---------------------------
if __name__ == "__main__":
    main()
