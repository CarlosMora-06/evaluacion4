"""
URL configuration for u2_proyecto1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from login_app.views import *
from alumnos_app.views import crear_Alumno,modificar_Alumno,borrar_Alumno,listar_Alumnos,listar_Alumno,crear_AsignaturaSemestre,modificar_AsignaturaSemestre,borrar_AsignaturaSemestre,listar_AsignaturaSemestres,listar_AsignaturaSemestre

urlpatterns = [
    path('login',login),
    path('logout',logout),

    path('admin/', admin.site.urls),
    path('alumno/agregar', crear_Alumno),
    path('alumno', listar_Alumnos),
    path('alumno/<int:id>', listar_Alumno),
    path('alumno/eliminar/<int:id>', borrar_Alumno),
    path('alumno/modificar/<int:id>', modificar_Alumno),

    path('admin/', admin.site.urls),
    path('asignatura_semestre/agregar', crear_AsignaturaSemestre),
    path('asignatura_semestres', listar_AsignaturaSemestres),
    path('asignatura_semestre/<int:id>', listar_AsignaturaSemestre),
    path('asignatura_semestre/eliminar/<int:id>', borrar_AsignaturaSemestre),
    path('asignatura_semestre/modificar/<int:id>', modificar_AsignaturaSemestre)


]