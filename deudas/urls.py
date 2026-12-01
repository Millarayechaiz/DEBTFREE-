from django.urls import path

from . import registro, views, views_deudas, views_ingresos

urlpatterns = [

    path("", views.inicio, name="inicio"),


    path("lista/", registro.Presupuesto.as_view(), name="lista"),


    path("deudas/", registro.DeudaLista.as_view(), name="deuda_lista"),
    path("deudas/nueva/", views_deudas.DeudaCrear.as_view(), name="deuda_nueva"),
    path("deudas/<int:pk>/editar/", views_deudas.DeudaEditar.as_view(), name="deuda_editar"),
    path("deudas/<int:pk>/eliminar/", registro.DeudaEliminar.as_view(), name="deuda_eliminar"),

    path("ingresos/nuevo/", views_ingresos.IngresoCrear.as_view(), name="ingreso_nuevo"),
    path("ingresos/<int:pk>/editar/", views_ingresos.IngresoEditar.as_view(), name="ingreso_editar"),
    path("ingresos/<int:pk>/eliminar/", registro.IngresoEliminar.as_view(), name="ingreso_eliminar"),

    path("gastos/nuevo/", views.pendiente, name="gasto_nuevo"),
    path("gastos/<int:pk>/editar/", views.pendiente, name="gasto_editar"),
    path("gastos/<int:pk>/eliminar/", registro.GastoEliminar.as_view(), name="gasto_eliminar"),
]