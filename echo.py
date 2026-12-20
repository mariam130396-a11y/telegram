
import os
import ptbot
from dotenv import load_dotenv
import pytimeparse


def render_progressbar(total, iteration, prefix='', suffix='', length=30, fill='█', zfill='░'):
    iteration = min(total, iteration)
    percent = "{0:.1f}"
    percent = percent.format(100 * (iteration / float(total)))
    filled_length = int(length * iteration // total)
    pbar = fill * filled_length + zfill * (length - filled_length)
    return '{0} |{1}| {2}% {3}'.format(prefix, pbar, percent, suffix)




def notify(chat_id):
    bot.send_message(chat_id, "Время вышло")




def notify_progress(secs_left, chat_id, message_id, total_seconds):
    seconds_passed = total_seconds - secs_left
    progressbar = render_progressbar(total_seconds, seconds_passed)
    message = "Осталось {} секунд\n{}".format(secs_left, progressbar)
    bot.update_message(chat_id, message_id, message)



def wait(chat_id, message):
    seconds = pytimeparse.parse(message)
    message_id = bot.send_message(chat_id, "Таймер запущен")
    bot.create_countdown(seconds, notify_progress, chat_id=chat_id, message_id=message_id,total_seconds=seconds)
    bot.create_countdown(seconds, notify_progress, chat_id=chat_id)
    bot.create_timer(seconds, notify, chat_id=chat_id)


def main():
    global bot
    load_dotenv()
