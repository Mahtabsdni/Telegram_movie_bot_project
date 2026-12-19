import telebot
import base
import api_movie


bot = telebot.TeleBot(base.TOKEN)
print("Bot is running...")

#==================================================================
#Start_Command
@bot.message_handler(commands=["start"])
def start(message):
    print("Start command received")
    markup = telebot.types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    
    btn1 = telebot.types.KeyboardButton("search")
    btn2 = telebot.types.KeyboardButton("Popular")
    btn3 = telebot.types.KeyboardButton("Help")
    
    markup.add(btn1, btn2, btn3)
    
    bot.send_message(
        message.chat.id, 
        text="Welcome to movie searcher bot\nPlease choose an option: ",
        reply_markup=markup
    )


#==================================================================
#Search Movie    
@bot.message_handler(func=lambda message: message.text == "search")
def search_movie(message):
    msg = bot.send_message(
        message.chat.id, 
        text="Please enter movie name: "
    )    
    
    bot.register_next_step_handler(msg, get_movie_name)
    
    
def get_movie_name(message):
    name = message.text.strip().lower()    
    
    if not name.replace(" ", "").isalpha():
        bot.send_message(
            message.chat.id, "Invalid movie name!"
        )
        
        msg = bot.send_message(
              message.chat.id, 
              "Please enter a valid movie name: "
        )
        
        bot.register_next_step_handler(msg, get_movie_name)
        return
    
    
    result = api_movie.get_info_by_name(name)
    
    if result == "Error" :
        msg = bot.send_message(
            message.chat.id, 
            "Connection error! Please try again."
        )
        bot.register_next_step_handler(msg, get_movie_name)
        return
    
    if len(result) == 0:
        msg = bot.send_message(
            message.chat.id, 
            "Movie not found! Please try again:"
        )
        bot.register_next_step_handler(msg, get_movie_name)
        return
    
        
    markup = telebot.types.InlineKeyboardMarkup(row_width=1)
    
    
    for movie in result:
        btn = telebot.types.InlineKeyboardButton(
            text=f"{movie["title"]} ({movie["year"]})", 
            callback_data=str(movie["id"])
        )
        
        markup.add(btn)
    
    bot.send_message(
        message.chat.id, 
        text="Select a movie: ",
        reply_markup=markup
    )    

#Show movie details
@bot.callback_query_handler(func=lambda call:True)
def movie_details(call):
    movie_id = call.data
    
    result = api_movie.get_info_by_id(movie_id)
    
    if result == "Error":
       bot.answer_callback_query(call.id)
       bot.send_message(
           call.message.chat.id, 
           "Connection error! Please try again."
       )
       return
   
    
    title, year, director, country, imdb = result    
    
    text = (
        f"Title: {title}\n"
        f"Year: {year}\n"
        f"Director: {director}\n"
        f"Country: {country}\n"
        f"IMDB: {imdb}\n"
    )
    
    bot.answer_callback_query(call.id)
    bot.send_message(call.message.chat.id, text)
    
    

#==================================================================    
#Popular Movies
@bot.message_handler(func=lambda message: message.text == "Popular")
def popular_movies(message):
    result = api_movie.get_movie_list()
    
    
    if result == "Error":
        bot.send_message(
            message.chat.id, 
            "Connection error! Please try again."
        )
        return
    
    
    count = 1 
    text = "Popular movies\n\n"
    
    for movie in result:
        genres = ", ".join(movie["genres"])
        
        text += (
            f"Movie {count}\n\n"
            f"Title: {movie["title"]}\n"
            f"Year: {movie["year"]}\n"
            f"Country: {movie["country"]}\n"
            f"Genres: {movie["genres"]}]\n"
            f"IMDB: {movie["imdb"]}\n"
            f"-------------------------------\n"
        )
        
        
        count += 1
    
    bot.send_message(message.chat.id, text)
    
    
#==================================================================
#Help
@bot.message_handler(func=lambda message: message.text == "Help")
def help_message(message):
    markup = telebot.types.ReplyKeyboardRemove()
    
    bot.send_message(
        message.chat.id, 
        text="Welcome to our movie finder bot\n\n"
             "Search: find a movie by name.\n"
             "Popular: see top 10 popular movies.\n"
             "Help: show this guide.", 
        reply_markup=markup     
    )    
    
#==================================================================
    
#about
@bot.message_handler(commands=["about"])
def about(message):
    bot.send_message(
        message.chat.id, 
        text="Movie finder bot\n\n"
             "This bot helps you search your movies"
             "\nand find their information."
             
    )    
    
if __name__ == "__main__":
    bot.infinity_polling()    
    