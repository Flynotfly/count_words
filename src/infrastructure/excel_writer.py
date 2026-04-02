from openpyxl import Workbook
from openpyxl.cell import WriteOnlyCell
from openpyxl.styles import Alignment, Font

from src.domain.entities import FrequencyReport


def write_report_to_xlsx(
    report: FrequencyReport,
    output_path: str,
) -> str:
    workbook = Workbook(write_only=True)
    worksheet = workbook.create_sheet("Частотный анализ")

    header_font = Font(name="Arial", bold=True, size=10)
    header_align = Alignment(horizontal="center", vertical="center", wrap_text=True)
    data_font = Font(name="Arial", size=10)
    data_align_right = Alignment(horizontal="right", vertical="center", wrap_text=True)
    data_align_left = Alignment(horizontal="left", vertical="center", wrap_text=True)

    headers = ["Словоформа", "Всего", "В каждой строке"]
    header_cells = []
    for h in headers:
        cell = WriteOnlyCell(worksheet, value=h)
        cell.font = header_font
        cell.alignment = header_align
        header_cells.append(cell)
    worksheet.append(header_cells)

    for entry in report.sorted_entries():
        c1 = WriteOnlyCell(worksheet, value=entry.lemma)
        c1.font = data_font
        c1.alignment = data_align_right
        c2 = WriteOnlyCell(worksheet, value=entry.total_count)
        c2.font = data_font
        c2.alignment = data_align_right
        c3 = WriteOnlyCell(worksheet, value=entry.line_counts_csv)
        c3.font = data_font
        c3.alignment = data_align_left
        worksheet.append([c1, c2, c3])

    workbook.save(output_path)
    return output_path
