import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} slash commands.")
    except Exception as e:
        print(f"Error syncing commands: {e}")
    print(f"Bot is ready. Logged in as {bot.user}.")

@bot.tree.command(name="yoy", description="Say hello with your real name")
async def yoy(interaction: discord.Interaction):
    await interaction.response.send_message(f"Hello, {interaction.user.display_name}!")

@bot.tree.command(name="activebadge", description="Check Developer Badge eligibility")
async def activebadge(interaction: discord.Interaction):
    await interaction.response.send_message(
        "To get the **Active Developer Badge**, your bot must:\n"
        "- Be registered in the Developer Portal\n"
        "- Respond to at least one command within 30 days\n"
        "- Be in at least one server\n\n"
        "Check and register at: https://discord.com/developers/active-developer"
    )

bot.run(os.environ["BOT_TOKEN"])
