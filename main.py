from pyrogram.client import Client
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from plugins import reminder, message_cleaner, constants
import logging, os
import asyncio
import requests

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

api_id = constants.Constants.api_id
api_hash = constants.Constants.api_hash
bot_token = constants.Constants.bot_token
plugins = dict(root='plugins')

app = Client('TradeCoinVietNam_bot', api_id=api_id, api_hash=api_hash, plugins=plugins, bot_token=bot_token)

async def check_url():
    while True:
        try:
            response = requests.get('http://209.97.167.230:3131/checkMeo')
            logger.info(f'Status code: {response.status_code}, Response: {response.text}')
        except requests.RequestException as e:
            logger.error(f'HTTP request failed: {e}')
        await asyncio.sleep(20)
        
def main():
    scheduler = AsyncIOScheduler(timezone='Asia/Ho_Chi_Minh')

    scheduler.add_job(
        func=message_cleaner.clean_message,
        trigger='interval',
        seconds=7,
        start_date='2024-01-01 00:00:06',
        misfire_grace_time=4,
        args=(app,)
    )
    
    # Scam alerts every 4 hours at 00:00, 08:00, 12:00, 16:00, 20:00 daily
    scheduler.add_job(
        func=reminder.send_reminder_global,
        trigger='cron',
        hour='0,8,12,16,20',
        minute=0,
        args=(app,)
    )

    # Premium rules reminders at 12:00 and 18:00 daily
    scheduler.add_job(
        func=reminder.send_reminder_premium,
        trigger='cron',
        hour='12,18',
        minute=0,
        args=(app,)
    )
    scheduler.start()
    
    loop = asyncio.get_event_loop()
    loop.create_task(check_url())

    print('Starting up...')
    app.run()
    print('Shutting down...')

if __name__ == '__main__':
    main()
    
    '''
        cd TCVNbot/
        source venv/bin/activate
        nohup python3 -u main.py > output.log &
    '''