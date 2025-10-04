from pyrogram import Client, filters
from pyrogram.types.messages_and_media.message import Message
from pyrogram.errors.exceptions.forbidden_403 import MessageDeleteForbidden
from pyrogram.enums.message_entity_type import MessageEntityType
from plugins.constants import Constants
from unidecode import unidecode
import cv2
import pytesseract
import os
import re

# get grayscale image
def get_grayscale(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
# noise removal
def remove_noise(image):
    return cv2.medianBlur(image, 5)
#thresholding
def thresholding(image):
    return cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

class BotStatus:
    is_enabled = 1

@Client.on_message((filters.chat(Constants.scam_checking_groups)) & ~filters.user(Constants.admin_id), group=-1)
@Client.on_edited_message((filters.chat(Constants.scam_checking_groups)) & ~filters.user(Constants.admin_id), group=-1)
def delete_message(client: Client, message: Message):
    print('delete_message')
    if BotStatus.is_enabled:
        # print(message.chat.username)
        try:
            fullname = ' '.join(
                (
                    str(message.from_user.first_name),
                    str(message.from_user.last_name if message.from_user.last_name is not None else '')
                )
            )
            for ch in Constants.banned_characters:
                fullname = fullname.replace(ch, '')
            fullname = ''.join(ch for ch in unidecode(fullname).lower() if ch in Constants.allowed_characters)
            fullname = ' '.join(fullname.split())
            # print(f'{message.chat.username} - {fullname}')
            try:
                for word in Constants.banned_words_in_name:
                    if word in fullname:
                        message.delete()
                        print(f'(name: {word} in {fullname}) {message.chat.username} - {message.from_user.first_name} {message.from_user.last_name or ""} - {message.text}')
                        message.stop_propagation()
                        return
                if message.photo:
                    filename = client.download_media(message)
                    if filename:
                        image = cv2.imread(filename)
                        noise_removed = remove_noise(image)
                        gray = get_grayscale(noise_removed)
                        thresh = thresholding(gray)
                        custom_config = r'--oem 3 --psm 6'
                        try:
                            text = pytesseract.image_to_string(thresh, lang='vie', config=custom_config, timeout=60).replace('\n', ' ')
                        except RuntimeError:
                            print(f'(OCR error: Could not complete reading image) {message.chat.username} - {message.from_user.first_name} {message.from_user.last_name or ""}')
                            text = ''
                        text = ''.join(ch for ch in unidecode(text.lower()).lower() if ch in Constants.allowed_characters)
                        text = ' '.join(text.split())
                        for phrase in Constants.banned_words_in_text:
                            if phrase in text:
                                for wl in Constants.whitelisted_words_in_text:
                                    if wl in text:
                                        return
                                message.delete()
                                print(f'(OCR: {phrase}) {message.chat.username} - {message.from_user.first_name} {message.from_user.last_name or ""} - OCR: {text}')
                                os.remove(filename)
                                message.stop_propagation()
                                return
                        os.remove(filename)
                if message.text:
                    text = ''.join(ch for ch in unidecode(message.text.lower()).lower() if ch in Constants.allowed_characters)
                    text = ' '.join(text.split())
                    for phrase in Constants.banned_words_in_text:
                        if phrase in text:
                            for wl in Constants.whitelisted_words_in_text:
                                if wl in text:
                                    return
                            message.delete()
                            print(f'(text: {phrase}) {message.chat.username} - {message.from_user.first_name} {message.from_user.last_name or ""} - {message.text}')
                            message.stop_propagation()
                            return
                    for regex_pattern in Constants.regex_rules:
                        
                        # whitelist regex Gem Insights
                        if message.chat.id == -1001340108780:
                            return
                        
                        if re.match(regex_pattern, text):
                            message.delete()
                            print(f'(regex: {regex_pattern}) {message.chat.username} - {message.from_user.first_name} {message.from_user.last_name or ""} - {message.text}')
                            message.stop_propagation()
                            return
                elif message.caption:
                    caption = ''.join(ch for ch in unidecode(message.caption.lower()).lower() if ch in Constants.allowed_characters)
                    caption = ' '.join(caption.split())
                    for phrase in Constants.banned_words_in_text:
                        if phrase in caption:
                            for wl in Constants.whitelisted_words_in_text:
                                if wl in caption:
                                    return
                            message.delete()
                            message.stop_propagation()
                            print(f'(caption: {phrase}) {message.chat.username} - {message.from_user.first_name} {message.from_user.last_name or ""} - {message.caption}')
                            return
                    for regex_pattern in Constants.regex_rules:
                        
                        # whitelist regex Gem Insights
                        if message.chat.id == -1001340108780:
                            return
                        
                        if re.match(regex_pattern, caption):
                            message.delete()
                            print(f'(caption regex: {regex_pattern}) {message.chat.username} - {message.from_user.first_name} {message.from_user.last_name or ""} - {message.caption}')
                            message.stop_propagation()
                            return
            except MessageDeleteForbidden:
                print(f'ERROR: Cannot delete this message: {message.chat.username} - {message.from_user.first_name} {message.from_user.last_name or ""} - {message.text}')
        except AttributeError:
            return
    message.continue_propagation()

# eth_address_pattern = re.compile(r'0x[a-fA-F0-9]{40}')
@Client.on_message(
    (filters.text | filters.caption)
    & filters.chat('vietnamtradecoin')
    & ~filters.user(Constants.admin_id)
    & ~filters.linked_channel,
    group=1
)
@Client.on_edited_message(
    (filters.text | filters.caption)
    & filters.chat('vietnamtradecoin')
    & ~filters.user(Constants.admin_id)
    & ~filters.linked_channel,
    group=1
)
def delete_filtered_content(_, message: Message):
    print('delete_filtered_content')
    if not BotStatus.is_enabled:
        return
    # text = message.text or message.caption
    # if re.match(eth_address_pattern, text):
    #     print(f'')
    #     message.delete()
    #     return
    banned_entities = (
        MessageEntityType.BOT_COMMAND,
        MessageEntityType.TEXT_LINK,
        MessageEntityType.URL
    )
    entities = message.entities if message.text else message.caption_entities
    if entities:
        for entity in entities:
            if entity.type in banned_entities:
                message.delete()
                return

@Client.on_message(
    filters.text
    & filters.chat(Constants.admin_list)
)
def change_bot_status(_, message: Message):
    print('change_bot_status')
    if message.text in ('on', 'On'):
        BotStatus.is_enabled = 1
        message.reply('Scam Detector enabled!')
        message.stop_propagation()
    elif message.text in ('off', 'Off'):
        BotStatus.is_enabled = 0
        message.reply('Scam Detector disabled!')
        message.stop_propagation()
    message.continue_propagation()