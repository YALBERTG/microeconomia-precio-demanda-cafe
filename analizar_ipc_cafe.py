from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parent
DATA_FILE = PROJECT_DIR / "data" / "ipc_cafe.csv"
RESULTS_FILE = PROJECT_DIR / "data" / "ipc_cafe_resultados.csv"
FIGURES_DIR = PROJECT_DIR / "figuras"
CHART_FILE = FIGURES_DIR / "ipc_cafe_vs_ipc_general.png"


def load_data() -> pd.DataFrame:
    """Read and validate the monthly BCRD indices from the project CSV."""
    if not DATA_FILE.exists():
        raise SystemExit(f"No encuentro el archivo de datos: {DATA_FILE}")

    data = pd.read_csv(DATA_FILE)
    required_columns = {"month", "coffee_index", "general_ipc"}
    missing_columns = required_columns.difference(data.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise SystemExit(f"Faltan estas columnas en {DATA_FILE.name}: {missing}")

    if data.empty:
        raise SystemExit(
            "El archivo data/ipc_cafe.csv todavía no tiene datos. "
            "Añade los valores mensuales del BCRD y vuelve a ejecutar el script."
        )

    data = data.copy()
    data["month"] = pd.to_datetime(data["month"], format="%Y-%m", errors="coerce")
    for column in ("coffee_index", "general_ipc"):
        data[column] = pd.to_numeric(data[column], errors="coerce")

    if data[["month", "coffee_index", "general_ipc"]].isna().any().any():
        raise SystemExit(
            "Hay fechas o valores vacíos/no numéricos. Revisa month, "
            "coffee_index y general_ipc en data/ipc_cafe.csv."
        )

    if data["month"].duplicated().any():
        raise SystemExit("Hay meses repetidos en data/ipc_cafe.csv.")

    data = data.sort_values("month").reset_index(drop=True)
    if (data[["coffee_index", "general_ipc"]] <= 0).any().any():
        raise SystemExit("Los índices deben ser números mayores que cero.")

    month_numbers = data["month"].dt.year * 12 + data["month"].dt.month
    if len(month_numbers) > 1 and not month_numbers.diff().iloc[1:].eq(1).all():
        raise SystemExit(
            "La serie tiene meses faltantes. Completa todos los meses entre "
            "la primera y la última observación antes de calcular variaciones."
        )

    return data


def analyze(data: pd.DataFrame) -> pd.DataFrame:
    results = data.copy()
    results["coffee_monthly_pct"] = results["coffee_index"].pct_change() * 100
    results["general_monthly_pct"] = results["general_ipc"].pct_change() * 100
    results["coffee_yoy_pct"] = results["coffee_index"].pct_change(12) * 100
    results["general_yoy_pct"] = results["general_ipc"].pct_change(12) * 100
    results["coffee_cumulative_pct"] = (
        results["coffee_index"] / results["coffee_index"].iloc[0] - 1
    ) * 100
    results["general_cumulative_pct"] = (
        results["general_ipc"] / results["general_ipc"].iloc[0] - 1
    ) * 100
    return results


def make_chart(results: pd.DataFrame) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    chart_data = results.copy()
    chart_data["coffee_base_100"] = (
        chart_data["coffee_index"] / chart_data["coffee_index"].iloc[0]
    ) * 100
    chart_data["general_base_100"] = (
        chart_data["general_ipc"] / chart_data["general_ipc"].iloc[0]
    ) * 100

    plt.figure(figsize=(10, 6))
    plt.plot(chart_data["month"], chart_data["coffee_base_100"], label="Café molido")
    plt.plot(chart_data["month"], chart_data["general_base_100"], label="IPC general")
    plt.title("Índice de precios: café molido e IPC general")
    plt.xlabel("Mes")
    plt.ylabel("Índice (primer mes = 100)")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(CHART_FILE, dpi=160)
    plt.close()


def main() -> None:
    data = load_data()
    results = analyze(data)
    results.to_csv(RESULTS_FILE, index=False, date_format="%Y-%m")
    make_chart(results)

    last = results.iloc[-1]
    print(f"Resultados guardados en: {RESULTS_FILE}")
    print(f"Gráfico guardado en: {CHART_FILE}")
    if pd.notna(last["coffee_cumulative_pct"]) and pd.notna(last["general_cumulative_pct"]):
        print(
            f"Cambio acumulado desde {results.iloc[0]['month']:%Y-%m} hasta "
            f"{last['month']:%Y-%m}: café {last['coffee_cumulative_pct']:.2f}% | "
            f"IPC general {last['general_cumulative_pct']:.2f}%"
        )


if __name__ == "__main__":
    main()
