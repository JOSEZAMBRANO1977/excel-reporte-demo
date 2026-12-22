import pandas as pd


COLUMNAS_REQUERIDAS = {"producto", "cantidad", "precio"}


def generar_reporte_excel(df_entrada: pd.DataFrame, ruta_salida: str) -> dict:
    """Limpia un DataFrame de ventas y exporta un Excel con 3 hojas."""
    if not COLUMNAS_REQUERIDAS.issubset(df_entrada.columns):
        faltantes = sorted(COLUMNAS_REQUERIDAS - set(df_entrada.columns))
        raise ValueError(
            f"Faltan columnas requeridas: {', '.join(faltantes)}."
        )

    trabajo = df_entrada.copy()
    filas_originales = len(trabajo)

    # Normalizar tipos y espacios
    trabajo["producto"] = trabajo["producto"].astype(str).str.strip()
    trabajo["cantidad"] = pd.to_numeric(trabajo["cantidad"], errors="coerce")
    trabajo["precio"] = pd.to_numeric(trabajo["precio"], errors="coerce")

    # Identificar filas descartadas y su motivo
    cond_nulo = trabajo[["producto", "cantidad", "precio"]].isna().any(axis=1)
    cond_vacio = trabajo["producto"] == ""
    cond_invalido = (trabajo["cantidad"] <= 0) | (trabajo["precio"] < 0)
    cond_duplicado = trabajo.duplicated(subset=["producto", "cantidad", "precio"], keep="first")

    motivos = []
    for i in trabajo.index:
        if cond_nulo.loc[i] or cond_vacio.loc[i]:
            motivos.append("Dato faltante o no numerico")
        elif cond_invalido.loc[i]:
            motivos.append("Cantidad o precio invalido")
        elif cond_duplicado.loc[i]:
            motivos.append("Fila duplicada")
        else:
            motivos.append("")

    trabajo["motivo_descarte"] = motivos

    limpios = trabajo[trabajo["motivo_descarte"] == ""].drop(columns=["motivo_descarte"]).copy()
    descartados = trabajo[trabajo["motivo_descarte"] != ""].copy()

    limpios["subtotal"] = limpios["cantidad"] * limpios["precio"]
    total_ventas = round(float(limpios["subtotal"].sum()), 2)

    resumen_df = pd.DataFrame([
        {"Metrica": "Filas originales", "Valor": filas_originales},
        {"Metrica": "Filas limpias", "Valor": len(limpios)},
        {"Metrica": "Filas descartadas", "Valor": len(descartados)},
        {"Metrica": "Total ventas", "Valor": total_ventas},
    ])

    with pd.ExcelWriter(ruta_salida, engine="openpyxl") as writer:
        resumen_df.to_excel(writer, sheet_name="Resumen", index=False)
        limpios.to_excel(writer, sheet_name="Datos_Limpios", index=False)
        descartados.to_excel(writer, sheet_name="Descartados", index=False)

    return {
        "filas_originales": filas_originales,
        "filas_limpias": len(limpios),
        "filas_descartadas": len(descartados),
        "total_ventas": total_ventas,
        "archivo": str(ruta_salida),
    }
