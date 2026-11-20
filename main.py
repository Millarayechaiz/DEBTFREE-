import matplotlib.pyplot as plt

from datos import NOMBRES, SALDOS, TASAS, MINIMOS, PRESUPUESTO
from graficos import grafico_comparacion, grafico_por_deuda
from modelo import comparar

nieve, avalancha = comparar(SALDOS, TASAS, MINIMOS, PRESUPUESTO)

print("Bola de nieve:", nieve["meses"], "meses | interés total", nieve["interes_total"])
print("Avalancha:    ", avalancha["meses"], "meses | interés total", avalancha["interes_total"])
print("Ahorro de la avalancha:", nieve["interes_total"] - avalancha["interes_total"])
print("Total de pagos por mes (bola de nieve):", nieve["pagos"].sum(axis=0))

grafico_comparacion(nieve, avalancha, guardar="comparacion.png")
grafico_por_deuda(nieve, NOMBRES, "Bola de nieve: saldo de cada deuda", guardar="bola_de_nieve.png")
grafico_por_deuda(avalancha, NOMBRES, "Avalancha: saldo de cada deuda", guardar="avalancha.png")
plt.show()
