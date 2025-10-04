# from pyrogram import Client, filters
# from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery, ReplyKeyboardMarkup, ReplyKeyboardRemove, KeyboardButton, Location
# from pyrogram.errors.exceptions import ChatWriteForbidden, ButtonUrlInvalid, MessageDeleteForbidden, PeerIdInvalid, MessageIdInvalid, MessageIdsEmpty, MessageAuthorRequired
# from plugins.constants import Constants
# from shapely.geometry import Point
# import requests

# GROUP_ID_TO_NOTIFY = Constants.door_access.get('group', '')

# IFTTT_KEY = Constants.door_access.get('IFTTT_KEY', '')
# IFTTT_EVENT_NAME = Constants.door_access.get('IFTTT_EVENT_NAME', '')
# IFTTT_ENDPOINT = f'https://maker.ifttt.com/trigger/{IFTTT_EVENT_NAME}/with/key/{IFTTT_KEY}'

# DISTANCE = Constants.door_access.get('distance', '')
# lat = Constants.door_access.get('location', [])[0]
# lng = Constants.door_access.get('location', [])[1]
# TCVN_OFFICE_LOCATION = Point(lat, lng).buffer(DISTANCE)
# BOT_USERNAME = Constants.bot_username

# class TempMsg:
    # sent_msg_list = {}

# @Client.on_message(
    # filters.chat(GROUP_ID_TO_NOTIFY)
    # & filters.command('open', ['!', '.'])
# )
# def door_open_confirmation(_, message: Message):
    # markup = InlineKeyboardMarkup(
        # [
            # [
                # InlineKeyboardButton(
                    # '✅',
                    # url=f'https://t.me/{BOT_USERNAME}?start=open_tcvn_office_door_verify_location-{message.id+1}'
                # ),
                # InlineKeyboardButton(
                    # '❌',
                    # callback_data='command_open_door_revoked'
                # ),
            # ],
        # ]
    # )
    # message.reply(
            # text=f'{"@"+message.from_user.username if message.from_user.username else message.from_user.mention}, xác nhận mở cửa?',
            # reply_markup=markup,
            # quote=False
        # )
    # message.delete()

# @Client.on_callback_query(filters.regex(f'^command_open_door_revoked$'))
# def command_open_door_revoked(_, query: CallbackQuery):
    # payload = f'''
# #revoked
# <b>{"@"+query.from_user.username if query.from_user.username else query.from_user.mention}</b> ⸱ #u{query.from_user.id}
# '''

    # query.edit_message_text(payload)
    # query.answer(
        # text='Successfully revoked!'
    # )

# @Client.on_message(
    # filters.private
    # & filters.regex(r'^\/start open_tcvn_office_door_verify_location-\d+$')
# )
# def prompt_for_location(_, message: Message):
    # markup = ReplyKeyboardMarkup(
            # [
                # [
                    # KeyboardButton(
                        # text='Hủy thao tác ❌',
                    # ),
                # ],
                # [
                    # KeyboardButton(
                        # text='Gửi vị trí 🌏',
                        # request_location=True
                    # ),
                # ],
            # ],
            # one_time_keyboard=True
        # )
    # message.reply(
            # text='Bạn có đang ở gần văn phòng không?',
            # reply_markup=markup
        # )

    # TempMsg.sent_msg_list[message.from_user.id] = int(message.text.split('-')[1])

# @Client.on_message(
    # filters.private
    # & filters.location
# )
# def verify_location(client: Client, message: Message):
    # if message.from_user.id not in TempMsg.sent_msg_list:
        # return

    # user_location = Point(
        # message.location.latitude,
        # message.location.longitude
    # )

    # if TCVN_OFFICE_LOCATION.contains(user_location):
        # requests.get(url=f'{IFTTT_ENDPOINT}?value1={message.from_user.username}&value2={message.from_user.id}')

        # payload = f'''
# #confirmed ✅
# <b>{"@"+message.from_user.username if message.from_user.username else message.from_user.mention}</b> ⸱ #u{message.from_user.id}
# '''
        # message.reply(
            # text='Xác minh thành công, đang mở cửa...',
            # reply_markup=ReplyKeyboardRemove()
        # )
    # else:
        # message.reply(
            # text='Vị trí hiện tại của bạn nằm ngoài khu vực cho phép.',
            # reply_markup=ReplyKeyboardRemove()
        # )
        # payload = f'''
# #denied ❌
# <b>{"@"+message.from_user.username if message.from_user.username else message.from_user.mention}</b> ⸱ #u{message.from_user.id}
# '''
    # try:
        # client.edit_message_text(
            # chat_id=GROUP_ID_TO_NOTIFY,
            # message_id=TempMsg.sent_msg_list.pop(message.from_user.id, None),
            # text=payload
        # )
    # except (MessageIdsEmpty, MessageIdInvalid, AttributeError):
        # client.send_message(
            # chat_id=GROUP_ID_TO_NOTIFY,
            # text=payload
        # )

# @Client.on_message(
    # filters.private
    # & filters.regex(r'^Hủy thao tác ❌$')
# )
# def cancel_verify_location(client: Client, message: Message):
    # if message.from_user.id not in TempMsg.sent_msg_list:
        # return

    # message.reply(
            # text='Đã hủy xác minh vị trí.',
            # reply_markup=ReplyKeyboardRemove()
        # )
    # payload = f'''
# #revoked
# <b>{"@"+message.from_user.username if message.from_user.username else message.from_user.mention}</b> ⸱ #u{message.from_user.id}
# '''
    # try:
        # client.edit_message_text(
            # chat_id=GROUP_ID_TO_NOTIFY,
            # message_id=TempMsg.sent_msg_list.pop(message.from_user.id, None),
            # text=payload
        # )
    # except (MessageIdsEmpty, MessageIdInvalid, AttributeError):
        # client.send_message(
            # chat_id=GROUP_ID_TO_NOTIFY,
            # text=payload
        # )
