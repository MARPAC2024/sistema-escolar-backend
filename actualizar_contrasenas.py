"""Ejecutar desde la raíz del backend: python manage.py shell -c "exec(open('actualizar_contrasenas.py', encoding='utf-8').read())" """
from django.contrib.auth.models import User
from django.db import transaction
from django.db.models import Count

CLAVES = {'administrador': 'Admin2026*', 'maestro': 'Maestro2026*', 'alumno': 'Alumno2026*'}
# Cambiar a True únicamente después de revisar la simulación.
APLICAR = True   # False para simular, True para aplicar los cambios.
with transaction.atomic():
    for rol, clave in CLAVES.items():
        usuarios = (User.objects.annotate(total_grupos=Count('groups'))
                    .filter(total_grupos=1, groups__name=rol, is_superuser=False, is_staff=False).distinct())
        cantidad = 0
        for usuario in usuarios:
            print(f'{rol}: {usuario.email or usuario.username}')
            if APLICAR:
                usuario.set_password(clave)
                usuario.save(update_fields=['password'])
            cantidad += 1
        print(f'{rol}: {cantidad} cuentas {"actualizadas" if APLICAR else "seleccionadas"}')
print('Cambios guardados.' if APLICAR else 'Simulación: no se modificó ninguna cuenta.')
