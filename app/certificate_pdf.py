"""Diseño de constancia propuesto. Solo representa registros ya emitidos."""
from io import BytesIO
from app.presentacion import course_name, group_name, account_name
from pathlib import Path
import reportlab
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.colors import HexColor
from html import escape
from reportlab.platypus import Paragraph, Table, TableStyle, KeepInFrame
from reportlab.lib.styles import ParagraphStyle

_FONT_DIR = Path(reportlab.__file__).resolve().parent / 'fonts'
pdfmetrics.registerFont(TTFont('RAIRegular', str(_FONT_DIR / 'Vera.ttf')))
pdfmetrics.registerFont(TTFont('RAIBold', str(_FONT_DIR / 'VeraBd.ttf')))


def render_pdf(item):
    if item.get("invalidated_at"):
        raise ValueError("La constancia fue invalidada.")
    keys = ("id", "student_name", "course_name", "group_name", "issued_at")
    if not all(isinstance(item.get(k), str) and item[k].strip() for k in keys):
        raise ValueError("Registro de constancia incompleto.")
    date = datetime.fromisoformat(item["issued_at"]).strftime("%d/%m/%Y")
    out = BytesIO()
    w, h = landscape(A4)
    c = canvas.Canvas(out, pagesize=(w,h))
    c.setTitle("Red Aprende Internacional - Constancia propuesta")
    navy, teal, grey = map(HexColor, ("#102A43", "#167D8D", "#526579"))
    c.setFillColor(navy); c.rect(0,h-110,w,110,fill=1,stroke=0)
    c.setFillColor(HexColor("#FFFFFF")); c.setFont("RAIBold",25)
    c.drawString(48,h-58,"Red Aprende Internacional")
    c.setFont("RAIRegular",12); c.drawString(48,h-80,"México · Colombia · España")
    c.setFillColor(teal); c.rect(0,h-118,w,8,fill=1,stroke=0)
    c.setFillColor(navy); c.setFont("RAIBold",30)
    c.drawCentredString(w/2,h-176,"CONSTANCIA")
    c.setFillColor(grey); c.setFont("RAIRegular",12)
    c.drawCentredString(w/2,h-202,"Diseño propuesto · Pendiente de revisión de Verónica")
    label_style = ParagraphStyle('CertificateLabel', fontName='RAIBold', fontSize=10, leading=14, textColor=teal)
    value_style = ParagraphStyle('CertificateValue', fontName='RAIRegular', fontSize=14, leading=18, textColor=navy)
    rows = []
    for label, value in zip(('PARTICIPANTE', 'CURSO', 'GRUPO', 'FECHA', 'FOLIO'),
                            (account_name(item['student_name']), course_name(item['course_name']), group_name(item['group_name']), date, item['id'])):
        rows.append([Paragraph(label, label_style), Paragraph(escape(value), value_style)])
    fields = Table(rows, colWidths=(150, w-290))
    fields.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'),
                               ('TOPPADDING', (0,0), (-1,-1), 8),
                               ('BOTTOMPADDING', (0,0), (-1,-1), 8)]))
    content = KeepInFrame(w-140, h-315, [fields], mode='shrink')
    _, height = content.wrapOn(c, w-140, h-315)
    content.drawOn(c, 70, h-230-height)
    c.setStrokeColor(teal); c.line(70,85,w-70,85)
    c.setFillColor(grey); c.setFont("RAIRegular",10)
    c.drawString(70,65,"Propuesta visual; no modifica los criterios académicos ni acredita aprobación del diseño.")
    c.showPage(); c.save()
    return out.getvalue()
