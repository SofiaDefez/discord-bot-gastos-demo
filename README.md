# Bot de Discord para Registro de Gastos

Automatización en Python que registra gastos desde Discord mediante comandos slash (`/gasto`), valida el monto y guarda cada movimiento en una hoja de cálculo de Google Sheets.

## Funcionalidades
- Comando `/gasto` con **monto** (admite coma o punto decimal), **categoría** (`Súper`, `Vehículos`, `Comida`, `Varios`) y **descripción**.
- Registro automático de fecha (`dd/mm/yyyy`) y usuario.
- Guardado directo en Google Sheets mediante cuenta de servicio (`gspread`).
- Comando `sync` para sincronizar los comandos slash.

## Archivos del repositorio
- `main.py`: Código principal del bot, conexión a Google Sheets y comandos.
- `requirements.txt`: Dependencias de Python del proyecto.
- `.env.example`: Plantilla de variables de entorno necesarias.
- `.gitignore`: Exclusión de archivos sensibles (`.env`, `creds.json`) y temporales de Python.

## Configuración de Google Sheets y credenciales
1. Habilitá las APIs de **Google Sheets** y **Google Drive** en Google Cloud y creá una cuenta de servicio.
2. Descargá el archivo JSON de credenciales (por ejemplo, `creds.json`) y compartí la planilla de Google Sheets como **Editor** con el `client_email` de esa cuenta.
3. Creá el archivo `.env` a partir de `.env.example` y completá:
   - `DISCORD_TOKEN`: Token del bot en Discord.
   - `GOOGLE_SHEET_NAME`: Nombre exacto de la planilla.
   - `CREDENTIALS_FILE`: Nombre o ruta del JSON de credenciales (por ejemplo, `creds.json`).

## Instalación y despliegue en servidor
Para correr el bot de forma continua en un servidor remoto (por ejemplo, una VM Ubuntu):

1. Conectate al servidor por SSH, cloná el repositorio y entrá a la carpeta:
   ```bash
   git clone [https://github.com/SofiaDefez/discord-bot-gastos-demo.git](https://github.com/SofiaDefez/discord-bot-gastos-demo.git)
   cd discord-bot-gastos-demo
