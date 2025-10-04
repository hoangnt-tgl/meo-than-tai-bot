from pyrogram import Client
from pyrogram.errors.exceptions import MessageIdInvalid, MessageDeleteForbidden, ChannelPrivate
from pymongo import MongoClient
import time
mongodb_client = MongoClient('mongodb://localhost:27017/')
db = mongodb_client.tcvn
sent_msg = db['tcvn_bot_sent_msg']

MESSAGE_DELETE_TIMEOUT = 12 # seconds

def clean_message(client: Client):
    time_now = int(time.time())
    messages_sent = sent_msg.find()
    for msg in messages_sent:
        if time_now - msg['t'] >= MESSAGE_DELETE_TIMEOUT:
            try:
                client.delete_messages(
                    chat_id=msg['gid'],
                    message_ids=msg['mid']
                )
                sent_msg.delete_one(
                    {
                        't': msg['t'],
                        'gid': msg['gid'],
                        'mid': msg['mid']
                    }
                )
            except MessageIdInvalid:
                sent_msg.delete_one(
                    {
                        't': msg['t'],
                        'gid': msg['gid'],
                        'mid': msg['mid']
                    }
                )
                continue
            except MessageDeleteForbidden:
                sent_msg.delete_one(
                    {
                        't': msg['t'],
                        'gid': msg['gid'],
                        'mid': msg['mid']
                    }
                )
                # print(f'Cannot delete msg {msg["mid"]} in chat {msg["gid"]} - MessageDeleteForbidden')
                continue
            except ChannelPrivate:
                sent_msg.delete_one(
                    {
                        't': msg['t'],
                        'gid': msg['gid'],
                        'mid': msg['mid']
                    }
                )
                # print(f'Cannot delete msg {msg["mid"]} in chat {msg["gid"]} - ChannelPrivate')
                continue
