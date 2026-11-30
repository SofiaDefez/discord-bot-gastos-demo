import discord
from discord import app_commands
from discord.ext import commands
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
# --- 1. CONFIGURACIÓN (Tus datos van acá) ---
import os
from dotenv import load_dotenv
# Cargamos el archivo .env
load_dotenv()
# Traemos los datos
TOKEN_DISCORD = os.getenv('DISCORD_TOKEN')
NOMBRE_EXCEL = os.getenv('GOOGLE_SHEET_NAME')
JSON_CREDS = os.getenv('CREDENTIALS_FILE')
# --- TEST DE SEGURIDAD ---
print("--- Verificación de Credenciales ---")
print(f"1. Token Discord: {'✅ Cargado' if TOKEN_DISCORD else '❌ NO ENCONTRADO'}")
print(f"2. Nombre Excel: {'✅ Cargado' if NOMBRE_EXCEL else '❌ NO ENCONTRADO'}")
print(f"3. Archivo JSON: {'✅ Cargado' if JSON_CREDS else '❌ NO ENCONTRADO'}")
print("-------------------------------------")
# --- 2. CONEXIÓN A GOOGLE SHEETS ---
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name(JSON_CREDS, scope)
client = gspread.authorize(creds)
sheet = client.open(NOMBRE_EXCEL).sheet1
# --- 3. CONEXIÓN A DISCORD ---
intents = discord.Intents.default()
intents.message_content = True  # Vital para leer el comando
bot = commands.Bot(command_prefix='!', intents=intents)
@bot.event
async def on_ready():
    print(f'✅ Bot conectado como: {bot.user.name}')
    print('------')
# --- 4. EL COMANDO DE GASTOS (Actualizado con puntos) ---
# Reemplaza tu comando anterior por este:
@bot.tree.command(name="gasto", description="Registrar un nuevo gasto en el Sheets")
@app_commands.describe(
    monto="Monto del gasto (podés usar comas)",
    categoria="Elegí la categoría correspondiente",
    descripcion="¿En qué consistió el gasto?"
)
@app_commands.choices(categoria=[
    app_commands.Choice(name="🛒 Súper", value="Super"),
    app_commands.Choice(name="🚗 Vehículos", value="Vehiculos"),
    app_commands.Choice(name="🍕 Comida", value="Comida"),
    app_commands.Choice(name="📦 Varios", value="Varios"),
])
async def gasto(interaction: discord.Interaction, monto: str, categoria: app_commands.Choice[str], descripcion: str):
    try:
        # Procesamiento de los datos recibidos
        monto_final = float(monto.replace(',', '.'))
        fecha = datetime.now().strftime("%d/%m/%Y")
        usuario = interaction.user.display_name
        cat_nombre = categoria.value
        # Escritura en Sheets
        sheet.append_row([fecha, usuario, monto_final, cat_nombre, descripcion])
        await interaction.response.send_message(f"✅ **Anotado:** ${monto_final:.2f} en **{cat_nombre}**.")
    except ValueError:
        await interaction.response.send_message(f"❌ '{monto}' no es un número válido.", ephemeral=True)
@bot.command()
async def sync(ctx):
    # 1. Limpiamos cualquier comando viejo
    bot.tree.clear_commands(guild=ctx.guild)
    
    # 2. Copiamos los comandos globales a este servidor específico
    bot.tree.copy_global_to(guild=ctx.guild)
    
    # 3. Sincronizamos
    await bot.tree.sync(guild=ctx.guild)
    
    await ctx.send("⚡ ¡Sincronización local forzada! Si no aparece, reiniciá tu Discord con Ctrl+R.")
# --- 5. ARRANCAR EL BOT ---
bot.run(TOKEN_DISCORD)
