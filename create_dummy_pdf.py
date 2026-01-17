from fpdf import FPDF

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
pdf.output("resumes/resume1.pdf")

print("Dummy PDF created at resumes/resume1.pdf")
