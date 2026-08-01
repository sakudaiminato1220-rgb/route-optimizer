from pathlib import Path
import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox

from file_loader import load_file, load_station_master
from resource_path import get_resource_path
from file_exporter import export_results
from file_selector import (
    select_csv_output_directory,
    select_excel_output_file,
)
from main import (
    calculate_center_location,
    create_distance_list,
    find_best_route,
    two_opt,
)
from station_search import find_nearest_stations_from_master
from time_estimator import calculate_walking_time


STATION_MASTER_FILE = get_resource_path(
    "data/master/stations.csv"
)


class RouteOptimizerGUI:
    """
    Route OptimizerのGUI画面を管理するクラス。
    """


    def __init__(self, root):
        """
        GUIの初期設定を行う。
        """

        self.root = root
        self.root.title("Route Optimizer")
        self.root.geometry("650x850")
        self.root.minsize(550, 750)

        self.selected_file_path = None
        self.loaded_locations = None
        self.station_candidates = []
        self.stations_from_master = None

        self.start_station_location = None
        self.goal_station_location = None

        self.route_locations = None
        self.optimized_route = None
        self.total_distance = None
        self.walking_minutes = None
        self.improvement = None
        self.improvement_rate = None

        self.selected_start_station_index = tk.IntVar(
            value=-1
        )

        self.selected_goal_station_index = tk.IntVar(
            value=-1
        )

        self.use_different_goal_station = tk.BooleanVar(
            value=False
        )

        self.goal_station_radio_buttons = []

        self.file_path_text = tk.StringVar(
            value="ファイルが選択されていません"
        )

        self.status_text = tk.StringVar(
            value="入力ファイルを選択してください"
        )

        self.result_text = tk.StringVar(
            value="ルートを最適化するとここに結果が表示されます"
        )

        self.create_widgets()
    

    def create_widgets(self):
        """
        画面に部品を配置する。
        """

        title_label = tk.Label(
            self.root,
            text="Route Optimizer",
            font=("", 22, "bold"),
        )
        title_label.pack(
            pady=(25, 20)
        )

        description_label = tk.Label(
            self.root,
            text=(
                "ダウンロードしたCSVまたはExcelファイルを選択してください"
            ),
            font=("", 11),
        )
        description_label.pack(
            pady=(0, 15)
        )

        select_button = tk.Button(
            self.root,
            text="入力ファイルを選択",
            font=("", 12),
            width=22,
            command=self.select_input_file,
        )
        select_button.pack(
            pady=(0, 15)
        )

        file_path_label = tk.Label(
            self.root,
            textvariable=self.file_path_text,
            font=("", 10),
            fg="blue",
            justify="center",
            wraplength=560,
        )
        file_path_label.pack(
            pady=(0, 20),
        )

        self.load_button = tk.Button(
            self.root,
            text="ファイルを読み込む",
            font=("", 12),
            width=22,
            command=self.load_selected_file,
            state="disabled"
        )
        self.load_button.pack()

        status_label = tk.Label(
            self.root,
            textvariable=self.status_text,
            font=("", 10),
        )
        status_label.pack(
            pady=(12, 0)
        )

        self.station_frame = tk.LabelFrame(
            self.root,
            text="駅候補",
            font=("", 11, "bold"),
            padx=20,
            pady=12,
        )

        self.station_frame.pack(
            fill="x",
            padx=45,
            pady=(20, 0),
        )

        self.station_message_label = tk.Label(
            self.station_frame,
            text="ファイルを読み込むと駅候補が表示されます",
            font=("", 10),
        )

        self.station_message_label.pack()

        self.confirm_station_button = tk.Button(
            self.root,
            text="この駅を使用する",
            font=("", 12),
            width=22,
            command=self.confirm_selected_station,
            state="disabled",
        )

        self.confirm_station_button.pack(
            pady=(15, 0),
        )

        self.optimize_button = tk.Button(
            self.root,
            text="ルートを最適化する",
            font=("", 12, "bold"),
            width=22,
            command=self.optimize_route,
            state="disabled",
        )

        self.optimize_button.pack(
            pady=(12, 0),
        )

        self.result_frame = tk.LabelFrame(
            self.root,
            text="最適化結果",
            font=("", 11, "bold"),
            padx=20,
            pady=12,
        )

        self.result_frame.pack(
            fill="x",
            padx=45,
            pady=(15, 0),
        )

        result_label = tk.Label(
            self.result_frame,
            textvariable=self.result_text,
            font=("", 10),
            justify="left",
        )

        result_label.pack(
            anchor="w"
        )

        self.save_button = tk.Button(
            self.root,
            text="最適化結果を保存する",
            font=("", 12, "bold"),
            width=22,
            command=self.save_results,
            state="disabled",
        )

        self.save_button.pack(
            pady=(15, 15),
        )

        self.restart_button = tk.Button(
            self.root,
            text="別のファイルを処理する",
            font=("", 11),
            width=22,
            command=self.reset_application,
            state="disabled",
        )

        self.restart_button.pack(
            pady=(0, 20),
        )
    

    def reset_optimization_results(self):
        """
        以前のルート最適化結果を初期化する。
        """

        self.route_locations = None
        self.optimized_route = None
        self.total_distance = None
        self.walking_minutes = None
        self.improvement = None
        self.improvement_rate = None

        self.optimize_button.config(
            state="disabled"
        )

        self.result_text.set(
            "ルートを最適化するとここに結果が表示されます"
        )

        self.save_button.config(
            state="disabled"
        )
    

    def reset_application(self):
        """
        GUIと内部データを初期状態へ戻し、
        別の入力ファイルを処理できる状態にする。
        """

        self.selected_file_path = None
        self.loaded_locations = None
        self.station_candidates = []
        self.stations_from_master = None
        self.start_station_location = None
        self.goal_station_location = None

        self.selected_start_station_index.set(-1)
        self.selected_goal_station_index.set(-1)
        self.use_different_goal_station.set(False)

        self.goal_station_radio_buttons = []

        self.reset_optimization_results()

        self.file_path_text.set(
            "ファイルが選択されていません"
        )

        self.status_text.set(
            "入力ファイルを選択してください"
        )

        self.load_button.config(
            state="disabled"
        )

        self.confirm_station_button.config(
            state="disabled"
        )

        self.restart_button.config(
            state="disabled"
        )

        for widget in self.station_frame.winfo_children():
            widget.destroy()
        
        self.station_message_label = tk.Label(
            self.station_frame,
            text="ファイルを読み込むと駅候補が表示されます",
            font=("", 10),
        )

        self.station_message_label.pack()
    

    def get_default_input_directory(self):
        """
        Downloadsフォルダが存在すれば返す。
        存在しなければホームフォルダを返す。
        """

        downloads_directory = (
            Path.home() / "Downloads"
        )

        if downloads_directory.exists():
            return downloads_directory
        
        return Path.home()
    

    def select_input_file(self):
        """
        CSVまたはExcelファイルを選択し、
        選択結果を画面へ表示する。
        """

        file_path = filedialog.askopenfilename(
            parent=self.root,
            title="巡回ファイルを選択してください",
            initialdir=self.get_default_input_directory(),
            filetypes=[
                ("CSVファイル", "*.csv"),
                ("Excelファイル", "*.xlsx"),
            ],
        )

        if not file_path:
            return
        
        self.selected_file_path = Path(file_path)
        self.loaded_locations = None
        self.station_candidates = []
        self.start_station_location = None
        self.goal_station_location = None

        self.load_button.config(
            state="normal"
        )

        self.reset_optimization_results()

        self.restart_button.config(
            state="disabled"
        )

        self.selected_start_station_index.set(-1)
        self.selected_goal_station_index.set(-1)
        self.use_different_goal_station.set(False)

        self.goal_station_radio_buttons = []

        self.confirm_station_button.config(
            state="disabled"
        )

        for widget in self.station_frame.winfo_children():
            widget.destroy()
        
        self.station_message_label = tk.Label(
            self.station_frame,
            text="ファイルを読み込むと駅候補が表示されます",
            font=("", 10),
        )

        self.station_message_label.pack()

        self.file_path_text.set(
            str(self.selected_file_path)
        )

        self.status_text.set(
            "ファイルが選択されましたので読み込みを実行してください"
        )
    

    def search_station_candidates(self):
        """
        読み込んだ物件の中心地点を計算し、
        最寄り駅3件を取得する。
        """

        center_location = calculate_center_location(
            self.loaded_locations
        )

        self.stations_from_master = load_station_master(
            STATION_MASTER_FILE
        )

        self.station_candidates = (
            find_nearest_stations_from_master(
                self.stations_from_master,
                center_location,
                limit=3,
            )
        )
    

    def display_station_candidates(self):
        """
        取得した駅候補を
        スタート用とゴール用のラジオボタンとして画面へ表示する。
        """

        for widget in self.station_frame.winfo_children():
            widget.destroy()

        self.selected_start_station_index.set(-1)
        self.selected_goal_station_index.set(-1)
        self.use_different_goal_station.set(False)

        self.goal_station_radio_buttons = []

        start_label = tk.Label(
            self.station_frame,
            text="スタート地点を選択してください",
            font=("", 10, "bold"),
        )

        start_label.pack(
            anchor="w",
            pady=(0, 6),
        )

        for index, station in enumerate(
            self.station_candidates
        ):
            station_name = station["display_name"]

            distance = station["distance_from_center"]

            start_radio_button = tk.Radiobutton(
                self.station_frame,
                text=(
                    f"{station_name}"
                    f" 中心から {distance:.3f} km"
                ),
                variable=self.selected_start_station_index,
                value=index,
                command=self.handle_start_station_selection_change,
                font=("", 11),
            )

            start_radio_button.pack(
                anchor="w",
                pady=3,
            )

        different_goal_checkbutton = tk.Checkbutton(
            self.station_frame,
            text="ゴール駅を別に選択する",
            variable=self.use_different_goal_station,
            command=self.toggle_goal_station_selection,
            font=("", 10),
        )

        different_goal_checkbutton.pack(
            anchor="w",
            pady=(12, 8),
        )

        goal_label = tk.Label(
            self.station_frame,
            text="ゴール駅を選択してください",
            font=("", 10, "bold"),
        )

        goal_label.pack(
            anchor="w",
            pady=(0, 6),
        )

        for index, station in enumerate(
            self.station_candidates
        ):
            station_name = station["display_name"]

            distance = station["distance_from_center"]

            goal_radio_button = tk.Radiobutton(
                self.station_frame,
                text=(
                    f"{station_name}"
                    f" 中心から {distance:.3f} km"
                ),
                variable=self.selected_goal_station_index,
                value=index,
                command=self.handle_goal_station_selection_change,
                font=("", 11),
                state="disabled",
            )

            goal_radio_button.pack(
                anchor="w",
                pady=3,
            )

            self.goal_station_radio_buttons.append(
                goal_radio_button
            )

        self.confirm_station_button.config(
            state="normal"
        )
    

    def handle_start_station_selection_change(self):
        """
        スタート駅の選択が変更されたときの処理。
        別のゴール駅を使用しない場合は、ゴール駅をスタート駅と同じにする。
        """

        if not self.use_different_goal_station.get():
            self.selected_goal_station_index.set(
                self.selected_start_station_index.get()
            )

        self.start_station_location = None
        self.goal_station_location = None

        self.reset_optimization_results()

        self.status_text.set(
            "駅候補を選択したので「この駅を使用する」ボタンを押してください"
        )


    def handle_goal_station_selection_change(self):
        """
        ゴール駅の選択が変更されたときの処理。
        """

        self.start_station_location = None
        self.goal_station_location = None

        self.reset_optimization_results()

        self.status_text.set(
            "駅候補を選択したので「この駅を使用する」ボタンを押してください"
        )


    def toggle_goal_station_selection(self):
        """
        チェックボックスの状態に応じて、
        ゴール駅のラジオボタンを有効・無効にする。
        """

        if self.use_different_goal_station.get():
            new_state = "normal"

        else:
            new_state = "disabled"

            self.selected_goal_station_index.set(
                self.selected_start_station_index.get()
            )

        for radio_button in self.goal_station_radio_buttons:
            radio_button.config(
                state=new_state
            )

        self.start_station_location = None
        self.goal_station_location = None

        self.reset_optimization_results()

        self.status_text.set(
            "駅候補を確認して"
            "「この駅を使用する」ボタンを押してください"
        )


    def confirm_selected_station(self):
        """
        選択されたスタート駅とゴール駅を取得し、
        ルート計算用の駅データとして保存する。
        """

        start_index = (
            self.selected_start_station_index.get()
        )

        if start_index == -1:
            messagebox.showwarning(
                "スタート駅未選択",
                "スタート駅を選択してください",
                parent=self.root,
            )
            return
        
        if start_index >= len(
            self.station_candidates
        ):
            messagebox.showerror(
                "駅選択エラー",
                "選択されたスタート駅情報を取得できませんでした",
                parent=self.root,
            )
            return

        if self.use_different_goal_station.get():
            goal_index = (
                self.selected_goal_station_index.get()
            )

            if goal_index == -1:
                messagebox.showwarning(
                    "ゴール駅未選択",
                    "ゴール駅を選択してください",
                    parent=self.root,
                )
                return

            if goal_index >= len(
                self.station_candidates
            ):
                messagebox.showerror(
                    "駅選択エラー",
                    "選択されたゴール駅の情報を取得できませんでした",
                    parent=self.root,
                )
                return

        else:
            goal_index = start_index

            self.selected_goal_station_index.set(
                start_index
            )

        selected_start_station = (
            self.station_candidates[start_index]
        )

        selected_goal_station = (
            self.station_candidates[goal_index]
        )

        self.start_station_location = {
            "name": selected_start_station[
                "display_name"
                ],
            "address": "",
            "lat": selected_start_station["lat"],
            "lng": selected_start_station["lng"],
        }

        self.goal_station_location = {
            "name": selected_goal_station[
                "display_name"
            ],
            "address": "",
            "lat": selected_goal_station["lat"],
            "lng": selected_goal_station["lng"],
        }

        self.optimize_button.config(
            state="normal"
        )

        self.status_text.set(
            (
                f"スタート駅: "
                f"{self.start_station_location['name']} / "
                f"ゴール駅: "
                f"{self.goal_station_location['name']}"
            )
        )

        messagebox.showinfo(
            "駅選択完了",
            (
                "スタート駅とゴール駅を設定しました\n\n"
                f"スタート駅: "
                f"{self.start_station_location['name']}\n"
                f"ゴール駅: "
                f"{self.goal_station_location['name']}"
            ),
            parent=self.root,
        )
    

    def optimize_route(self):
        """
        選択された駅と物件一覧を使って、
        巡回ルートを最適化する。
        """

        if self.loaded_locations is None:
            messagebox.showwarning(
                "物件データ未読込",
                "先に入力ファイルを読み込んでください",
                parent=self.root,
            )
            return
        
        if (
            self.start_station_location is None
            or self.goal_station_location is None
        ):
            messagebox.showwarning(
                "駅未確定",
                "スタート駅とゴール駅を確定してください",
                parent=self.root,
            )
            return
        
        try:
            self.status_text.set(
                "ルートを最適化しています..."
            )

            self.root.update_idletasks()

            locations = []

            for spot in self.loaded_locations:
                location = dict(spot)

                if "name" not in location:
                    location["name"] = location.pop(
                        "building name"
                    )
                
                location["lat"] = float(
                    location["lat"]
                )

                location["lng"] = float(
                    location["lng"]
                )

                locations.append(location)

            locations.insert(
                0,
                dict(self.start_station_location),
            )

            locations.append(
                dict(self.goal_station_location)
            )

            goal_index = len(locations) - 1

            distances = create_distance_list(
                locations,
                verbose=False,
            )

            best_route, best_total_distance = (
                find_best_route(
                    locations,
                    distances,
                    goal_index,
                    verbose=False,
                )
            )

            improved_route, improved_distance = (
                two_opt(
                    best_route,
                    distances,
                )
            )

            improvement = (
                best_total_distance
                - improved_distance
            )

            if best_total_distance > 0:
                improvement_rate = (
                    improvement
                    / best_total_distance
                ) * 100
            else:
                improvement_rate = 0
            
            walking_minutes = calculate_walking_time(
                improved_distance
            )

            self.route_locations = locations
            self.optimized_route = improved_route
            self.total_distance = improved_distance
            self.walking_minutes = walking_minutes
            self.improvement = improvement
            self.improvement_rate = improvement_rate

            self.status_text.set(
                "ルート最適化が完了しました"
            )

            self.result_text.set(
                (
                    
                    f"スタート駅: {self.start_station_location['name']}\n"
                    f"ゴール駅: {self.goal_station_location['name']}\n"
                    f"物件件数: {len(self.loaded_locations)}件\n"
                    f"総距離: {self.total_distance:.3f} km\n"
                    f"概算歩行時間: {self.walking_minutes:.1f}分\n"
                    f"2-opt短縮距離: {self.improvement:.3f} km\n"
                    f"改善率: {self.improvement_rate:.1f}%"
                )
            )

            self.save_button.config(
                state="normal"
            )
        
        except Exception as error:
            self.route_locations = None
            self.optimized_route = None
            self.total_distance = None
            self.walking_minutes = None
            self.improvement = None
            self.improvement_rate = None

            self.result_text.set(
                "ルート最適化に失敗しました"
            )

            self.save_button.config(
                state="disabled"
            )

            self.status_text.set(
                "ルート最適化に失敗しました"
            )

            messagebox.showerror(
                "最適化エラー",
                (
                    "巡回ルートを最適化できませんでした\n\n"
                    f"エラー内容:\n{error}"
                ),
                parent=self.root,
            )
    

    def save_results(self):
        """
        最適化結果の保存先を選択し、
        CSVまたはExcelとして出力する。
        """

        if self.selected_file_path is None:
            messagebox.showwarning(
                "入力ファイル未選択",
                "入力ファイルが選択されていません",
                parent=self.root,
            )
            return
        
        if (
            self.optimized_route is None
            or self.route_locations is None
            or self.start_station_location is None
            or self.goal_station_location is None
            or self.total_distance is None
            or self.walking_minutes is None
            or self.improvement is None
            or self.improvement_rate is None
        ):
            messagebox.showwarning(
                "最適化結果なし",
                "先にルート最適化を実行してください",
                parent=self.root,
            )
            return
        
        input_extension = (
            self.selected_file_path.suffix.lower()
        )

        try:
            if input_extension == ".csv":
                output_directory = (
                    select_csv_output_directory()
                )

                if not output_directory:
                    return
                
                output_path = Path(
                    output_directory
                )

            elif input_extension == ".xlsx":
                output_file = (
                    select_excel_output_file()
                )

                if not output_file:
                    return
                
                output_path = Path(
                    output_file
                )
            
            else:
                raise ValueError(
                    "対応していない入力形式です"
                    "CSVまたはExcelを指定してください"
                )
            
            self.status_text.set(
                "最適化結果を保存しています..."
            )

            self.root.update_idletasks()

            export_results(
                self.selected_file_path,
                self.optimized_route,
                self.route_locations,
                self.start_station_location["name"],
                self.goal_station_location["name"],
                self.total_distance,
                self.walking_minutes,
                self.improvement,
                self.improvement_rate,
                output_path,
            )

            self.status_text.set(
                "最適化結果を保存しました"
            )

            self.restart_button.config(
                state="normal"
            )

            messagebox.showinfo(
                "保存完了",
                (
                    "最適化結果を保存しました\n\n"
                    f"保存先:\n{output_path}"
                ),
                parent=self.root,
            )
        
        except Exception as error:
            self.status_text.set(
                "最適化結果の保存に失敗しました"
            )

            messagebox.showerror(
                "保存エラー",
                (
                    "最適化結果を保存できませんでした\n\n"
                    f"エラー内容:\n{error}"
                ),
                parent=self.root,
            )
    

    def load_selected_file(self):
        """
        選択されたCSVまたはExcelファイルを読み込む。
        """

        if self.selected_file_path is None:
            messagebox.showwarning(
                "入力ファイル未選択",
                "先にCSVまたはExcelファイルを選択してください",
                parent=self.root,
            )
            return
        
        self.start_station_location = None
        self.goal_station_location = None

        self.reset_optimization_results()

        self.restart_button.config(
            state="disabled"
        )

        self.confirm_station_button.config(
            state="disabled"
        )
        
        try:
            self.status_text.set(
                "ファイルを読み込んでいます..."
            )

            self.root.update_idletasks()

            self.loaded_locations = load_file(
                self.selected_file_path
            )

            self.search_station_candidates()
            self.display_station_candidates()

            number_of_locations = len(
                self.loaded_locations
            )

            self.status_text.set(
                f"読み込み完了: {number_of_locations}件"
            )
        
            messagebox.showinfo(
                "読み込み完了",
                (
                    "入力ファイルを正常に読み込みました\n\n"
                    f"物件件数: {number_of_locations}件\n\n"
                    "画面に表示された駅候補から、"
                    "出発駅を選択してください"
                ),
                parent=self.root,
            )

        except Exception as error:
            self.loaded_locations = None
            self.station_candidates = []
            self.stations_from_master = None
            self.start_station_location = None
            self.goal_station_location = None

            self.selected_start_station_index.set(-1)
            self.selected_goal_station_index.set(-1)
            self.use_different_goal_station.set(False)

            self.goal_station_radio_buttons = []

            self.reset_optimization_results()

            self.confirm_station_button.config(
                state="disabled"
            )

            for widget in self.station_frame.winfo_children():
                widget.destroy()
            
            error_station_label = tk.Label(
                self.station_frame,
                text="駅候補を表示できませんでした",
                font=("", 10),
            )

            error_station_label.pack()

            self.status_text.set(
                "ファイルの読み込みに失敗しました"
            )

            messagebox.showerror(
                "読み込みエラー",
                (
                    "入力ファイルを読み込めませんでした\n\n"
                    f"エラー内容:\n{error}"
                ),
                parent=self.root,
            )
    

def main():
    """
    Route OptimizerのGUIを起動する。
    """

    root = tk.Tk()

    icon_path = get_resource_path(
        "assets/route_optimizer.png"
    )

    if icon_path.exists():
        root.app_icon = tk.PhotoImage(file=icon_path)
        root.iconphoto(True, root.app_icon)

    RouteOptimizerGUI(root)

    root.mainloop()


if __name__ == "__main__":
    main()