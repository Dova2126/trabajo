from django.contrib import admin
from.models import Biblioteca,Nacionalidad as nacion , Lector as lector, Autor as autor, Comuna as cat, Libro as texto , Prestamo as prest

admin.site.register(Biblioteca)
admin.site.register(nacion)
admin.site.register(lector)
admin.site.register(autor)
admin.site.register(cat)
admin.site.register(texto)
admin.site.register(prest)