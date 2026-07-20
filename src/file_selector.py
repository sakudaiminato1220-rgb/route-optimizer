from pathlib import Path
import tkinter as tk
from tkinter import filedialog


def get_default_input_directory():
    """
    ダウンロードフォルダが存在すれば、そのパスを返す。
    存在しなければホームフォルダを返す。
    """

    downloads_directory = Path.home() / "Downloads"

    if downloads_directory.exists():
        return downloads_directory
    
    return Path.home()


def select_input_file():
    """
    ファイル選択ダイアログを表示し、
    選択されたCSVまたはExcelファイルのパスを返す。
    """

    root = tk.Tk()
    root.withdraw()

    file_path = filedialog.askopenfilename(
        parent=root,
        title="巡回ファイルを選択してください",
        initialdir=get_default_input_directory(),
        filetypes=[
            ("CSVファイル", "*.csv"),
            ("Excelファイル", "*.xlsx"),
        ],
    )

    root.destroy()

    return file_path


def select_excel_output_file():
    """
    Excel出力ファイルの保存先とファイル名を選択する。
    """

    root = tk.Tk()
    root.withdraw()

    output_file = filedialog.asksaveasfilename(
        parent=root,
        title="最適化結果の保存先を選択してください",
        initialdir=get_default_input_directory(),
        initialfile="optimized_route.xlsx",
        defaultextension=".xlsx",
        filetypes=[
            ("Excelファイル", "*.xlsx"),
        ],
    )

    root.destroy()

    return output_file


def select_csv_output_directory():
    """
    CSV出力ファイルを保存するフォルダを選択する。
    """

    root = tk.Tk()
    root.withdraw()

    output_directory = filedialog.askdirectory(
        parent=root,
        title="CSVファイルの保存先フォルダを選択してください",
        initialdir=get_default_input_directory(),
    )

    root.destroy()

    return output_directory