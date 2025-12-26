import os
import telebot
import random
import re
api="TOKEN"
bot = telebot.TeleBot(api)  

genre={
    "dram" :{"file_path_story":"file address",
             "file_path_start":"file address",
             "file_path_end"  :"file address",
             "name"           :"file address"},
"imaginery":{"file_path_story":"............",
             "file_path_start":"............",
             "file_path_end"  :"............",
             "name"           :"........... ."}
  }


@bot.message_handler(commands=['start'])
def message_start(message):
    bot.reply_to(message,"welcom! \n /dram \n /horro \n /romantic \n you can choose  one of the topic ")
        
#@bot.message_handler(func=lambda message:message.text in general.keys() )   # message send by user
@bot.message_handler(commands=list(genre.keys())) 
def message_topic(message):
    text=message.text.lstrip("/")
    #file=general[message] if message in general.keys() else "no file"
    file = (genre.get(text) ) #genre["text"]


    with open (file["file_path_story"] ,"r",encoding="utf-8") as f:
        text=f.read().strip().split("//") 
    Half_story=random.choice(text) if text else "no file"
        
    with open(file["file_path_start"],"r",encoding="utf-8") as f:
        text=f.read().strip().split("//")   #once upon a time//......//
    start_story=random.choice(text)  if text else "Once upon a time"

    with open(file["file_path_end"],"r",encoding="utf-8") as f:
        text=f.read().split("//")
        end_story=random.choice(text)

    with open(file["name"],"r",encoding="utf-8") as f:
        name=f.read().split("-") # milan-saba-....          
    char1, char2 = random.sample(name, 2) if name and len(name) >= 2 else  ("elham", "sarina")

    replace = re.sub(r"{{(CHAR1|CHAR2)}}", lambda m: char1 if m.group(1) == "CHAR1" else char2, Half_story)# add a random name to the story
    story = re.sub(r"{start}", start_story, replace)


    full_story=story+"\n"+end_story

    with open("new_story.txt", "w", encoding="utf-8") as f:#make new folder and write new story in it
        f.write(full_story)


    with open("new_story.txt", "rb") as f:
        bot.send_document(message.chat.id, f)    # Send the story as a document


bot.infinity_polling()