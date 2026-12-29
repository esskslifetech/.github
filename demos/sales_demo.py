"""ESS KS Life Tech | Turn a fictional stationery workbook into a one-page PDF."""
from decimal import Decimal
from pathlib import Path
from openpyxl import Workbook, load_workbook
from reportlab.pdfgen.canvas import Canvas

SAMPLE = [("Notebook", 80, 9), ("Pencil", 200, 2),
          ("Planner", 45, 20), ("Marker", 65, 4)]
HEADER = ("Product", "Units", "Price")


def read_sales(path):
    book = load_workbook(path, read_only=True)
    try:
        rows = list(book.active.values)
    finally:
        book.close()
    if not rows or rows[0] != HEADER or not 2 <= len(rows) <= 9:
        raise ValueError("Expected Product, Units, Price and 1 to 8 rows")
    sales = []
    for i, (name, units, price) in enumerate(rows[1:], 2):
        if not (isinstance(name, str) and name.strip() and name.isascii()
                and name.isprintable() and len(name) <= 18 and not name.startswith("=")
                and type(units) is int and 0 <= units <= 99999
                and type(price) in (int, float) and 0 <= price <= 9999
                and Decimal(str(price)).as_tuple().exponent >= -2):
            raise ValueError(f"Check product, whole units and numeric USD price in row {i}")
        sales.append((name, units, units * Decimal(str(price))))
    return sales


def report(sales, output):
    total = sum(row[2] for row in sales)
    with output.open("xb") as stream:
        pdf = Canvas(stream, pagesize=(540, 600))
        pdf.setTitle("Stationery | Sample sales")
        pdf.setAuthor("ESS KS Life Tech")

        def label(x, y, value, size=13, color="#132e43", bold=False, right=False):
            pdf.setFillColor(color)
            pdf.setFont("Helvetica-Bold" if bold else "Helvetica", size)
            draw = pdf.drawRightString if right else pdf.drawString
            draw(x, y, value)

        pdf.setFillColor("#132e43")
        pdf.rect(0, 463, 540, 137, fill=1, stroke=0)
        label(32, 560, "STATIONERY    /    SAMPLE SALES    /    USD", 11, "#73efce", True)
        label(32, 492, f"${total:,.2f}", 42, "white", True)
        label(32, 425, "Product", bold=True)
        label(275, 425, "Units", bold=True, right=True)
        label(508, 425, "Revenue", bold=True, right=True)
        largest = max(row[2] for row in sales) or 1
        for i, (name, units, revenue) in enumerate(sales):
            y = 390 - 39 * i
            label(32, y, name)
            label(275, y, f"{units:,}", right=True)
            label(508, y, f"${revenue:,.2f}", right=True, bold=True)
            pdf.setFillColor("#27ae93")
            pdf.rect(32, y - 10, 476 * float(revenue / largest), 3, fill=1, stroke=0)
        label(32, 62, "Bar length shows revenue relative to the highest row.", 11)
        label(32, 30, "ESS KS LIFE TECH     /     FICTIONAL DATA", 10, "#106957", True)
        pdf.save()
    return total


if __name__ == "__main__":
    folder = Path("stationery-demo")
    folder.mkdir(exist_ok=True)
    source = folder / "sample.xlsx"
    if not source.exists():
        book = Workbook()
        book.active.append(HEADER)
        for row in SAMPLE:
            book.active.append(row)
        with source.open("xb") as stream:
            book.save(stream)
    dest = folder / "sales.pdf"
    if dest.exists():
        raise SystemExit("Move sales.pdf to a new name before running again.")
    result = report(read_sales(source), dest)
    print(f"{dest}   ${result:,.2f}")
