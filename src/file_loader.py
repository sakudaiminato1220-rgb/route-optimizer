import csv
from pathlib import Path

from openpyxl import load_workbook


REQUIRED_COLUMNS = {
    "building name",
    "lat",
    "lng",
}


def load_file(file_path):
    """
    ファイルの拡張子を確認し、
    CSVまたはExcelとして自動的に読み込む。
    """

    path = Path(file_path)
    extension = path.suffix.lower()

    if extension == ".csv":
        return load_csv(path)
    
    if extension == ".xlsx":
        return load_excel(path)
    
    raise ValueError(
        "対応していないファイル形式です。"
        "CSV(.csv)またはExcel(.xlsx)を指定してください。"
    )


def load_csv(file_path):
    """
    CSVファイルを読み込む。
    """

    print(f"Loading CSV: {file_path}")

    with open(
        file_path,
        mode="r",
        encoding="utf-8-sig",
        newline="",
    ) as file:
        print("CSV file opened successfully.")

        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            raise ValueError(
                "CSVファイルに列名がありません。"
            )
        
        rows = list(reader)

    return prepare_spots(rows)


def find_excel_header_row(sheet):
    """
    Excelシート内から、
    巡回データの列名が書かれた行を探す。

    戻り値はExcel上の行番号、
    例:4行目なら4を返す。
    """

    header_aliases = {
        "building_name",
        "building name",
        "name",
        "address",
        "property_id",
        "lat",
        "latitude",
        "lng",
        "long",
        "longitude",
    }

    for row_number, values in enumerate(
        sheet.iter_rows(
            min_row=1,
            max_row=20,
            values_only=True,
        ),
        start=1,
    ):
        normalized_values = {
            str(value).strip().lower()
            for value in values
            if value is not None
            and str(value).strip() != ""
        }

        matched_columns = (
            normalized_values & header_aliases
        )

        has_latitude = (
            "lat" in normalized_values
            or "latitude" in normalized_values
        )

        has_longitude = (
            "lng" in normalized_values
            or "long" in normalized_values
            or "longitude" in normalized_values
        )

        has_name_column = any(
            column_name in normalized_values
            for column_name in {
                "building_name",
                "building name",
                "name",
                "address",
                "property_id",
            }
        )

        if (
            has_latitude
            and has_longitude
            and has_name_column
        ):
            print(
                "Excel header row found: "
                f"{row_number}"
            )

            return row_number

    raise ValueError(
        "Excelファイル内に列名の行を見つけれませんでした"
        "lat, lngまたはlong,building_nameなどの列名を確認してください"
    )


def load_excel(file_path):
    """
    Excelファイルの先頭シートを読み込む。

    シートの先頭に説明行や空行がある場合は、
    lat,lngまたはlongなどを含む本当のヘッダーを自動的に探す。
    """

    print(f"Loading Excel: {file_path}")

    workbook = load_workbook(
        filename=file_path,
        read_only=True,
        data_only=True,
    )

    try:
        sheet = workbook.active

        header_row_number = (
            find_excel_header_row(sheet)
        )

        row_iterator = sheet.iter_rows(
            min_row=header_row_number,
            values_only=True
        )

        try:
            header_values = next(row_iterator)

        except StopIteration as error:
            raise ValueError(
                "Excelファイルにデータがありません。"
            ) from error
        
        headers = []

        for header in header_values:
            if header is None:
                headers.append("")
            else:
                headers.append(
                    str(header).strip()
                )
        
        rows = []

        for values in row_iterator:
            row = {
                header: value
                for header, value in zip(
                    headers,
                    values,
                )
                if header != ""
            }

            rows.append(row)

    finally:
        workbook.close()

    print("Excel file opened successfully.")

    return prepare_spots(
        rows,
        first_data_row=header_row_number + 1,
    )


def prepare_spots(
        rows,
        first_data_row=2,
):
    """
    CSVとExcelから読み込んだ行に対して、
    共通の確認と整形を行う。

    対応する列名:
    ・building_name building name 
      name address property_idのいずれか
    ・lat
    ・lng または long
    """

    spots = []

    for row_number, original_row in enumerate(
        rows,
        start=first_data_row,
    ):
        row = dict(original_row)

        if is_empty_row(row):
            continue

        building_name = row.get("building_name")

        if (
            building_name is None
            or str(building_name).strip() == ""
        ):
            building_name = row.get("building name")

        if (
            building_name is None
            or str(building_name).strip() == ""
        ):
            building_name = row.get("name")

        if (
            building_name is None
            or str(building_name).strip() == ""
        ):
            building_name = row.get("address")
        
        if (
            building_name is None
            or str(building_name).strip() == ""
        ):
            building_name = row.get("property_id")


        latitude = row.get("lat")

        longitude = row.get("lng")

        if (
            longitude is None
            or str(longitude).strip() == ""
        ):
            longitude = row.get("long")

        if (
            building_name is None
            or str(building_name).strip() == ""
        ):
            raise ValueError(
                f"{row_number}行目に"
                "building_name building name name、"
                "address property_idのいずれもありません。"
            )
        
        if (
            latitude is None
            or str(latitude).strip() == ""
        ):
            raise ValueError(
                f"{row_number}行目のlatが空です。"
            )
        
        if (
            longitude is None
            or str(longitude).strip() == ""
        ):
            raise ValueError(
                f"{row_number}行目に"
                "lng または long がありません。"
            )
        
        row["building name"] = str(
            building_name
        ).strip()

        row["lat"] = float(latitude)
        row["lng"] = float(longitude)
        
        print(
            f"Building: {row['building name']}"
        )
        print(
            f"Latitude: {row['lat']}"
        )
        print(
            f"Longitude: {row['lng']}"
        )

        spots.append(row)

    if not spots:
        raise ValueError(
            "読み込める巡回データがありません。"
        )
    
    print(f"Loaded spots: {len(spots)}")

    return spots


def validate_required_columns(
        row,
        row_number,
):
    """
    ルート計算に必要な列が存在するか確認する。
    """

    actual_columns = set(row.keys())

    missing_columns = (
        REQUIRED_COLUMNS - actual_columns
    )

    if missing_columns:
        missing_text = ", ".join(
            sorted(missing_columns)
        )

        raise ValueError(
            f"{row_number}行目で必要な列が"
            f"見つかりません: {missing_text}"
        )
    

def is_empty_row(row):
    """
    すべての値が空になっている行か確認する。
    """

    return all(
        value is None
        or str(value).strip() == ""
        for value in row.values()
    )


def load_station_master(file_path):
    """
    全国駅マスターCSVを読み込む。
    """

    print(
        f"Loading Station CSV: {file_path}"
    )

    with open(
        file_path,
        mode="r",
        encoding="utf-8",
        newline="",
    ) as file:
        print(
            "Station CSV opened successfully."
        )

        reader = csv.DictReader(file)

        stations = []

        for row in reader:
            station_name = row["name"]

            if station_name.endswith("駅"):
                display_name = station_name
            else:
                display_name = (
                    f"{station_name}駅"
                )

                station = {
                    "group_code": row.get(
                        "group_code",
                        "",
                    ),
                    "name": station_name,
                    "display_name": display_name,
                    "station_code": row.get(
                        "station_code",
                        "",
                    ),
                    "line_name": row.get(
                        "line_name",
                        "",
                    ),
                    "operator": row.get(
                        "operator",
                        "",
                    ),
                    "lat": float(row["lat"]),
                    "lng": float(row["lng"]),
                }

                stations.append(station)
        
        print(
            f"Loaded stations: "
            f"{len(stations)}"
        )

        return stations
