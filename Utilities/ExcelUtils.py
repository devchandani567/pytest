import openpyxl

class ExcelUtils:

    @staticmethod
    def get_row_count(file, sheet_name):
        workbook = openpyxl.load_workbook(file)
        sheet = workbook[sheet_name]
        return sheet.max_row

    @staticmethod
    def get_column_count(file, sheet_name):
        workbook = openpyxl.load_workbook(file)
        sheet = workbook[sheet_name]
        return sheet.max_column

    @staticmethod
    def read_data(file, sheet_name, row, column):
        workbook = openpyxl.load_workbook(file)
        sheet = workbook[sheet_name]
        return sheet.cell(row=row, column=column).value

    @staticmethod
    def write_data(file, sheet_name, row, column, data):
        workbook = openpyxl.load_workbook(file)
        sheet = workbook[sheet_name]
        sheet.cell(row=row, column=column).value = data
        workbook.save(file)

    @staticmethod
    def get_all_data(file, sheet_name):
        workbook = openpyxl.load_workbook(file)
        sheet = workbook[sheet_name]

        data = []
        for row in sheet.iter_rows(values_only=True):
            data.append(row)

        return data


