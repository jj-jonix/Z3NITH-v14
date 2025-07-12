# importing libraries
from ast import Return
import datetime
import discord
from discord.ext import commands
from discord.ui import Button, View
import os
import logging
from dotenv import load_dotenv
import pytz
from discord import app_commands
import webserver
import time

# Loading environment variables from .env file
load_dotenv()
token = os.getenv('DISCORD_TOKEN')

# logging
handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')

#adding intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.messages = True
intents.reactions = True


# variables
veni = "VENI VIDI VICI"
veni_id = 1375901826645233734
vision = "Visions of Rome"
vision_id = 1375902000415375432
lol  = "Legion Of Laughs"
lol_id = 1375902059349545050
imago = "Imago Comica"
imago_id = 1375902171832520755
matchno = 1

GUILD_ID = discord.Object(id=977859104380952606)

#making the bot
bot = commands.Bot(command_prefix='$', intents=intents)

#events
@bot.event
async def on_ready():
    print(f"lights out and away we go as {bot.user.name}!")

    try:
        guild = 977859104380952606
        synced = await bot.tree.sync(guild=discord.Object(id=guild)) 
        print(f"Synced {len(synced)} commands to the guild: {guild}")

    except Exception as e:
        print(f"Failed to sync commands: {e}")



@bot.event
async def on_message(message):
    if "pydee0njetnwvnlaxjpnis2y78fx8g2i" in messaege.content.lower():
        time.sleep(120)
        await message.channel.send("pydee0njetnwvnlaxjpnis2y78fx8g2i")
    if message.author == bot.user:
        return
    if "zenith" in message.content.lower():
        await message.delete()
        await message.channel.send(f"{message.author.mention} Please use Z3NITH", ephemeral=True)
        
    await bot.process_commands(message)


