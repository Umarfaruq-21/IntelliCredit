from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

def generate_report(result, news):
    file_path = "reports/cam_report.pdf"

    doc = SimpleDocTemplate(file_path)

    content = []

    # Title
    content.append(Paragraph("CREDIT APPRAISAL MEMO", None))
    content.append(Spacer(1, 20))

    # Decision
    content.append(Paragraph(f"Decision: {result['decision']}", None))
    content.append(Paragraph(f"Risk Score: {result['score']}", None))
    content.append(Paragraph(f"Loan Limit: {result['loan_limit']}", None))
    content.append(Paragraph(f"Interest Rate: {result['interest_rate']}", None))

    content.append(Spacer(1, 20))

    # Reasons
    content.append(Paragraph("Key Risk Factors:", None))
    for r in result["reasons"]:
        content.append(Paragraph(f"- {r}", None))

    content.append(Spacer(1, 20))

    # News
    content.append(Paragraph("Recent News:", None))
    for n in news:
        content.append(Paragraph(f"- {n}", None))

    doc.build(content)

    return file_path