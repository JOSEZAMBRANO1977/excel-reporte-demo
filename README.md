# excel-reporte-demo

Demo en Python (pandas + openpyxl) para limpiar datos de ventas y exportar un archivo `.xlsx` auditable de **3 hojas**:

* **Resumen:** metricas generales (Filas originales, Filas limpias, Filas descartadas, Total ventas).
* **Datos_Limpios:** registros normalizados, sin duplicados ni valores invalidos, con columna `subtotal`.
* **Descartados:** registros rechazados junto con su `motivo_descarte`.

## Columnas requeridas
* `producto`
* `cantidad`
* `precio`
## Vista previa del reporte generado

### Hoja `Resumen`
![Resumen del reporte](docs/docsresumen.png)

### Hoja `Descartados`
![Registros descartados con motivo](docs/doscdescartados.png)


## Instalacion y ejecucion rapida
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Pruebas unitarias
```bash
python -m unittest discover -s tests -v
```

## Personalizacion para clientes (alcance freelance)
* Mapeo de columnas a nombres de tu ERP, POS o planilla actual.
* Reglas de deduplicacion (por factura/folio, fecha o combinacion de campos).
* Impuestos, descuentos, monedas o formato visual corporativo en `openpyxl`.
* Integracion con una interfaz web (por ejemplo, Django, como en **CleanSales**).
