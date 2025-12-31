import discord
from discord.ext import commands

FFMPEG_PATH = "C:/Users/Usuario/Downloads/ffmpeg-8.0.1-essentials_build/bin/ffmpeg.exe"

class Musicas(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    async def tocar_audio(self, ctx, arquivo, mensagem):
        if not ctx.author.voice:
            await ctx.send("Entre em um canal de voz primeiro")
            return

        canal = ctx.author.voice.channel

        if ctx.voice_client is None:
            await canal.connect()

        voicechanel = ctx.voice_client

        if voicechanel.is_playing():
            voicechanel.stop()

        audio = discord.FFmpegPCMAudio(
            arquivo,
            executable=FFMPEG_PATH
        )

        voicechanel.play(audio)
        await ctx.send(mensagem)

    @commands.command()
    async def tocarmanopedro(self, ctx):
        await self.tocar_audio(
            ctx,
            "musicas/manopedro.mp3",
            "Vieram 3 para matar manopedro"
        )

async def setup(bot):
    await bot.add_cog(Musicas(bot))
