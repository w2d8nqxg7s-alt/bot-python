import discord
from discord.ext import commands
#from psw import gen_pass

intents = discord.Intents.default()  # Permisos
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

descomposicion = {"plastico": "El plástico puede tardar entre 100 y 1000 años en descomponerse.",
"vidrio": "El vidrio puede tardar más de 4000 años en descomponerse.",
"papel": "El papel tarda aproximadamente entre 2 y 5 meses.",
"banana": "La cáscara de banana tarda entre 2 y 5 semanas.",
"lata": "Una lata de aluminio tarda aproximadamente 200 años.",
"pilas": "Las pilas pueden contaminar durante más de 500 años.", }

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh=5):
    await ctx.send("he" * count_heh)

@bot.command()
async def hi(ctx):
    await ctx.send("Hola amigo soy Ana Victoria")




   
@bot.command()
async def descom(ctx, *, objeto):

    objeto = objeto.lower()

    if objeto in descomposicion.keys():
        await ctx.send(f"Resultado:  {descomposicion[objeto]}")
    else:
        await ctx.send("❌ No encontré información sobre este objeto ")
        picture = discord.File(f)
    # A continuación, podemos enviar este archivo como parámetro.
    await ctx.send(file=picture)
