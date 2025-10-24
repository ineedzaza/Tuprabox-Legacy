import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="tup!", intents=intents)

@bot.command()
async def @(ctx):
    await ctx.send("Hello! The server prefix is tup! | Try tup!help for help.")

async def errmessages(ctx):
    await ctx.send("List of all error messages
    :x: Reason: Error
  :warning: Reason: Warning")

async def help(ctx):
    await ctx.send("List of all commands:
    help
    errmessages
    birthday
    autooff
    auto
    cooldownstatus")
async def birthday(ctx):
    await ctx.send("Nyaavidad 2024, Happy birthday to TupraBox.")

    async def autooff(ctx):
    await ctx.send("Autoproxy disabled.")

    async def auto(ctx):
    await ctx.send("Now automatically proxy similar project for proxied the auto messages for you.")

    async def cooldownstatus(ctx):
    await ctx.send("List of cooldown status
    :x:
    :checkmark:
    Try again in 2 minutes.")
    
bot.run("token")
