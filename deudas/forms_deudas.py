"""Formulario de deudas: los mismos campos del administrador, con validaciones propias."""
from django import forms

from .models import Deuda


class DeudaForm(forms.ModelForm):
    class Meta:
        model = Deuda
        fields = [
            "nombre", "saldo", "tasa_mensual_pct",
            "pago_minimo", "cuota_pactada",
            "cuotas_restantes", "dia_vencimiento",
        ]
        widgets = {
            "tasa_mensual_pct": forms.NumberInput(attrs={"step": "0.01", "min": "0", "max": "20"}),
            "dia_vencimiento": forms.NumberInput(attrs={"min": "1", "max": "31"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Estilo Bootstrap para todos los campos
        for campo in self.fields.values():
            campo.widget.attrs["class"] = "form-control"

    def clean(self):
        datos = super().clean()
        saldo = datos.get("saldo")
        minimo = datos.get("pago_minimo")
        cuota = datos.get("cuota_pactada")

        if saldo is not None and saldo <= 0:
            self.add_error("saldo", "El monto adeudado debe ser mayor que 0.")
        if saldo is not None and minimo is not None and minimo > saldo:
            self.add_error("pago_minimo", "El pago mínimo no puede ser mayor que el monto adeudado.")
        if cuota is not None and minimo is not None and cuota < minimo:
            self.add_error("cuota_pactada", "La cuota pactada no puede ser menor que el pago mínimo.")
        if cuota is not None and saldo is not None and cuota > saldo:
            self.add_error("cuota_pactada", "La cuota pactada no puede ser mayor que el monto adeudado.")
        return datos