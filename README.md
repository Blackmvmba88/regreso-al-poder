# Regreso al Poder

**Prepara el respaldo de tus cuentas y encuentra el camino oficial para volver a entrar.**

Regreso al Poder es un proyecto de Iyari Cancino Gomez. Nació de un caso real de acceso parcial a GitHub. Una sesión de terminal ayudó a identificar la cuenta y un código encontrado en un respaldo permitió que GitHub verificara a su titular. El caso se resolvió manualmente con asistencia. Esta versión del repositorio documenta el proyecto y ofrece un Doctor local para comprobar la disponibilidad de un respaldo.

## Cómo funcionará

1. **Preparación.** Con la cuenta todavía accesible, el titular configura sus métodos de recuperación y guarda los códigos en un gestor de contraseñas o respaldo cifrado bajo su control.
2. **Diagnóstico.** Si pierde acceso, el servicio identifica qué sigue disponible con autorización para esa cuenta. Por ejemplo, un correo asociado, un dispositivo reconocido o un respaldo.
3. **Recuperación.** El servicio sigue las opciones oficiales de la plataforma. La plataforma verifica las pruebas y el titular realiza las acciones que cambian sus credenciales.
4. **Cierre.** El caso se da por resuelto al comprobar el inicio de sesión en la cuenta correcta. El historial guarda el resultado y las acciones pendientes.

**Rescate Digital** es la propuesta comercial. El diagnóstico inicial sería gratuito y el precio del rescate se mostraría antes de avanzar. El cobro se vincularía a un inicio de sesión verificado. La oferta todavía está en diseño.

## Doctor local

Requiere Python 3.10 o posterior. Indica la carpeta del respaldo y, si quieres, la ruta relativa de un archivo que esperas encontrar.

```sh
python3 doctor.py /ruta/al/respaldo
python3 doctor.py /ruta/al/respaldo cuentas/respaldo.txt --json
```

El Doctor consulta metadatos del sistema de archivos y devuelve estados de disponibilidad. Si falta la carpeta, comprueba la conexión o la ruta del disco. Si falta el archivo, comprueba su ubicación dentro de la carpeta. El código de salida es `0` cuando la comprobación pasa, `1` si el respaldo o archivo está ausente o no se puede comprobar, y `2` para argumentos inválidos. Una comprobación satisfactoria confirma presencia, y la validez de los códigos queda a cargo de la plataforma.

## Estado y derechos

Consulta el [roadmap](ROADMAP.md) para conocer los próximos pasos y el [aviso de derechos](COPYRIGHT.md) para las condiciones del proyecto.
