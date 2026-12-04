"""Ejecutar con Python: python registrar_usuarios.py """
import json
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

BASE = 'http://127.0.0.1:8000'
RUTAS = {'administrador': '/admin/', 'maestro': '/maestros/', 'alumno': '/alumnos/'}

## usuarios = json.loads(Path(__file__).with_name('usuarios_prueba.json').read_text(encoding='utf-8'))
usuarios = json.loads(Path(__file__).with_name('usuarios_prueba_2.json').read_text(encoding='utf-8'))

for usuario in usuarios:
    req = Request(BASE + RUTAS[usuario['rol']], data=json.dumps(usuario).encode('utf-8'), headers={'Content-Type':'application/json'}, method='POST')
    try:
        with urlopen(req, timeout=15) as respuesta:
            print(respuesta.status, usuario['email'], respuesta.read().decode())
    except HTTPError as error:
        print(error.code, usuario['email'], error.read().decode())
    except URLError as error:
        print('No se pudo conectar:', error)
        break
