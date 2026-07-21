import sys
from pathlib import Path


def get_resource_path(relative_path):
    """
    アプリに同梱された読み取り用ファイルの絶対パスを返す。

    通常のPython実行では、プロジェクトルートを基準にする。
    PyInstaller実行では、展開先のフォルダを基準にする。

    Parameters
    ----------
    relative_path : str | Path
         プロジェクトルートから見た相対パス。

    Returns
    ----------
    Path
         対象ファイルの絶対パス。
    """

    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        base_path = Path(sys._MEIPASS)
    else:
        base_path = Path(__file__).resolve().parent.parent
    
    return base_path / Path(relative_path)