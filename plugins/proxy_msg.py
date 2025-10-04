from pyrogram import Client, filters
from pyrogram.types.messages_and_media.message import Message
import re

# !sendto @group_username|GroupID
# @Client.on_message(filters.command('sendto', '!') & filters.chat('WiIIiamm'), group=3)
def c_sendto(client: Client, message: Message):
    if len(message.command) != 2 or not message.reply_to_message:
        message.reply(
            'Wrong command format:\n'
            '\n'
            'Reply to the message and use <code>!sendto (@group_username or GroupID)</code>'
        )
        return
    try:
        g_id = client.get_chat(message.command[1]).id
    except:
        message.reply(f'Group not found, please try again.')
    #     return
    # if Role.has_permission(message.from_user.id, g_id, Constant.CAN_SEND_MSG_AS_BOT):
    copied_message = message.reply_to_message.copy(g_id)
    message.reply(
        f'Message sent: {copied_message.link}',
        disable_web_page_preview=True
    )
    # else:
    #     message.reply(
    #         'You are not authorized to use this command.'
    #     )


# !replyto (link to message)
# @Client.on_message(filters.command('replyto', '!') & filters.chat('WiIIiamm'), group=3)
def c_replyto(client: Client, message: Message):
    if len(message.command) != 2:
        message.reply(
            'Wrong command format:\n'
            '\n'
            '<code>!replyto (@group_username or GroupID)</code>'
        )
        return
    # https://t.me/margin_atm/1921282
    x = re.search(r'^https:\/\/t\.me\/([\w]+)\/([\d]+)$', message.command[1], re.I)
    if x:
        group_username = x.group(1)
        reply_to_message_id = int(x.group(2))
    else:
        x = re.search(r'^https:\/\/t\.me\/c\/([\w]+)\/([\d]+)$', message.command[1], re.I)
        if x:
            group_username = int(f'-100{x.group(1)}')
            reply_to_message_id = int(x.group(2))
        else:
            group_username = ''
            reply_to_message_id = 0
    try:
        g_id = client.get_chat(group_username).id
    except:
        message.reply(f'Group not found, please try again.')
        return
    # if Role.has_permission(message.from_user.id, g_id, Constant.CAN_SEND_MSG_AS_BOT):
    copied_message = message.reply_to_message.copy(
        g_id,
        reply_to_message_id=reply_to_message_id
    )
    message.reply(
        f'Message sent: {copied_message.link}',
        disable_web_page_preview=True
    )
    # else:
    #     message.reply(
    #         'You are not authorized to use this command.'
    #     )