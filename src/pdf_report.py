from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
import pandas as pd
from src.db import engine
from pathlib import Path

OUTPUT_PATH = Path("reports/procurement_report.pdf")

def generate_pdf_report():
    OUTPUT_PATH.parent.mkdir(exist_ok=True)

    # Queries
    bottleneck_q = """
    SELECT step, AVG(julianday(end_time) - julianday(start_time)) AS avg_days
    FROM procurement_events
    GROUP BY step
    ORDER BY avg_days DESC;
    """
    supplier_q = """
    SELECT supplier, AVG(julianday(end_time) - julianday(start_time)) AS avg_delay
    FROM procurement_events
    WHERE step = 'Vendor'
    GROUP BY supplier
    ORDER BY avg_delay DESC;
    """
    kpi_q = """
    SELECT COUNT(DISTINCT request_id) AS total_requests,
           AVG(julianday(end_time) - julianday(start_time)) AS avg_step_time
    FROM procurement_events;
    """

    bottleneck_df = pd.read_sql(bottleneck_q, engine)
    supplier_df = pd.read_sql(supplier_q, engine)
    kpi_df = pd.read_sql(kpi_q, engine)

    doc = SimpleDocTemplate(str(OUTPUT_PATH), pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph("Procurement Process Performance Report", styles["Title"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph("1. Bottleneck Analysis", styles["Heading2"]))
    story.append(Paragraph(
        f"Primary bottleneck identified: <b>{bottleneck_df.iloc[0]['step']}</b> "
        f"with average processing time of {round(bottleneck_df.iloc[0]['avg_days'],2)} days.",
        styles["BodyText"]
    ))

    story.append(Spacer(1, 8))
    story.append(Paragraph("2. Supplier Risk Analysis", styles["Heading2"]))
    story.append(Paragraph(
        f"High-risk supplier: <b>{supplier_df.iloc[0]['supplier']}</b> "
        f"with average vendor delay of {round(supplier_df.iloc[0]['avg_delay'],2)} days.",
        styles["BodyText"]
    ))

    story.append(Spacer(1, 8))
    story.append(Paragraph("3. Key Procurement KPIs", styles["Heading2"]))
    kpi_text = f"""
    Total Requests: {int(kpi_df.iloc[0]['total_requests'])}<br/>
    Average Step Time: {round(kpi_df.iloc[0]['avg_step_time'],2)} days
    """
    story.append(Paragraph(kpi_text, styles["BodyText"]))

    story.append(Spacer(1, 12))
    story.append(Paragraph("4. Recommendations", styles["Heading2"]))
    recs = """
    • Automate or streamline approval workflows to reduce delays.<br/>
    • Review SLAs for high-risk suppliers and diversify vendor base.<br/>
    • Introduce SLA-based monitoring for approval and vendor steps.
    """
    story.append(Paragraph(recs, styles["BodyText"]))

    doc.build(story)
    print(f"📄 PDF report generated at: {OUTPUT_PATH}")

if __name__ == "__main__":
    generate_pdf_report()
