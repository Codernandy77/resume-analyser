# utils/report_generator.py

from fpdf import FPDF

def generate_report(score):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font("Arial", size=12)

    pdf.cell(
        200,
        10,
        txt=f"ATS Score : {score}",
        ln=True
    )

    report_path = "ATS_Report.pdf"

    pdf.output(report_path)

    return report_path