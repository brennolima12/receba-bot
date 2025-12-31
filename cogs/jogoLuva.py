import discord
from discord.ext import commands
import asyncio

ESCOLHAS = ["⬅️", "⬆️", "➡️"]

class JogoLuva(commands.Cog):
    MAPA_VIDEOS = {
    ("⬅️", "⬅️"): "videoPenal/GE_CE.mp4", 
    ("⬅️", "⬆️"): "videoPenal/GM_CE.mp4", 
    ("⬅️", "➡️"): "videoPenal/GD_CE.mp4", 
    ("⬆️", "⬅️"): "videoPenal/GE_CM.mp4", 
    ("⬆️", "⬆️"): "videoPenal/GM_CM.mp4", 
    ("⬆️", "➡️"): "videoPenal/GD_CM.mp4", 
    ("➡️", "⬅️"): "videoPenal/GE_CD.mp4", 
    ("➡️", "⬆️"): "videoPenal/GM_CD.mp4", 
    ("➡️", "➡️"): "videoPenal/GD_CD.mp4", 
}

    def __init__(self, bot):
        self.bot = bot
        self.jogo_ativo = {
            "canal": None,
            "batedor_id": None,
            "goleiro_id": None,
            "chute": None,
            "defesa": None,
            "dm_batedor_id": None,
            "dm_goleiro_id": None
        }

    def campinho(self):
        return (
            "🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩\n"
            "⬜⬜⬜⬜⬜⬜🥅⬜⬜⬜⬜⬜⬜\n"
            "🟩⬜🟩🟩⬜🟩🧤🟩⬜🟩🟩⬜🟩\n"
            "🟩⬜🟩🟩⬜⬜⬜⬜⬜🟩🟩⬜🟩\n"
            "🟩⬜🟩🟩🟩🟩🟩🟩🟩🟩🟩⬜🟩\n"
            "🟩⬜🟩🟩🟩🟩⚽🟩🟩🟩🟩⬜🟩\n"
            "🟩⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜🟩\n"
            "🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩\n"
        )


    @commands.command()
    async def penalti(self, ctx, batedor: discord.Member, goleiro: discord.Member):
        self.jogo_ativo = {
            "canal": ctx.channel,
            "batedor_id": batedor.id,
            "goleiro_id": goleiro.id,
            "chute": None,
            "defesa": None,
            "dm_batedor_id": None,
            "dm_goleiro_id": None
        }

        await ctx.send(
            f"🏟️ **Receba essa disputa penal**\n\n"
            f"⚽ Batedor: {batedor.mention}\n"
            f"🧤 Goleiro: {goleiro.mention}\n\n"
            f"{self.campinho()}\n\n"
            f"Reaja na dm disc"
        )

        msg_batedor = await batedor.send("**Escolha o lado do chute**")
        msg_goleiro = await goleiro.send("**Escolha o lado do goleiro**")

        for e in ESCOLHAS:
            await msg_batedor.add_reaction(e)
            await msg_goleiro.add_reaction(e)

        self.jogo_ativo["dm_batedor_id"] = msg_batedor.id
        self.jogo_ativo["dm_goleiro_id"] = msg_goleiro.id

    @commands.Cog.listener()
    async def on_reaction_add(self, reaction, user):
        if user.bot:
            return

        if str(reaction.emoji) not in ESCOLHAS:
            return

        if not isinstance(reaction.message.channel, discord.DMChannel):
             return

        if (
            user.id == self.jogo_ativo["batedor_id"]
            and reaction.message.id == self.jogo_ativo["dm_batedor_id"]
            and self.jogo_ativo["chute"] is None
        ):
            self.jogo_ativo["chute"] = str(reaction.emoji)
            await reaction.message.channel.send(f"⚽ {reaction.emoji}")

        elif (
            user.id == self.jogo_ativo["goleiro_id"]
            and reaction.message.id == self.jogo_ativo["dm_goleiro_id"]
            and self.jogo_ativo["defesa"] is None
        ):
            self.jogo_ativo["defesa"] = str(reaction.emoji)
            await reaction.message.channel.send(f"🧤 {reaction.emoji}")

        if self.jogo_ativo["chute"] and self.jogo_ativo["defesa"]:
            await self.resolver_penalti()

   
    async def resolver_penalti(self):
        chute = self.jogo_ativo["chute"]
        defesa = self.jogo_ativo["defesa"]
        canal = self.jogo_ativo["canal"]
        
        await asyncio.sleep(3)
        
        caminho_video = self.MAPA_VIDEOS.get((chute, defesa))

        if caminho_video:
            await canal.send(
                file=discord.File(caminho_video)
            )
        else:
            await canal.send(
                f"⚽ Chute: {chute}\n"
                f"🧤 Defesa: {defesa}\n\n"
                "❌ Vídeo não encontrado."
            )

        self.jogo_ativo = {
            "canal": None,
            "batedor_id": None,
            "goleiro_id": None,
            "chute": None,
            "defesa": None,
            "dm_batedor_id": None,
            "dm_goleiro_id": None
        }

FRASES_DEFESA = [
    "Receba essa defesa",
    "se fudeu e errou",
    "batedor pé de chinelo",
    "kkkkkk nem sabe bater a porra de um penalti",
    "boa kuki",
    "magraaaao"
]

FRASES_GOL = [
    "foi mto no canto nassaum",
    "Receba, receba, receba",
    "é o melhor do mundo",
    "recebaaaaa",
    "graças a deus pai em nome do pai do filho do espirito recebaaaaaaaaa"
]


async def setup(bot):
    await bot.add_cog(JogoLuva(bot))
