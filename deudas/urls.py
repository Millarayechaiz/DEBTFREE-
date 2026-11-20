from django.urls import path

from . import registro, views, views_deudas

urlpatterns = [
    # --- Proyección  ---
    path("", views.inicio, name="inicio"),

    # --- Lista de ingresos y gastos ---
    path("lista/", registro.Presupuesto.as_view(), name="lista"),

    # --- Deudas ---
    path("deudas/", registro.DeudaLista.as_view(), name="deuda_lista"),
    path("deudas/nueva/", views_deudas.DeudaCrear.as_view(), name="deuda_nueva"),
    path("deudas/<int:pk>/editar/", views_deudas.DeudaEditar.as_view(), name="deuda_editar"),
    path("deudas/<int:pk>/eliminar/", registro.DeudaEliminar.as_view(), name="deuda_eliminar"),

    # --- Ingresos (Millaray) ---
    path("ingresos/nuevo/", views.pendiente, name="ingreso_nuevo"),
    path("ingresos/<int:pk>/editar/", views.pendiente, name="ingreso_editar"),
    path("ingresos/<int:pk>/eliminar/", registro.IngresoEliminar.as_view(), name="ingreso_eliminar"),

    # --- Gastos (Vicente) ---
    path("gastos/nuevo/", views.pendiente, name="gasto_nuevo"),
    path("gastos/<int:pk>/editar/", views.pendiente, name="gasto_editar"),
    path("gastos/<int:pk>/eliminar/", registro.GastoEliminar.as_view(), name="gasto_eliminar"),
]