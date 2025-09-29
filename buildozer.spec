[app]
# Nombre de tu app
title = Stream Notify

# Nombre del paquete (único, tipo dominio invertido)
package.name = streamnotify
package.domain = org.tuusuario

# Fuente principal (nuestro archivo de UI con Kivy)
source.dir = .
source.include_exts = py,png,jpg,kv,atlas

# Archivo de inicio
main.py = app/main_app.py

# Icono de la app (puedes cambiarlo después)
icon.filename = %(source.dir)s/icon.png

# Versión de la app
version = 0.1

# Orientación de pantalla
orientation = portrait

# Permisos Android (ej. notificaciones, Internet si luego usamos Telegram)
android.permissions = INTERNET

# Módulos requeridos
requirements = python3,kivy,kivymd,plyer,schedule

# Usar Python for Android para compilar
osx.python_version = 3
osx.kivy_version = 2.1.0

# Formato de salida (APK debug)
package.format = apk

[buildozer]
log_level = 2
warn_on_root = 1
