"""Vistas para agregar y editar deudas."""
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView

from .forms_deudas import DeudaForm
from .models import Deuda
from .registro import _Formulario


class DeudaCrear(_Formulario, CreateView):
    model = Deuda
    form_class = DeudaForm
    success_url = reverse_lazy("deuda_lista")
    titulo = "Agregar deuda"
    mensaje = "Deuda agregada."


class DeudaEditar(_Formulario, UpdateView):
    model = Deuda
    form_class = DeudaForm
    success_url = reverse_lazy("deuda_lista")
    titulo = "Editar deuda"
    mensaje = "Deuda actualizada."