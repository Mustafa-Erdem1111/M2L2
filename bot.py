import random
import discord
from discord.ext import commands
from config import TOKEN
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def img1(ctx):
    with open('images/img1.jpg', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def img2(ctx):
    with open('images/img2.jpg', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def img3(ctx):
    with open('images/img3.png', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def random_img(ctx):
    all_files = os.listdir('images')
    if all_files:
        my_img = random.choice(all_files)
        with open(f'images/{my_img}', 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)
    else:
        await ctx.send("Klasör boş!")

bot.run(TOKEN)