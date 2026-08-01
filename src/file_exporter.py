import csv
from pathlib import Path

from openpyxl import Workbook


def create_route_rows(
        route,
        locations,
):
    """
    巡回順に並べた出力用データを作成する。
    CSVとExcelの両方で使用する共通処理。

    出力の先頭には、
    マンション名、住所、緯度、経度を配置する。
    """

    fieldnames = [
        "order",
        "building_name",
        "address",
        "lat",
        "lng",
    ]

    internal_keys = {
        "name",
        "building name",
    }

    for location in locations:
        for key in location.keys():
            if key in internal_keys:
                continue

            if key not in fieldnames:
                fieldnames.append(key)
    
    rows = []

    for order, location_index in enumerate(
        route,
        start=1,
    ):
        location = locations[location_index]

        row = dict(location)

        row.pop("name", None)
        row.pop("building name", None)

        building_name = location.get(
            "building_name"
        )

        if (
            building_name is None
            or str(building_name).strip() == ""
        ):
            building_name = location.get(
                "building name"
            )
        
        if (
            building_name is None
            or str(building_name).strip() == ""
        ):
            building_name = location.get(
                "name"
            )

        row["order"] = order
        row["building_name"] = building_name
        row["lat"] = round(
            location["lat"],
            6,
        )
        row["lng"] = round(
            location["lng"],
            6,
        )

        rows.append(row)
    
    return fieldnames, rows


def create_summary_rows(
        start_station_name,
        goal_station_name,
        total_distance_km,
        walking_minutes,
        improvement_km,
        improvement_rate,
):
    """
    CSVとExcelの両方で使用する
    ルート概要データを作成する。
    """

    fieldnames = [
        "start_station_name",
        "goal_station_name",
        "total_distance_km",
        "estimated_walking_time_min",
        "improvement_km",
        "improvement_rate",
    ]

    row = {
        "start_station_name": start_station_name,
        "goal_station_name": goal_station_name,
        "total_distance_km": round(
            total_distance_km,
            3,
        ),
        "estimated_walking_time_min": round(
            walking_minutes,
            1,
        ),
        "improvement_km": round(
            improvement_km,
            3,
        ),
        "improvement_rate": round(
            improvement_rate,
            1,
        ),
    }

    return fieldnames, row


def export_route_to_csv(
        route,
        locations,
        output_file,
):
    """
    最適化した巡回ルートをCSVへ出力する。
    """

    fieldnames, rows = create_route_rows(
        route,
        locations,
    )

    with open(
        output_file,
        mode="w",
        newline="",
        encoding="utf-8-sig",
    ) as csv_file:
        writer = csv.DictWriter(
            csv_file,
            fieldnames=fieldnames,
        )

        writer.writeheader()
        writer.writerows(rows)

    print()
    print("=== CSV Export ===")
    print(f"Saved route: {output_file}")
    print(
        f"Number of route points: "
        f"{len(rows)}"
    )


def export_route_summary_to_csv(
        start_station_name,
        goal_station_name,
        total_distance_km,
        walking_minutes,
        improvement_km,
        improvement_rate,
        output_file,
):
    """
    ルート計算結果の概要をCSVへ出力する。
    """

    fieldnames, row = create_summary_rows(
        start_station_name,
        goal_station_name,
        total_distance_km,
        walking_minutes,
        improvement_km,
        improvement_rate,
    )

    with open(
        output_file,
        mode="w",
        newline="",
        encoding="utf-8-sig",
    ) as csv_file:
        writer = csv.DictWriter(
            csv_file,
            fieldnames=fieldnames,
        )

        writer.writeheader()
        writer.writerow(row)


def export_results_to_excel(
        route,
        locations,
        start_station_name,
        goal_station_name,
        total_distance_km,
        walking_minutes,
        improvement_km,
        improvement_rate,
        output_file,
):
    """
    最適化ルートと概要を、
    1つのExcelファイルへ出力する。
    """

    route_fieldnames, route_rows = (
        create_route_rows(
            route,
            locations,
        )
    )

    summary_fieldnames, summary_row = (
        create_summary_rows(
            start_station_name,
            goal_station_name,
            total_distance_km,
            walking_minutes,
            improvement_km,
            improvement_rate,
        )
    )

    workbook = Workbook()

    route_sheet = workbook.active
    route_sheet.title = "route"

    route_sheet.append(route_fieldnames)

    for row in route_rows:
        values = [
            row.get(fieldname, "")
            for fieldname in route_fieldnames
        ]

        route_sheet.append(values)

    summary_sheet = workbook.create_sheet(
        title="summary"
    )

    summary_sheet.append(summary_fieldnames)

    summary_values = [
        summary_row.get(fieldname, "")
        for fieldname in summary_fieldnames
    ]

    summary_sheet.append(summary_values)

    workbook.save(output_file)

    print()
    print("=== Excel Export ===")
    print(f"Saved workbook: {output_file}")
    print(
        f"Number of route points: "
        f"{len(route_rows)}"
    )


def export_results(
        input_file,
        route,
        locations,
        start_station_name,
        goal_station_name,
        total_distance_km,
        walking_minutes,
        improvement_km,
        improvement_rate,
        output_path,
):
    """
    入力ファイルと同じ形式で結果を出力する。

    CSVの場合:
        選択されたフォルダへ
        route.csvとsummary.csvを保存する。
    
    Excelの場合:
        選択されたファイルパスへ
        optimized_route.xlsxを保存する。
    """

    input_path = Path(input_file)
    extension = input_path.suffix.lower()

    output_path = Path(output_path)

    if extension == ".csv":
        route_output_file = (
            output_path / "route.csv"
        )

        summary_output_file = (
            output_path / "summary.csv"
        )

        export_route_to_csv(
            route,
            locations,
            route_output_file,
        )

        export_route_summary_to_csv(
            start_station_name,
            goal_station_name,
            total_distance_km,
            walking_minutes,
            improvement_km,
            improvement_rate,
            summary_output_file,
        )

        print(
            f"Saved summary: "
            f"{summary_output_file}"
        )

        return
    
    if extension == ".xlsx":
        export_results_to_excel(
            route,
            locations,
            start_station_name,
            goal_station_name,
            total_distance_km,
            walking_minutes,
            improvement_km,
            improvement_rate,
            output_path,
        )

        return
    
    raise ValueError(
        "対応していない入力形式です。"
        "CSVまたはExcelを指定してください。"
    )