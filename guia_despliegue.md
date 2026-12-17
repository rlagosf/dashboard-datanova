# Preparación de despliegue — no requiere pago
La actividad **NO exige** publicación efectiva, URL pública, tarjeta de crédito ni cuenta PaaS.
## Ejecución local
1. Instala las dependencias: `python -m pip install -r requirements.txt`.
2. Copia al proyecto el CSV, el archivo `modelo_datanova.joblib` y `integracion_modelo.py`.
3. Ejecuta `python -m streamlit run app.py` desde la carpeta del dashboard.
4. Comprueba filtros, predicciones y errores en `http://localhost:8501`.
## Heroku: configuración ilustrativa
Crea `Procfile` con:
```
web: streamlit run app.py --server.address=0.0.0.0 --server.port=$PORT --server.headless=true
```
Incluye `requirements.txt`, `app.py` y el modelo confiable. Revisa límites, costos, versión Python y comportamiento de conexiones interactivas antes de cualquier despliegue real.
## Google App Engine estándar: configuración ilustrativa
Un posible `app.yaml` es:
```yaml
runtime: python314
entrypoint: streamlit run app.py --server.address=0.0.0.0 --server.port=$PORT --server.headless=true
```
La compatibilidad de Streamlit, del runtime, de conexiones WebSocket y del comportamiento del servicio debe validarse en el entorno elegido. La plataforma puede requerir facturación.
## Plan de verificación posterior
Comprobar acceso, coherencia de filtros, dos casos predictivos de referencia, errores en logs, permisos, ausencia de credenciales en código, rendimiento y comportamiento ante selección vacía.
## Seguridad
Nunca subir contraseñas ni tokens; cargar únicamente el artefacto joblib confiable entregado con el Taller; no aceptar modelos serializados de usuarios.
