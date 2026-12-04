"""
Ejecutar desde la raíz del backend:

python manage.py shell -c "exec(open('actualizar_id1.py', encoding='utf-8').read())"
"""

from sistema_escolar_backend.models import Administradores, Maestros, Alumnos
from django.db import transaction

PASSWORD = 'Password123'

# False para simular, True para aplicar los cambios.
# Cambiar a True únicamente después de revisar la simulación.
APLICAR = True

MODELOS = {
    'administrador': Administradores,
    'maestro': Maestros,
    'alumno': Alumnos
}

total = 0

print('=' * 60)
print('MODO: APLICACIÓN' if APLICAR else 'MODO: SIMULACIÓN')
print('=' * 60)

with transaction.atomic():

    for rol, modelo in MODELOS.items():

        cantidad = 0
        perfiles = modelo.objects.filter(id=1)

        for perfil in perfiles:

            usuario = perfil.user

            print(f'Rol: {rol}')
            print(f'ID del perfil: {perfil.id}')
            print(f'ID del usuario: {usuario.id}')
            print(f'Nombre: {usuario.get_full_name()}')
            print(f'Correo: {usuario.email or usuario.username}')
            print(f'Nueva contraseña: {PASSWORD}')

            if APLICAR:
                usuario.set_password(PASSWORD)
                usuario.save(update_fields=['password'])

            cantidad += 1
            total += 1

        if cantidad == 0:
            print(f'No existe {rol} con ID = 1')

        print(f'{rol}: {cantidad} cuenta(s) '
              f'{"actualizadas" if APLICAR else "seleccionadas"}')

        print('-' * 60)

print(f'Total de cuentas: {total}')

print(
    'Cambios guardados correctamente.'
    if APLICAR
    else 'Simulación: no se modificó ninguna cuenta.'
)
