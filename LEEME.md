# Material complementario — Taller Sumativo 3 DataNova
Este paquete es **autónomo**. Contiene datos sintéticos, modelo ya entrenado, pruebas y guías. No depende de entregas posteriores del docente.
## Inicio rápido
1. Instala Python compatible con las dependencias del paquete.
2. Desde esta carpeta ejecuta `python -m pip install -r requirements.txt`.
3. Comprueba el modelo con `python integracion_modelo.py`.
4. Crea tu propio `app.py` en Streamlit. No se entrega la aplicación terminada.
5. Carga `datanova_ventas.csv`, genera indicadores y gráficos, implementa filtros y usa `cargar_modelo()` / `estimar()` para inferencia.
6. Registra tus pruebas con `plantilla_pruebas.csv` y prepara el plan con `guia_despliegue.md`.
## Datos y modelo
- 144 registros sintéticos, semanas 1–24, tres productos y dos canales.
- Entrenamiento: semanas 1–18; prueba: semanas 19–24.
- Objetivo: `unidades_semana_siguiente` (estimación sintética, NO ingresos).
- MAE de prueba en esta generación: 4.327 unidades.
- `casos_prueba_modelo.csv` contiene cinco predicciones de referencia con tres decimales. Tolerancia de comparación: 0,01.
- **Seguridad:** `joblib` utiliza serialización potencialmente ejecutable. Carga solo el archivo confiable de este paquete.
## Integridad
Los datos son inventados y no representan ventas reales. No se requiere pago ni acceso a Heroku/App Engine.
