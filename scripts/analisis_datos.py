import pandas as pd
import matplotlib.pyplot as plt

print("Ejecutando script técnico de análisis...")
df = pd.read_csv('datos/dataset.csv')
df['sales_date'] = pd.to_datetime(df['sales_date'])

# Procesar métricas empresariales
ventas_totales = df['sales_amount'].sum()
promedio_ventas = df['sales_amount'].mean()

# Guardar informe escrito
with open('resultados/indicadores.txt', 'w') as f:
    f.write("--- REPORTE DE RENDIMIENTO EMPRESARIAL ---\n")
    f.write(f"Ventas Totales Históricas: ${ventas_totales:,.2f}\n")
    f.write(f"Monto Promedio por Transacción: ${promedio_ventas:,.2f}\n")

# Guardar Gráfico
plt.figure(figsize=(9, 4))
plt.plot(df['sales_date'], df['sales_amount'], marker='s', color='purple', linestyle='--')
plt.title('Evolución Temporal de Ventas Comerciales')
plt.xlabel('Fecha de Venta')
plt.ylabel('Monto ($)')
plt.grid(True)
plt.savefig('resultados/gráfico_resultados.png')
plt.close()
print("Procesamiento completado.")
