# Proyecto Minería de Datos

**Predicción de Insatisfacción del Cliente — Olist (Grupo C)**

Minería de Datos y Aprendizaje Automático — UNLP
Integrantes: Vivas Escobar, Cinthia · Bailon Trujillo, Carolina

## Objetivo
Clasificación binaria: predecir si un cliente quedará insatisfecho (review_score 1–3).

## Datos
Fuente: [Olist Brazilian E-Commerce Public Dataset (Kaggle)](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

Archivos utilizados (carpeta `data/`):

| Archivo | Contenido |
|---|---|
| `olist_orders_dataset.csv` | Pedidos: estado y fechas de compra, aprobación y entrega |
| `olist_order_items_dataset.csv` | Ítems de cada pedido: producto, vendedor, precio y flete |
| `olist_order_payments_dataset.csv` | Pagos: medio de pago, cuotas y monto |
| `olist_order_reviews_dataset.csv` | Reseñas: puntuación 1–5 (origen de la variable objetivo) |
| `olist_customers_dataset.csv` | Clientes: ciudad y estado |
| `olist_products_dataset.csv` | Productos: categoría, dimensiones, peso y fotos |
| `olist_sellers_dataset.csv` | Vendedores: ciudad y estado (para comparar ubicación cliente-vendedor) |

Descartados: `olist_geolocation_dataset.csv` y `product_category_name_translation.csv`.

## Estructura
- `data/` — CSV originales · `data/procesado/` — salidas de los notebooks 01 y 03 (no se suben; se generan al ejecutarlos)
- `notebooks/` — 01 carga y preparación → 02 EDA → 03 preprocesamiento → 04 balance de clases → 05 modelado
- `src/` — funciones reutilizables (carga, diccionarios de traducción, listas de variables, gráficos)
- `informe/figuras/` — figuras que generan los notebooks
- `informe/figuras/presentacion/` — gráficos de la presentación, hechos con los resultados de los notebooks
- `docs/` — propuesta y enunciado del TP

## Resultados principales
- Vista minable de 95.603 pedidos entregados con reseña; 21 % de clientes insatisfechos.
- El atraso es el factor más fuerte: 73,5 % de insatisfechos si el pedido llega tarde contra 17,3 % si llega a tiempo. Los pedidos con varios vendedores, productos o ítems también tienen más insatisfacción.
- División temporal: entrenamiento hasta mayo de 2018 y prueba de junio a agosto de 2018. Desbalance tratado con ponderación de clases (`class_weight`), elegida entre once técnicas.
- Ocho técnicas y 42 configuraciones con validación cruzada K-fold estratificada (mejor AUC-ROC 0,720, Random Forest).
- En la prueba: AUC-ROC 0,67 (azar 0,5) y AUC-PR 0,35 (azar 0,166). Stacking, AdaBoost, Random Forest y Regresión Logística empatan (sus intervalos de confianza por bootstrapping se superponen); recomendamos la Regresión Logística por simple y explicable.
- El rendimiento baja respecto de la validación porque en el período de prueba hubo la mitad de entregas tardías (7,4 % → 3,6 %).

## Cómo ejecutar
Requiere Python 3.13.
```bash
python -m venv .venv
# Windows (PowerShell):  .venv\Scripts\Activate.ps1
# Windows (Git Bash):    source .venv/Scripts/activate
# Linux / macOS:         source .venv/bin/activate
pip install -r requirements.txt
```
Correr los notebooks de `notebooks/` en orden (01 → 05). La validación cruzada del notebook 05 tarda alrededor de dos horas.
