"""Gráficos del modelo con matplotlib."""

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# Formato chileno: 100.000 en vez de 100,000
pesos = FuncFormatter(lambda x, _: f"${x:,.0f}".replace(",", "."))


def grafico_comparacion(nieve, avalancha, solo_minimo=None, guardar=None):
    """Saldo total mes a mes para cada estrategia (y, si se entrega, para el pago mínimo)."""
    fig, ax = plt.subplots(figsize=(8, 5))
    for res, nombre, estilo in (
        (nieve, "Bola de nieve", "o-"),
        (avalancha, "Avalancha", "s--"),
    ):
        ax.plot(
            res["historia"].sum(axis=1),
            estilo,
            label=f"{nombre} (interés ${res['interes_total']:,})".replace(",", "."),
        )
    if solo_minimo is not None:
        etiqueta = "Solo el mínimo"
        if solo_minimo["meses"] is None:
            etiqueta += " (no termina)"
        else:
            etiqueta += f" (interés ${solo_minimo['interes_total']:,})".replace(",", ".")
        ax.plot(solo_minimo["historia"].sum(axis=1), ":", color="#dc2626", linewidth=2, label=etiqueta)
        ax.set_title("Saldo total de las deudas según cómo pagues")
        ax.set_xlabel("Mes")
        ax.set_ylabel("Saldo total")
        ax.yaxis.set_major_formatter(pesos)
        ax.grid(True, alpha=0.3)
        ax.legend()
        fig.tight_layout()
        if guardar:
            fig.savefig(guardar, dpi=150)
        return fig


def grafico_por_deuda(resultado, nombres, titulo, guardar=None):
    """Saldo de cada deuda mes a mes."""
    fig, ax = plt.subplots(figsize=(8, 5))
    H = resultado["historia"]
    for i, nombre in enumerate(nombres):
        ax.plot(H[:, i], marker="o", label=f" {nombre}")
    ax.set_title(titulo)
    ax.set_xlabel("Mes")
    ax.set_ylabel("Saldo")
    ax.yaxis.set_major_formatter(pesos)
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    if guardar:
        fig.savefig(guardar, dpi=150)
    return fig


def grafico_distribucion(ingresos, gastos_por_categoria, cuotas):
    """Dona: en qué se va el ingreso mensual (gastos por categoría, cuotas pactadas y lo que sobra).

    Si gastos + cuotas superan el ingreso, no queda porción libre y el centro avisa cuánto te pasas.
    """
    etiquetas = [n for n, v in gastos_por_categoria if v > 0]
    valores = [v for _, v in gastos_por_categoria if v > 0]
    colores = ["#1f3a8a", "#2563eb", "#3b82f6", "#60a5fa", "#93c5fd", "#bfdbfe", "#cbd5e1"]
    colores = colores[:len(valores)]
    if cuotas > 0:
        etiquetas.append("Cuotas pactadas"); valores.append(cuotas); colores.append("#dc2626")
    libre = ingresos - sum(valores)
    if libre > 0:
        etiquetas.append("Te queda libre"); valores.append(libre); colores.append("#16a34a")
    fig, ax = plt.subplots(figsize=(7, 5))
    if not valores:
        ax.text(0.5, 0.5, "Sin datos", ha="center", va="center"); ax.axis("off")
        return fig
    ax.pie(valores, colors=colores, startangle=90, counterclock=False,
           wedgeprops=dict(width=0.38, edgecolor="white"),
           autopct=lambda p: f"{p:.0f}%" if p >= 4 else "", pctdistance=0.81,
           textprops=dict(color="white", fontsize=9))
    nombres = [f"{e}: " + f"${v:,.0f}".replace(",", ".") for e, v in zip(etiquetas, valores)]
    if libre < 0:
        exceso = f"${-libre:,.0f}".replace(",", ".")
        ax.text(0, 0.06, "Te pasas por", ha="center", va="center", fontsize=10, color="#b91c1c")
        ax.text(0, -0.1, exceso, ha="center", va="center", fontsize=15, fontweight="bold", color="#b91c1c")
        nombres.append(f"Te pasas del ingreso por: {exceso}")
        ax.plot([], [], " ")
        handles = ax.patches[:len(valores)] + [plt.Rectangle((0, 0), 1, 1, color="#b91c1c", alpha=0.0)]
        ax.legend(handles, nombres, loc="center left", bbox_to_anchor=(1, 0.5), frameon=False, fontsize=9)
    else:
        ax.legend(nombres, loc="center left", bbox_to_anchor=(1, 0.5), frameon=False, fontsize=9)
    ax.set_title("¿En qué se va tu ingreso mensual?")
    fig.tight_layout()
    return fig


def grafico_ingresos_gastos(ing_fijos, ing_var, gas_fijos, gas_var):
    """Barras apiladas: ingresos vs gastos, separados en fijos y variables."""
    fig, ax = plt.subplots(figsize=(6, 5))
    x = [0, 1]
    ax.bar(x, [ing_fijos, gas_fijos], color="#1f3a8a", label="Fijos", width=0.5)
    ax.bar(x, [ing_var, gas_var], bottom=[ing_fijos, gas_fijos], color="#60a5fa", label="Variables", width=0.5)
    ax.set_xticks(x); ax.set_xticklabels(["Ingresos", "Gastos"])
    ax.yaxis.set_major_formatter(pesos)
    ax.set_title("Ingresos y gastos del mes")
    ax.legend(frameon=False)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    return fig