#buttons 
class myview(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Veni Vidi Vici", style=discord.ButtonStyle.primary, custom_id="veni_vidi_vici", emoji="<:17949radiant:1386557269302579200> " )
    async def callback(self, interaction: discord.Interaction, button: discord.ui.Button):
        role = interaction.guild.get_role(veni_id)
        if role == None:
            role = await interaction.guild.fetch_role(veni_id)
        if role in interaction.user.roles:
            await interaction.user.remove_roles(discord.utils.get(interaction.guild.roles, name=veni))
            await interaction.response.send_message(f"Role '{veni}' has been removed from you.", ephemeral=True)
        else:  
            await interaction.user.add_roles(discord.utils.get(interaction.guild.roles, name=veni))
            await interaction.response.send_message(f"Role '{veni}' has been added to you.", ephemeral=True)

    @discord.ui.button(label="Visions of Rome", style=discord.ButtonStyle.primary, custom_id="visions_of_rome", emoji="🏛️")
    async def callback2(self, interaction: discord.Interaction, button: discord.ui.Button):
        role2 = interaction.guild.get_role(vision_id)
        if role2 == None:
            role2 = await interaction.guild.fetch_role(vision_id)
        if role2 in interaction.user.roles:
            await interaction.user.remove_roles(discord.utils.get(interaction.guild.roles, name=vision))
            await interaction.response.send_message(f"Role {vision} has been removed from you.", ephemeral=True)
        else:  
            await interaction.user.add_roles(discord.utils.get(interaction.guild.roles, name=vision))
            await interaction.response.send_message(f"Role {vision} has been added to you.", ephemeral=True)

    @discord.ui.button(label="Legion of Laughs", style=discord.ButtonStyle.primary , custom_id="legion_of_laughs", emoji="<:39072lul:1386557274155388978>")
    async def callback3(self, interaction: discord.Interaction, button: discord.ui.Button):
        role3 = interaction.guild.get_role(lol_id)
        if role3 == None:
            role3 = await interaction.guild.fetch_role(lol_id)
        if role3 in interaction.user.roles:
            await interaction.user.remove_roles(discord.utils.get(interaction.guild.roles, name=lol))
            await interaction.response.send_message(f"Role '{lol}' has been removed from you.", ephemeral=True)
        else:  
            await interaction.user.add_roles(discord.utils.get(interaction.guild.roles, name=lol))
            await interaction.response.send_message(f"Role '{lol}' has been added to you.", ephemeral=True)

class myview2(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Imago Comica", style=discord.ButtonStyle.primary , custom_id="imago_comica", emoji="<:9370_suppandi_nom:1386557266374819950>")
    async def callback4(self, interaction: discord.Interaction, button: discord.ui.Button):
        role4 = interaction.guild.get_role(imago_id)
        if role4 == None:
            role4 = await interaction.guild.fetch_role(imago_id)
        if role4 in interaction.user.roles:
            await interaction.user.remove_roles(discord.utils.get(interaction.guild.roles, name=imago))
            await interaction.response.send_message(f"Role '{imago}' has been removed from you.", ephemeral=True)
        else:  
            await interaction.user.add_roles(discord.utils.get(interaction.guild.roles, name=imago))
            await interaction.response.send_message(f"Role '{imago}' has been added to you.", ephemeral=True)


        


#commands
@bot.command()
async def Legion_of_Laughs_info(ctx):
    embed = discord.Embed(title="Legion Of Laughs",
                        description="**Classes**: X-XII\n**Mode**: Offline\n**Venue**: Chanakya\n**Participants**: Solo Act\n\n\n**Rules:**\n\n1) Starting from 11th July, the organisers would be dropping a term, concept, belief, and/or happening related to Ancient Rome and/or current affairs on Futurz Club’s Instagram stories until 17th July. \n2) The participants would have to write and perform an original Stand-Up of 3-5 minutes based on their interpretation of the resources provided in front of a live audience. \n3) Participating schools must ensure that the material does NOT contain defamatory statements; include threats to any person, place, business, or group; or be obscene, explicit, or indecent.",
                        colour=0xe59f79)

    embed.set_author(name="Z3NITH'25",
                    url="https://z3nith25.tech",
                    icon_url="https://z3nith25.tech/assets/lgo.png")

    embed.set_footer(text="Futurz Club",
                    icon_url="https://z3nith25.tech/assets/futurzclub.png")    
    await ctx.author.send(embed=embed)
    await ctx.messege.delete()
    

@bot.command()    
async def Veni_vidi_vici_info(ctx):
    embed = discord.Embed(title="Veni Vidi Vici",
                        description="**Classes**: IX-XII\n**Mode**: Online\n**Venue**: N/A\n**Participants**: Team of 5+1\n\n\n**Rules:**\n\n1) The event will span over two days, that is, 19th and 20th July 2025\n2) The game played will be Valorant.\n3) All the matches in the Valorant tournament will be 5v5 knockouts except the final match, which will be a best-of-three.\n4) If there are more than 16 registrations, a preliminary round will be conducted.\n5) The game for the preliminary round (swiftplay) will be announced in advance.\n6) The Discord Server link has been provided in the General Guidelines. Only the registered participants would get access to the gaming channel after verification.\n7) Participants are requested to join the Z3NITH’25 Discord server before 17th July with their real names.\n8) The schedule of the tournament will be laid out in advance on the Discord server itself.\n9) The use of any kind of hacks, cheats, and/or aimbot is strictly prohibited.\n10) Any kind of inappropriate behaviour at any point during and/or before the tournament will not be tolerated and will lead to immediate disqualification.",
                        colour=0xe59f79)

    embed.set_author(name="Z3NITH'25",
                    url="https://z3nith25.tech",
                    icon_url="https://z3nith25.tech/assets/lgo.png")

    embed.set_footer(text="Futurz Club",
                    icon_url="https://z3nith25.tech/assets/futurzclub.png")

    await ctx.author.send(embed=embed)
    await ctx.messege.delete()

@bot.command()
async def Imago_Comica_info(ctx):
    
    embed = discord.Embed(title="Imago Comica",
                        description="**Classes**: VI-VIII\n**Mode**: Submission\n**Venue**: N/A\n**Participant**: Team of 2 \n\n\n**RULES**\n\n1) The participating team will be required to submit a comic strip spanning from 6-10 panels on one of the given prompts(next point).\n2) Prompts:\n i) Conversation between modern tourists and people of ancient rome\nii) A modern gadget ends up in the hands of an ancient roman citizen. \niii) Caesar finds himself in the San Diego Comic Con.\niv)Caesar interviews for a modern day job.\n3) The submission window for the entry will remain open till 1900 hrs (7:00 pm) , 21st July 2025.\n4) Participants may only use Canva and Figma. \n5) Submission to be made in PDF format only.\n6) Submissions are to be made to the official email address, futurz.afgji@gmail.com. The subject of the email should be the school’s name and the event’s name (IMAGO COMICA). The name and class of the participant must be mentioned in the body.\n7) No Political commentary, obscene and discriminatory content will be tolerated.\n8) Any kind of unethical practice/use of AI will lead to immediate disqualification.\n9) Any kind of inappropriate behaviour at any point during and/or before the event will not be tolerated and will lead to immediate disqualification.",
                        colour=0xe59f79,)

    embed.set_author(name="Z3NITH'25",
                    url="https://z3nith25.tech/",
                    icon_url="https://z3nith25.tech/assets/lgo.png")

    embed.set_image(url="attachment://imago.png")

    embed.set_footer(text="Futurz Club",
                    icon_url="https://z3nith25.tech/assets/futurzclub.png")


    await ctx.author.send(embed=embed)
    await ctx.messege.delete()


@bot.command()
async def Visions_of_Rome_info(ctx):
    embed = discord.Embed(title="Visions Of Rome",
                        description="**Classes**: IX-XII\n**Mode**: Hybrid \n**Venue**: Sr Computer Lab\n**Participants**: Team of 2\n\n\n**General Rules**\n\n1) Only Adobe Photoshop (.PSD) or Illustrator (.AI) may be used.\n2) Canva or any other third-party platforms are strictly prohibited.\n3) All designs must be original, creative, and relevant to the prompt.\n4) Designs must be submitted in their editable file formats (.PSD or .AI). \n5) Any kind of plagiarism will lead to immediate disqualification.\n\n\n**Preliminary Round (Online):**\n\n1) The participants will have to redesign a historical or mythological symbol (e.g., Hermes’ winged sandals, Eye of Horus) as a modern tech logo. They must submit their work via the provided Google Form. \n2) The last date for submission for the preliminary round is 21st July.\n3) The top 12 schools will qualify for the final round\n\n\n**Final round : **\n\n1) The final submission must include a brand presentation in PDF format, showcasing the primary logo, two logo variations, a defined colour palette, the product type, and a poster for the brand.\n2) Each team will be given two days to complete and submit their project after the prompt is released.\n3) The qualified schools will be given the opportunity to present their brand to the jury offline on 25th July.\n4) The Google Drive link must be emailed to futurz.afgji@gmail.com with the subject line mentioning the school name and event name, and the email body should include the names of the participants along with their classes.\n5) Participants are also supposed to ensure the Google Drive folder is accessible to everyone. \n6) Each team will be given two days to complete and submit their project after the prompt is released..\n7) All raw design files in .PSD or .AI format must also be included in the submission, and they should be in their original, editable state.",
                        colour=0xe59f79)

    embed.set_author(name="Z3NITH'25",
                    url="https://z3nith25.tech",
                    icon_url="https://z3nith25.tech/assets/lgo.png")

    embed.set_footer(text="Futurz Club",
                    icon_url="https://z3nith25.tech/assets/futurzclub.png")
    
    await ctx.author.send(embed=embed)
    await ctx.messege.delete()



@bot.command() 
async def poll(ctx, *, question):
    ebmed = discord.Embed(title="Poll", description=question)
    poll_message = await ctx.send(embed=ebmed)
    await poll_message.add_reaction("👍")
    await poll_message.add_reaction("👎")


#admin commands
@bot.command()
@commands.has_permissions(administrator=True)
async def purge(ctx, *, mesg):
    await ctx.channel.purge(limit=int(mesg))


@bot.command()
@commands.has_permissions(administrator=True)
async def kick(ctx, member: discord.Member, *, reason: str):
    channel = bot.get_channel(988417577506177104)
    await member.send(f"You have been kicked from {ctx.guild.name} for the following reason: {reason}")
    await member.kick(reason=reason)
    await channel.send(f"{ctx.author} kicked {member.mention} from the server for: {reason}")


@bot.command()
@commands.has_permissions(administrator=True)
async def ban(ctx, member: discord.Member, *, reason: str):
    channel = bot.get_channel(988417577506177104)
    await member.send(f"You have been banned from {ctx.guild.name} for the following reason: {reason}")
    await member.ban(reason=reason)
    await channel.send(f"{ctx.author} banned {member.mention} from the server for: {reason}")

@bot.command()
@commands.has_permissions(administrator=True)
async def nick(ctx, member: discord.Member, *, nickname=None):
    if nickname == None:
        await ctx.channel.send("Please provide a nickname.")
    if member == None:
        await ctx.channel.send("Please provide a member to change the nickname.")
    else:
        await member.edit(nick=nickname)


@bot.command()
@commands.has_permissions(administrator=True)
async def assign(ctx, member: discord.Member, *, role: discord.Role):
    if role is None:
        await ctx.send(f"Role not found.")
        return
    await member.add_roles(role)
    await ctx.send(f"Role '{role.name}' has been assigned to {member.name}!")


@bot.command()
@commands.has_permissions(administrator=True)
async def remove(ctx, member: discord.Member, *, role: discord.Role):
    if role is None:
        await ctx.send(f"Role not found.")
        return
    await member.remove_roles(role)
    await ctx.send(f"Role '{role.name}' has been removed from {member.name}!")


@bot.command()
@commands.has_permissions(administrator=True)
async def role_select(ctx):
    embed = discord.Embed(title="Event roles",
                    description="Press the buttons below this Embed to get the roles!\n\nEvents:\n\n <:17949radiant:1386557269302579200>VENI VIDI VICI\n\n 🏛️Visions of Rome\n\n <:39072lul:1386557274155388978>Legion of Laughs\n\n <:9370_suppandi_nom:1386557266374819950>Imago Comica\n\n",
                    color=0xe59f79,
                    timestamp=datetime.datetime.now(pytz.timezone('Asia/Kolkata')))

    embed.set_author(name="Z3NITH'25",
                    url="https://z3nith25.tech/",
                    icon_url="https://z3nith25.tech/assets/lgo.png")

    embed.set_footer(text="Futurz Club",
                    icon_url="https://z3nith25.tech/assets/futurzclub.png")

    view = myview()
    view2 = myview2()
    await ctx.message.delete()
    await ctx.send(embed=embed, view=view)
    await ctx.send("", view=view2)

#veni-vidi-vici
@bot.command()
@commands.has_permissions(administrator=True)
async def reset_match(ctx):
    global matchno
    matchno = 1
    await ctx.send("Match number has been reset.")

# slash commands
@bot.tree.command(name="legion-of-laughs", description="Get information about Legion of laughs", guild=(GUILD_ID))
async def Legion_of_Laughs_slash(interaction: discord.Interaction):
    embed = discord.Embed(title="Legion Of Laughs",
                        description="**Classes**: X-XII\n**Mode**: Offline\n**Venue**: Chanakya\n**Participants**: Solo Act\n\n\n**Rules:**\n\n1) Starting from 11th July, the organisers would be dropping a term, concept, belief, and/or happening related to Ancient Rome and/or current affairs on Futurz Club’s Instagram stories until 17th July. \n2) The participants would have to write and perform an original Stand-Up of 3-5 minutes based on their interpretation of the resources provided in front of a live audience. \n3) Participating schools must ensure that the material does NOT contain defamatory statements; include threats to any person, place, business, or group; or be obscene, explicit, or indecent.",
                        colour=0xe59f79)

    embed.set_author(name="Z3NITH'25",
                    url="https://z3nith25.tech",
                    icon_url="https://z3nith25.tech/assets/lgo.png")

    embed.set_footer(text="Futurz Club",
                    icon_url="https://z3nith25.tech/assets/futurzclub.png")
    await interaction.user.send(embed=embed)
    await interaction.response.send_message("Check your DMs for the event information! \n\n If you havent received a dm, you must enable DMs by right-clickin(on pc) /long-pressing (for mobile mobile) on the Server Icon -> Privacy Settings -> Enable DMs. Then the Bot can DM you!", ephemeral=True)


@bot.tree.command(name="veni-vidi-vici", description="Get information about Veni Vidi Vici", guild=(GUILD_ID))
async def Veni_vidi_vici_slash(interaction: discord.Interaction):
    embed = discord.Embed(title="Veni Vidi Vici",
                        description="**Classes**: IX-XII\n**Mode**: Online\n**Venue**: N/A\n**Participants**: Team of 5+1\n\n\n**Rules:**\n\n1) The event will span over two days, that is, 19th and 20th July 2025\n2) The game played will be Valorant.\n3) All the matches in the Valorant tournament will be 5v5 knockouts except the final match, which will be a best-of-three.\n4) If there are more than 16 registrations, a preliminary round will be conducted.\n5) The game for the preliminary round (swiftplay) will be announced in advance.\n6) The Discord Server link has been provided in the General Guidelines. Only the registered participants would get access to the gaming channel after verification.\n7) Participants are requested to join the Z3NITH’25 Discord server before 17th July with their real names.\n8) The schedule of the tournament will be laid out in advance on the Discord server itself.\n9) The use of any kind of hacks, cheats, and/or aimbot is strictly prohibited.\n10) Any kind of inappropriate behaviour at any point during and/or before the tournament will not be tolerated and will lead to immediate disqualification.",
                        colour=0xe59f79)

    embed.set_author(name="Z3NITH'25",
                    url="https://z3nith25.tech",
                    icon_url="https://z3nith25.tech/assets/lgo.png")

    embed.set_footer(text="Futurz Club",
                    icon_url="https://z3nith25.tech/assets/futurzclub.png")


    await interaction.user.send(embed=embed)
    await interaction.response.send_message("Check your DMs for the event information! \n\n If you havent received a dm, you must enable DMs by right-clickin(on pc) /long-pressing (for mobile mobile) on the Server Icon -> Privacy Settings -> Enable DMs. Then the Bot can DM you!", ephemeral=True)



@bot.tree.command(name="imago-comica", description="Get information about Imago Comica", guild=(GUILD_ID))
async def Imago_Comica_slash(interaction: discord.Interaction):
    
    embed = discord.Embed(title="Imago Comica",
                        description="**Classes**: VI-VIII\n**Mode**: Submission\n**Venue**: N/A\n**Participant**: Team of 2 \n\n\n**RULES**\n\n1) The participating team will be required to submit a comic strip spanning from 6-10 panels on one of the given prompts(next point).\n2) Prompts:\n i) Conversation between modern tourists and people of ancient rome\nii) A modern gadget ends up in the hands of an ancient roman citizen. \niii) Caesar finds himself in the San Diego Comic Con.\niv)Caesar interviews for a modern day job.\n3) The submission window for the entry will remain open till 1900 hrs (7:00 pm) , 21st July 2025.\n4) Participants may only use Canva and Figma. \n5) Submission to be made in PDF format only.\n6) Submissions are to be made to the official email address, futurz.afgji@gmail.com. The subject of the email should be the school’s name and the event’s name (IMAGO COMICA). The name and class of the participant must be mentioned in the body.\n7) No Political commentary, obscene and discriminatory content will be tolerated.\n8) Any kind of unethical practice/use of AI will lead to immediate disqualification.\n9) Any kind of inappropriate behaviour at any point during and/or before the event will not be tolerated and will lead to immediate disqualification.",
                        colour=0xe59f79,)

    embed.set_author(name="Z3NITH'25",
                    url="https://z3nith25.tech/",
                    icon_url="https://z3nith25.tech/assets/lgo.png")

    embed.set_image(url="attachment://imago.png")

    embed.set_footer(text="Futurz Club",
                    icon_url="https://z3nith25.tech/assets/futurzclub.png")


    await interaction.user.send(embed=embed)
    await interaction.response.send_message("Check your DMs for the event information! \n\n If you havent received a dm, you must enable DMs by right-clickin(on pc) /long-pressing (for mobile mobile) on the Server Icon -> Privacy Settings -> Enable DMs. Then the Bot can DM you!", ephemeral=True)



@bot.tree.command(name="visions-of-rome", description="Get information about Visions of Rome", guild=(GUILD_ID))
async def Visions_of_Rome_slash(interaction: discord.Interaction):
    embed = discord.Embed(title="Visions Of Rome",
                        description="**Classes**: IX-XII\n**Mode**: Hybrid \n**Venue**: Sr Computer Lab\n**Participants**: Team of 2\n\n\n**General Rules**\n\n1) Only Adobe Photoshop (.PSD) or Illustrator (.AI) may be used.\n2) Canva or any other third-party platforms are strictly prohibited.\n3) All designs must be original, creative, and relevant to the prompt.\n4) Designs must be submitted in their editable file formats (.PSD or .AI). \n5) Any kind of plagiarism will lead to immediate disqualification.\n\n\n**Preliminary Round (Online):**\n\n1) The participants will have to redesign a historical or mythological symbol (e.g., Hermes’ winged sandals, Eye of Horus) as a modern tech logo. They must submit their work via the provided Google Form. \n2) The last date for submission for the preliminary round is 21st July.\n3) The top 12 schools will qualify for the final round\n\n\n**Final round : **\n\n1) The final submission must include a brand presentation in PDF format, showcasing the primary logo, two logo variations, a defined colour palette, the product type, and a poster for the brand.\n2) Each team will be given two days to complete and submit their project after the prompt is released.\n3) The qualified schools will be given the opportunity to present their brand to the jury offline on 25th July.\n4) The Google Drive link must be emailed to futurz.afgji@gmail.com with the subject line mentioning the school name and event name, and the email body should include the names of the participants along with their classes.\n5) Participants are also supposed to ensure the Google Drive folder is accessible to everyone. \n6) Each team will be given two days to complete and submit their project after the prompt is released..\n7) All raw design files in .PSD or .AI format must also be included in the submission, and they should be in their original, editable state.",
                        colour=0xe59f79)

    embed.set_author(name="Z3NITH'25",
                    url="https://z3nith25.tech",
                    icon_url="https://z3nith25.tech/assets/lgo.png")

    embed.set_footer(text="Futurz Club",
                    icon_url="https://z3nith25.tech/assets/futurzclub.png")
    await interaction.user.send(embed=embed)
    await interaction.response.send_message("Check your DMs for the event information! \n\n If you havent received a dm, you must enable DMs by right-clickin(on pc) /long-pressing (for mobile mobile) on the Server Icon -> Privacy Settings -> Enable DMs. Then the Bot can DM you!", ephemeral=True)

@bot.tree.command(name="help", description="Get information about all the commands!", guild=(GUILD_ID))
async def help_command(interaction: discord.Interaction):
    embed = discord.Embed(title="Z3NITH'25 Bot Commands",
                        description="Here are the commands you can use with this bot:",
                        colour=0xe59f79)

    embed.add_field(name="/legion-of-laughs OR $Legion_of_Laughs_info", value="Get information about Legion of Laughs", inline=False)
    embed.add_field(name="/veni-vidi-vici OR $Veni_vidi_vici_info", value="Get information about Veni Vidi Vici", inline=False)
    embed.add_field(name="/imago-comica OR $Imago_Comica_info", value="Get information about Imago Comica", inline=False)
    embed.add_field(name="/visions-of-rome OR $Visions_of_Rome_info", value="Get information about Visions of Rome", inline=False)
    embed.add_field(name="/help", value="Get this help message", inline=False)

    await interaction.response.send_message(embed=embed, ephemeral=True)




@bot.tree.command(name="kick", description="Kick a member from the server", guild=(GUILD_ID))
@discord.app_commands.checks.has_permissions(administrator=True)
async def kick_member(interaction: discord.Interaction, member: discord.Member, reason: str):
    channel = bot.get_channel(988417577506177104)
    await member.send(f"You have been kicked from {interaction.guild.name} for the following reason: {reason}")
    await member.kick(reason=reason)
    await channel.send(f"{interaction.user} kicked {member.mention} from the server for: {reason}")
    await interaction.response.send_message(f"{member.mention} has been kicked from the server for: {reason}", ephemeral=True)


@bot.tree.command(name="ban", description="Ban a member from the server", guild=(GUILD_ID))
@discord.app_commands.checks.has_permissions(administrator=True)
async def ban_member(interaction: discord.Interaction, member: discord.Member, reason: str):
    channel = bot.get_channel(988417577506177104)
    await member.send(f"You have been banned from {interaction.guild.name} for the following reason: {reason}")
    await member.ban(reason=reason)
    await channel.send(f"{interaction.user} banned {member.mention} from the server for: {reason}")
    await interaction.response.send_message(f"{member.mention} has been banned from the server for: {reason}", ephemeral=True)


@bot.tree.command(name="nick", description="Change a member's nickname", guild=(GUILD_ID))
@discord.app_commands.checks.has_permissions(administrator=True)
async def change_nickname(interaction: discord.Interaction, member: discord.Member, nickname: str = None):
    if nickname is None:
        await interaction.response.send_message("Please provide a nickname.", ephemeral=True)
        return
    if member is None:
        await interaction.response.send_message("Please provide a member to change the nickname.", ephemeral=True)
        return
    await member.edit(nick=nickname)
    await interaction.response.send_message(f"Nickname for {member.mention} has been changed to {nickname}.", ephemeral=True)


@bot.tree.command(name="assign-role", description="Assign a role to a member", guild=(GUILD_ID))
@discord.app_commands.checks.has_permissions(administrator=True)
async def assign_role(interaction: discord.Interaction, member: discord.Member, role: discord.Role):
    if role is None:
        await interaction.response.send_message("Role not found.", ephemeral=True)
        return
    await member.add_roles(role)
    await interaction.response.send_message(f"Role '{role.name}' has been assigned to {member.mention}!", ephemeral=True)


@bot.tree.command(name="remove-role", description="Remove a role from a member", guild=(GUILD_ID))
@discord.app_commands.checks.has_permissions(administrator=True)
async def remove_role(interaction: discord.Interaction, member: discord.Member, role: discord.Role):
    if role is None:
        await interaction.response.send_message("Role not found.", ephemeral=True)
        return
    await member.remove_roles(role)
    await interaction.response.send_message(f"Role '{role.name}' has been removed from {member.mention}!", ephemeral=True)


@bot.tree.command(name="role-make", description="makes a role", guild=(GUILD_ID))
@discord.app_commands.checks.has_permissions(administrator=True)
async def role_make(interaction: discord.Interaction, role_name: str):
    guild = interaction.guild
    existing_role = discord.utils.get(guild.roles, name=role_name)
    
    if existing_role:
        await interaction.response.send_message(f"Role '{role_name}' already exists.", ephemeral=True)
    else:
        new_role = await guild.create_role(name=role_name)
        await interaction.response.send_message(f"Role '{new_role.name}' has been created.", ephemeral=True)
    
@bot.tree.command(name="purge", description="delets all msges", guild=(GUILD_ID))
@discord.app_commands.checks.has_permissions(administrator=True)
async def purge_messages(interaction: discord.Interaction, amount: int):
    deleted = await interaction.channel.purge(limit=amount)
    await interaction.response.send_message(f"Deleted {len(deleted)} messages.", ephemeral=True)





@bot.tree.command(name="game", description="anounces the matches", guild=(GUILD_ID))
@discord.app_commands.checks.has_permissions(administrator=True)
async def match(interaction: discord.Interaction, team1: str, team2: str, time: str, vc_number: int ):
    channel = bot.get_channel(1375903567411675197)
    global matchno
    embed = discord.Embed(title="Veni Vidi Vici",
                        description=(f"**Match {matchno} **\n {team1} Vs {team2}\n\nPlayers are requested to report to VC Team {vc_number} at {time}"),
                        colour=0xe59f79)

    embed.set_author(name="Z3NITH'25",
                    url="https://z3nith25.tech",
                    icon_url="https://z3nith25.tech/assets/lgo.png")

    embed.set_footer(text="Futurz Club",
                    icon_url="https://z3nith25.tech/assets/futurzclub.png")

    await channel.send(embed=embed)
    await interaction.response.send_message(f"Match {matchno} has been announced: {team1} vs {team2} at {time} in VC Team {vc_number}.", ephemeral=True)
    
    matchno = matchno + 1

@bot.tree.command(name="result", description="anounce result for veni vidi vici", guild=(GUILD_ID))
@discord.app_commands.checks.has_permissions(administrator=True)
async def result(interaction: discord.Interaction, match_num: int, team1: str, team1_rounds: int, team2: str, team2_rounds: int, winner: str):
    channel1 = bot.get_channel(1375903832097165412)
    embed = discord.Embed(title="Veni Vidi Vici",
                        description=(f"**Match {match_num} Result**\n{team1} - {team1_rounds}\n{team2} - {team2_rounds} \n\nWinner: {winner}"),
                        colour=0xe59f79)

    embed.set_author(name="Z3NITH'25",
                    url="https://z3nith25.tech",
                    icon_url="https://z3nith25.tech/assets/lgo.png")

    embed.set_footer(text="Futurz Club",
                    icon_url="https://z3nith25.tech/assets/futurzclub.png")

    await channel1.send(embed=embed)
    await interaction.response.send_message(f"Result for Match {match_num} has been announced: {team1} - {team1_rounds}, {team2} - {team2_rounds}. Winner: {winner}.", ephemeral=True)

@bot.tree.command(name="reset-match", description="Reset the match number for Veni Vidi Vici", guild=(GUILD_ID))
@discord.app_commands.checks.has_permissions(administrator=True)
async def reset_matchno(interaction: discord.Interaction):
    global matchno
    matchno = 1
    await interaction.response.send_message("Match number has been reset.", ephemeral=True)


 #running the bot
webserver.keep_alive()
bot.run(token, log_handler=handler, log_level=logging.DEBUG)
