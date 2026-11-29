"""Diseño de constancia propuesto. Solo representa registros ya emitidos."""
from io import BytesIO
from datetime import datetime
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth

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
    c.setFillColor(HexColor("#FFFFFF")); c.setFont("Helvetica-Bold",25)
    c.drawString(48,h-58,"Red Aprende Internacional")
    c.setFont("Helvetica",12); c.drawString(48,h-80,"México · Colombia · España")
    c.setFillColor(teal); c.rect(0,h-118,w,8,fill=1,stroke=0)
    c.setFillColor(navy); c.setFont("Helvetica-Bold",30)
    c.drawCentredString(w/2,h-176,"CONSTANCIA")
    c.setFillColor(grey); c.setFont("Helvetica",12)
    c.drawCentredString(w/2,h-202,"Diseño propuesto · Pendiente de revisión de Verónica")
    def field(label,value,y):
        c.setFillColor(teal); c.setFont("Helvetica-Bold",11); c.drawString(70,y,label)
        c.setFillColor(navy)
        size=16
        while size>8 and stringWidth(value,"Helvetica",size)>w-300:
            size-=1
        c.setFont("Helvetica",size)
        if stringWidth(value,"Helvetica",size)>w-300:
            raise ValueError("Campo demasiado largo para el diseño propuesto.")
        c.drawString(230,y,value)
    for label,value,y in zip(("PARTICIPANTE","CURSO","GRUPO","FECHA","FOLIO"),
            (item["student_name"],item["course_name"],item["group_name"],date,item["id"]),
            (h-255,h-300,h-345,h-390,h-435)):
        field(label,value,y)
    c.setStrokeColor(teal); c.line(70,85,w-70,85)
    c.setFillColor(grey); c.setFont("Helvetica",10)
    c.drawString(70,65,"Propuesta visual; no modifica los criterios académicos ni acredita aprobación del diseño.")
    c.showPage(); c.save()
    return out.getvalue()
