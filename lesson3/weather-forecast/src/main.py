import flet as ft
import requests

AREA_URL = "https://www.jma.go.jp/bosai/common/const/area.json"
FORECAST_URL = "https://www.jma.go.jp/bosai/forecast/data/forecast/{area_code}.json"


def fetch_areas() -> list[tuple[str, str]]:
    """地域コードと地域名（offices）の一覧を取得"""
    data = requests.get(AREA_URL, timeout=10).json()
    offices = data.get("offices", {})
    return [(code, info["name"]) for code, info in offices.items()]


def fetch_forecast(area_code: str) -> list[dict]:
    """選択した地域の天気予報データを取得"""
    url = FORECAST_URL.format(area_code=area_code)
    data = requests.get(url, timeout=10).json()
    if not data:
        return []

    time_series = data[0].get("timeSeries", [])
    if not time_series:
        return []

    first_series = time_series[0]
    time_defines = first_series.get("timeDefines", [])
    areas = first_series.get("areas", [])

    results = []
    for area in areas:
        area_name = area.get("area", {}).get("name", "不明")
        weathers = area.get("weathers", [])
        winds = area.get("winds", [])
        waves = area.get("waves", [])

        items = []
        for i, dt in enumerate(time_defines):
            items.append({
                "time": dt[:16].replace("T", " "),
                "weather": weathers[i] if i < len(weathers) else "-",
                "wind": winds[i] if i < len(winds) else "",
                "wave": waves[i] if i < len(waves) else "",
            })
        results.append({"area_name": area_name, "items": items})

    return results


def main(page: ft.Page):
    page.title = "気象庁 天気予報アプリ"
    page.scroll = ft.ScrollMode.AUTO

    status_text = ft.Text("地域を選択してください")
    forecast_container = ft.ResponsiveRow(spacing=10, run_spacing=10)

    def on_select_area(area_code: str, area_name: str):
        status_text.value = f"{area_name}（{area_code}）の天気予報を取得中..."
        forecast_container.controls.clear()
        page.update()

        try:
            forecasts = fetch_forecast(area_code)
            if not forecasts:
                status_text.value = f"{area_name} の予報データが見つかりませんでした。"
                page.update()
                return

            for block in forecasts:
                tiles = []
                for item in block["items"]:
                    subtitle_parts = [p for p in [item["wind"], item["wave"]] if p]
                    tiles.append(
                        ft.ListTile(
                            title=ft.Text(f"{item['time']}：{item['weather']}"),
                            subtitle=ft.Text(" / ".join(subtitle_parts)) if subtitle_parts else None,
                        )
                    )

                card = ft.ExpansionTile(
                    title=ft.Text(block["area_name"], weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text(f"{len(tiles)} 件の予報"),
                    controls=tiles,
                )
                forecast_container.controls.append(
                    ft.Container(
                        content=card,
                        col={"sm": 12, "md": 6},
                        padding=8,
                        border=ft.Border.all(1, ft.Colors.OUTLINE_VARIANT),
                        border_radius=8,
                    )
                )

            status_text.value = f"{area_name} の天気予報"
        except Exception as e:
            status_text.value = f"取得エラー: {e}"

        page.update()

    area_list_view = ft.ListView(expand=True, spacing=2)
    try:
        areas = fetch_areas()
        for code, name in areas:
            area_list_view.controls.append(
                ft.ListTile(
                    title=ft.Text(name),
                    subtitle=ft.Text(f"コード: {code}"),
                    on_click=lambda e, c=code, n=name: on_select_area(c, n),
                )
            )
    except Exception as e:
        area_list_view.controls.append(ft.ListTile(title=ft.Text(f"地域リスト取得失敗: {e}")))

    layout = ft.ResponsiveRow(
        controls=[
            ft.Column(
                controls=[
                    ft.Text("地域リスト", size=18, weight=ft.FontWeight.BOLD),
                    ft.Container(
                        content=area_list_view,
                        height=500,
                        border=ft.Border.all(1, ft.Colors.OUTLINE_VARIANT),
                        border_radius=8,
                    ),
                ],
                col={"sm": 12, "md": 4},
            ),
            ft.Column(
                controls=[
                    ft.Text("天気予報", size=18, weight=ft.FontWeight.BOLD),
                    status_text,
                    forecast_container,
                ],
                col={"sm": 12, "md": 8},
            ),
        ]
    )

    page.add(layout)


ft.run(main)