

## Telegram Movie Bot
 
A Telegram bot built with Python that allows users to search for movies and explore movie information using an external API.


### About the Project

This project is a movie finder Telegram bot. Users can search for movies by name, view detailed information, browse popular movies, and learn how to use the bot through the Help section.

#### Features

* Search for movies by name.
* Display search results with inline keyboard buttons.
* View detailed movie information.
* Browse popular movies.
* Show a Help guide.
* Display information about the bot using the About command.
* Handle API connection errors.
* Validate movie name input.

### Movie Information

The bot can display:

* Movie title
* Release year
* Director
* Country
* IMDb rating
* Genres

### Technologies Used

* Python
* PyTelegramBotAPI
* Requests
* Movies API

### Installation

Install the required libraries:
```bash
pip install pyTelegramBotAPI requests
```
### Configuration

Create a file named base.py and add your Telegram bot token:
```bash
TOKEN = "YOUR_BOT_TOKEN"
```
### How to Run

Run the Telegram bot:
```bash
python telegramMovieBot.py
```
Then open your bot on Telegram and send /start.

### Bot Commands

* /start - Start the bot and show the main menu.
* /about - Display information about the bot.

### Main Menu

* **Search** : Find a movie by its name.
* **Popular** : Display popular movies.
* **Help** : Show instructions for using the bot.

### Project Structure
```Plain text
Telegram_movie_bot_project/
│
├── SRC/
│   ├── api_movie.py
│   ├── telegramMovieBot.py
│   └── base.py
│
├── requirements.txt
└── .gitignore
```
