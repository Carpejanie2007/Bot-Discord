import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
load_dotenv()

intents = discord.Intents.all()
bot = commands.Bot(".", intents=intents)

@bot.event
async def on_ready():
    print("Bot inicializado com sucesso!")

@bot.event
async def on_member_join(membro:discord.Member):
    canal = bot.get_channel(1538441426248142848)
    await canal.send(f"Olá {membro.mention}! Seja bem vindo(a) na minha aula!")

@bot.event
async def on_raw_reaction_add(payload):
    if payload.user_id == bot.user.id:
        return

@bot.event
async def on_reaction_add(reacao:discord.Reaction, user:discord.Member):
    await reacao.message.reply(f"{user.mention} reagiu com o emoji: {reacao.emoji}")
    if reacao.emoji == ':hot_face:':
        await reacao.message.reply(f"Ta quentinho ta? {user.mention}")
    elif reacao.emoji == ':nauseated_face:':
        await reacao.message.reply(f"Ta salgadinho? {user.mention}")
    else:
        return

@bot.command()
async def ola(ctx):
    await ctx.reply("Rest é Rest, Django é Django!")

@bot.command()
async def janela(ctx:commands.Context):
    nome = ctx.author.mention
    await ctx.reply(f"NÃO PODE GÍRIAS, {nome}! VOCÊS ESTÃO SENDO AVALIADOS!!!")

bot.run(os.getenv("DISCORD_TOKEN"))