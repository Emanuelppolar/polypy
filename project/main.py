import discord
from discord.ext import commands
from deep_translator import GoogleTranslator
#------------------------------------------------------------------------------------------#
from utils import *



#source venv/bin/activate

intents = discord.Intents.all()
bot = commands.Bot('$', intents=intents)

#------------------------------------------------------------------------------------------#

linguagens_suportadas = GoogleTranslator().get_supported_languages

@bot.event
async def on_ready():
    print ('bot inicializado com sucesso')

@bot.command()
async def traduza(ctx:commands.Context): #ctx é contexto, guarda, usuario, servidor, canal e demais informações sobre a função 
    mensagem = ctx.message.content
    teste(mensagem)
    tradução = teste(mensagem)
    await ctx.reply(tradução)


@bot.command()
async def linguagens(ctx:commands.Context):
    linguas = GoogleTranslator().get_supported_languages(as_dict=True)
    linguas = str(linguas)
    await ctx.reply(linguas[:1999])

@bot.command()
async def dicionario(ctx:commands.Context):
    mensagem2 = ctx.message.content
    dicionario_verif = verifica_dicionario(mensagem2)
    await ctx.reply(dicionario_verif)











bot.run("**********************************************")
