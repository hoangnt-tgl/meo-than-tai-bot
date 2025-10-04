from pyrogram.types.messages_and_media.message import Message


async def reply(message: Message, text='', photo=None, markup=None):
    try:
        reply_to_msg_id = message.reply_to_message.id
    except AttributeError:
        reply_to_msg_id = message.id

    if photo:
        await message.reply_photo(
            photo=photo,
            caption=text,
            reply_to_message_id=reply_to_msg_id,
            reply_markup=markup
        )
    else:
        await message.reply(
            text=text,
            reply_to_message_id=reply_to_msg_id,
            disable_web_page_preview=True,
            reply_markup=markup
        )