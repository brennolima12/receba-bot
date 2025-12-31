import discord
from discord.ext import commands
import json
import os
import random
import asyncio
from dotenv import load_dotenv

load_dotenv()
ARQUIVO = "contador.json"

def carregar_dados():
    if not os.path.exists(ARQUIVO):
        return {"mensagem_id": None, "sim": 0, "nao": 0, "nem": 0}
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_dados(dados):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=2)

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!R", intents=intents)
dados = carregar_dados()

@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")

@bot.command()
async def comandos(ctx):
    await ctx.send("!Receba \n!Rfree \n!Rjogar \n!Rcandyjogou \n!Rcandyplacar \n!Rmusicas")

@bot.command()
async def eceba(ctx):
    await ctx.send("Receba, Receba, Receba!")

@bot.command()
async def free(ctx):
    await ctx.send("Free discord nitro brooo: https://www.significado.origem.nom.br/nomes/willames.htm")

@bot.command()
async def musicas(ctx):
    await ctx.send("!Rtocarmanopedro \n!rodbillF")

@bot.command()
async def jogar(ctx):
    jogos = ["aram de cartinha", "tarimba", "arc", "jogo de browser", "lol", "algum jogo que a gente vai comprar e nunca mais jogar", "assiste filme ai porra, ngm quer jogar", "laeleKKKKKKKK"]
    await ctx.send(random.choice(jogos))

@bot.command()
async def candyjogou(ctx):
    dados["encerrada"] = False
    global mensagem_id
    msg = await ctx.send("Candy jogou hoje?")
    await msg.add_reaction("✅")
    await msg.add_reaction("❌")
    await msg.add_reaction("🛜")
    
    dados["mensagem_id"] = msg.id
    salvar_dados(dados)

@bot.event
async def on_reaction_add(reaction, user):
    if user.bot:
        return

    if reaction.message.id != dados["mensagem_id"]:
        return
    
    if dados.get("encerrada"):
        return

    if str(reaction.emoji) == "✅":
        await reaction.message.channel.send("jogou ss dog")
        dados["sim"] += 1

    elif str(reaction.emoji) == "❌":
        await reaction.message.channel.send("eita candy vai jogar nn kkkkk")
        dados["nao"] += 1

    elif str(reaction.emoji) == "🛜":
        await reaction.message.channel.send("o cara nem baixou po KKKKKKKKKKKKKKK")
        dados["nem"] += 1
    
    total_nao_nem = dados["nao"] + dados["nem"] 
    salvar_dados(dados)

    await reaction.message.channel.send(
        "\n"
        f"jogou ss: {dados['sim']}\n"
        f"e num jogou kkkkkkkk: {total_nao_nem}\n"
    )

    dados["encerrada"] = True

@bot.command()
async def candyjogos(ctx):
    total_nao_nem = dados["nao"] + dados["nem"]
    await ctx.send(
        "\n"
        f"jogou ss: {dados['sim']}\n"
        f"e num jogou man kkkkkkkk: {total_nao_nem}\n"
    )

async def main():
    await bot.load_extension("cogs.musicas")
    await bot.load_extension("cogs.jogoLuva")
    await bot.start(os.getenv("DISCORD_TOKEN"))

import asyncio
asyncio.run(main())


