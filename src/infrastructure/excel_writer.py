from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter

from src.domain.entities import FrequencyReport


def _auto_width(worksheet) -> None:
    for col_cells in worksheet.columns:
        max_len = 0
        col_letter = get_column_letter(col_cells[0].column)
        for cell in col_cells:
            val = str(cell.value) if cell.value is not None else ""
            max_len = max(max_len, len(val))
        worksheet.column_dimensions[col_letter].width = max_len + 4


def write_report_to_xlsx(
    report: FrequencyReport,
    output_path: str,
) -> str:
    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = "Частотный анализ"

    header_font = Font(name="Arial", bold=True, size=10)
    header_align = Alignment(horizontal="center", vertical="center", wrap_text=True)
    data_font = Font(name="Arial", size=10)
    data_align_right = Alignment(horizontal="right", vertical="center", wrap_text=True)
    data_align_left = Alignment(horizontal="left", vertical="center", wrap_text=True)

    worksheet.append(["Словоформа", "Всего", "В каждой строке"])
    for cell in worksheet[1]:
        cell.font = header_font
        cell.alignment = header_align

    for entry in report.sorted_entries():
        worksheet.append([entry.lemma, entry.total_count, entry.line_counts_csv])

    for row in worksheet.iter_rows(min_row=2, max_row=worksheet.max_row):
        row[0].font = data_font
        row[0].alignment = data_align_right
        row[1].font = data_font
        row[1].alignment = data_align_right
        row[2].font = data_font
        row[2].alignment = data_align_left

    _auto_width(worksheet)

    workbook.save(output_path)
    return output_path
