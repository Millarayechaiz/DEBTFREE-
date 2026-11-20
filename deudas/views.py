import base64
import io

import matplotlib
from django.http import HttpResponse

matplotlib.use("Agg")  # sin ventana: el gráfico se entrega como imagen
import matplotlib.pyplot as plt

from django.db.models import Sum
from django.shortcuts import render

import datos
from graficos import grafico_comparacion, grafico_por_deuda
from modelo import comparar, solo_minimo

from .models import Deuda, Gasto, Ingreso


def _a_base64(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=110)
    plt.close(fig)
    return base64.b64encode(buf.getvalue()).decode()


def _pesos(n):
    return f"${n:,.0f}".replace(",", ".")


def _cargar_datos():
    """Lee deudas, ingresos y gastos de la base. Si no hay deudas, usa el caso ficticio."""
    deudas = list(Deuda.objects.order_by("id"))
    if not deudas:
        return {
            "origen": "ejemplo",
            "nombres": datos.NOMBRES, "saldos": datos.SALDOS,
            "tasas": datos.TASAS, "minimos": datos.MINIMOS, "cuotas": datos.MINIMOS,
            "ingresos": None, "gastos": None, "disponible": datos.PRESUPUESTO,
        }
    ingresos = Ingreso.objects.aggregate(t=Sum("monto"))["t"] or 0
    gastos = Gasto.objects.aggregate(t=Sum("monto"))["t"] or 0
    return {
        "origen": "base",
        "nombres": [d.nombre for d in deudas],
        "saldos": [d.saldo for d in deudas],
        "tasas": [d.tasa for d in deudas],           # fracción: 3,4 % -> 0.034
        "minimos": [d.pago_minimo for d in deudas],
        "cuotas": [d.cuota_efectiva for d in deudas],  # cuota pactada (o el mínimo si no se indicó)
        "ingresos": ingresos, "gastos": gastos,
        "disponible": ingresos - gastos,             # dinero para deudas (incluye mínimos)
    }


def inicio(request):
    d = _cargar_datos()
    minimo_total = sum(d["minimos"])

    try:
        presupuesto = int(request.GET.get("presupuesto", d["disponible"]))
    except ValueError:
        presupuesto = d["disponible"]

    # El modelo necesita al menos los pagos mínimos para avanzar
    no_alcanza = presupuesto < minimo_total


    nieve, avalancha = comparar(d["saldos"], d["tasas"], d["minimos"], presupuesto)
    solo = solo_minimo(d["saldos"], d["tasas"], d["minimos"])

    filas = [
        {"nombre": n, "saldo": _pesos(s), "tasa": f"{t * 100:.2f}".replace(".", ","),
         "minimo": _pesos(m), "cuota": _pesos(c)}
        for n, s, t, m, c in zip(d["nombres"], d["saldos"], d["tasas"], d["minimos"], d["cuotas"])
    ]
    interes_n, interes_a = nieve["interes_total"], avalancha["interes_total"]
    if interes_a < interes_n:
        gana = "avalancha"
    elif interes_n < interes_a:
        gana = "nieve"
    else:
        gana = "empate"

    # Comparación del pago mínimo contra la mejor estrategia
    mejor = nieve if nieve["interes_total"] <= avalancha["interes_total"] else avalancha
    if solo["meses"] is None:
        minimo_info = {"termina": False}
    else:
        minimo_info = {
            "termina": True,
            "meses": solo["meses"],
            "interes": _pesos(solo["interes_total"]),
            "meses_extra": solo["meses"] - (mejor["meses"] or 0),
            "interes_extra": _pesos(solo["interes_total"] - mejor["interes_total"]),
        }

    contexto = {
        "origen": d["origen"],
        "gana": gana,
        "deuda_total": _pesos(sum(d["saldos"])),
        "presupuesto_fmt": _pesos(presupuesto),
        "cantidad_deudas": len(d["saldos"]),
        "ingresos": _pesos(d["ingresos"]) if d["ingresos"] is not None else None,
        "gastos": _pesos(d["gastos"]) if d["gastos"] is not None else None,
        "presupuesto": presupuesto,
        "minimo_total": minimo_total,
        "minimo_fmt": _pesos(minimo_total),
        "no_alcanza": no_alcanza,
        "deudas": filas,
        "nieve": {"meses": nieve["meses"], "interes": _pesos(nieve["interes_total"])},
        "avalancha": {"meses": avalancha["meses"], "interes": _pesos(avalancha["interes_total"])},
        "ahorro": _pesos(nieve["interes_total"] - avalancha["interes_total"]),
        "solo_minimo": minimo_info,
        "cuotas_fmt": _pesos(sum(d["cuotas"])),
        "g_comparacion": _a_base64(grafico_comparacion(nieve, avalancha, solo)),
        "g_nieve": _a_base64(grafico_por_deuda(nieve, d["nombres"], "Bola de nieve: saldo de cada deuda")),
        "g_avalancha": _a_base64(grafico_por_deuda(avalancha, d["nombres"], "Avalancha: saldo de cada deuda")),
    }
    return render(request, "deudas/inicio.html", contexto)


def pendiente(request, pk=None):
    return HttpResponse("Esta pantalla está en construcción.")