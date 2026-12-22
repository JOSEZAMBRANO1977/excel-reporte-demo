import os
import tempfile
import unittest

import openpyxl
import pandas as pd

from reporte.exportador import generar_reporte_excel


class TestExportadorExcel(unittest.TestCase):
    def test_genera_excel_con_tres_hojas_y_metricas_correctas(self):
        df = pd.DataFrame([
            {"producto": "  Laptop ", "cantidad": 1, "precio": 1000.0},
            {"producto": "Laptop", "cantidad": 1, "precio": 1000.0},   # duplicada
            {"producto": "Mouse", "cantidad": 2, "precio": 25.0},
            {"producto": "Cable", "cantidad": -1, "precio": 10.0},     # invalida
            {"producto": "Teclado", "cantidad": "abc", "precio": 50.0}, # no numerica
        ])

        with tempfile.TemporaryDirectory() as tmpdir:
            ruta = os.path.join(tmpdir, "salida_demo.xlsx")
            resumen = generar_reporte_excel(df, ruta)

            self.assertTrue(os.path.exists(ruta))
            self.assertEqual(resumen["filas_originales"], 5)
            self.assertEqual(resumen["filas_limpias"], 2)
            self.assertEqual(resumen["filas_descartadas"], 3)
            self.assertEqual(resumen["total_ventas"], 1050.0)

            wb = openpyxl.load_workbook(ruta)
            self.assertEqual(wb.sheetnames, ["Resumen", "Datos_Limpios", "Descartados"])
            wb.close()

    def test_falla_si_faltan_columnas_requeridas(self):
        df = pd.DataFrame([{"producto": "Mouse", "cantidad": 2}])
        with self.assertRaises(ValueError):
            generar_reporte_excel(df, "no_debe_crearse.xlsx")


if __name__ == "__main__":
    unittest.main()
