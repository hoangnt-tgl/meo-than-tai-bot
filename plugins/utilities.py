from pyrogram import Client, filters
from pyrogram.types import Message, InlineQuery, InlineKeyboardMarkup, InlineKeyboardButton, InlineQueryResultArticle, InputTextMessageContent
from pyrogram.errors.exceptions import ChatWriteForbidden, ButtonUrlInvalid, MessageDeleteForbidden, PeerIdInvalid
from pyrogram.enums.chat_member_status import ChatMemberStatus
from pyrogram.enums import ParseMode
from plugins.constants import Constants
from pymongo import MongoClient
import re
import time, string
# import random

print('FUNC UNITILS')

client = MongoClient('mongodb://localhost:27017/')
db = client.tcvn
tagme_enabled_groups = db['tcvn_bot_tagme_enabled_groups']
tagme_users_list = db['tcvn_bot_tagme_users_list']
sent_msg = db['tcvn_bot_sent_msg']

# @Client.on_message(
    # filters.command('addbutton', '!')
    # & filters.chat([
        # 1319663684, #'naomi_nguyen',
        # 1506514555, #'tcvnbott',
        # 794891926, #'wiiiiamm',
    # ])
# )
def add_button(client: Client, message: Message):
    if len(message.command) < 4:
        message.reply(
            'Wrong command format:\n'
            '\n'
            '<code>!addbutton link_to_post button_link button_text</code>'
        )
        return
    
    x = re.search(r'^https:\/\/t\.me\/([\w]+)\/([\d]+)$', message.command[1], re.I)
    if x:
        channel_identifier = x.group(1)
        post_id = int(x.group(2))
    else:
        x = re.search(r'^https:\/\/t\.me\/c\/([\w]+)\/([\d]+)$', message.command[1], re.I)
        if x:
            channel_identifier = int('-100' + str(x.group(1)))
            post_id = int(x.group(2))
            # print(f'channel_identifier: {channel_identifier}, post_id: {post_id}')
        else:
            message.reply('Invalid link to post, please try again.')
            return
    try:
        channel_id = client.get_chat(channel_identifier).id
    except:
        message.reply(f'Channel not found, please try again.')
        return
    
    button_url = message.command[2] if message.command[2] != '.' else ''
    button_text = ' '.join(message.command[3:]) if message.command[3] != '.' else ''

    try:
        client.edit_message_reply_markup(
            chat_id=channel_id,
            message_id=post_id,
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(text=button_text, url=button_url)]]) if button_text != '' else ''
        )
    except ChatWriteForbidden:
        message.reply('Sorry, I don\'t have permission in this channel. Contact the owner of the channel to add me as an admin with the appropriate permissions and try again.')
        return
    except ButtonUrlInvalid:
        message.reply('Button URL invalid, please try again.')
        return
    message.reply('Post button edited.')






@Client.on_message(
    filters.command('tagall', '!') & filters.group & ~filters.linked_channel,
    group=3
)
def enable_tagall(_, message: Message):
    print('enable_tagall')
    if message.from_user.id not in Constants.mod_id:
        message.delete()
        return
    if tagme_enabled_groups.find_one({'gid': message.chat.id}):
        message.reply('This group is already allowed to be mentioned all.')
        return
    tagme_enabled_groups.insert_one(
        {
            'gid': message.chat.id
        }
    )
    message.reply('Enabled mentioning all members. Please note that if the group contains more than 50 members, individuals must register for themselves by using the command <code>!tagme</code>.')
    

@Client.on_message(
    filters.command('tagme', '!') & filters.group & ~filters.linked_channel,
    group=3
)
def register_tagme(_, message: Message):
    print('register_tagme')
    if not tagme_enabled_groups.find_one({'gid': message.chat.id}):
        return
    
    user = tagme_users_list.find_one(
        {
            'uid': message.from_user.id,
            'gid': message.chat.id
        }
    )
    if user:
        m = message.reply('You are already registered.')
        t = int(time.time())
        sent_msg.insert_many(
            [
                {
                    't': t,
                    'gid': message.chat.id,
                    'mid': message.message_id
                },
                {
                    't': t,
                    'gid': message.chat.id,
                    'mid': m.message_id
                },
            ]
        )
        return
    tagme_users_list.insert_one(
        {
            'uid': message.from_user.id,
            'gid': message.chat.id
        }
    )
    m = message.reply('Registered!')
    t = int(time.time())
    sent_msg.insert_many(
        [
            {
                't': t,
                'gid': message.chat.id,
                'mid': message.message_id
            },
            {
                't': t,
                'gid': message.chat.id,
                'mid': m.message_id
            },
        ]
    )


@Client.on_message(
    filters.command('all', '@') & filters.group & ~filters.linked_channel,
    group=3
)
def invisible_mention(client: Client, message: Message):
    print('invisible_mention')
    if not tagme_enabled_groups.find_one({'gid': message.chat.id}):
        return
    if client.get_chat_members_count(message.chat.id) <= 500:
        member_list = client.get_chat_members(message.chat.id)
        members = []
        for m in member_list:
            members.append(m.user.id)
    else:
        member_list = tagme_users_list.find()
        members = []
        for m in member_list:
            if m['gid'] == message.chat.id:
                members.append(m['uid'])
    mentions = ''
    for m in members:
        mentions += f'<a href="tg://user?id={m}">⁠</a>'
    
    message.reply(f'🔔{mentions} Mentioned all.')

print(Constants.targetted_groups)
@Client.on_message(
    filters.new_chat_members
)
def clean_new_member_service_msg(_, message: Message):
    chat_id = message.chat.id
    print('clean_new_member_service_msg', chat_id)
    for new_member in message.new_chat_members:
        print('clean_new_member_service_msg new_member', new_member)
    if chat_id in Constants.welcome_targetted_groups:
        for new_member in message.new_chat_members:
            if new_member.username:
                username_mention = f"@{new_member.username}"
            else:
                username_mention = new_member.first_name if new_member.first_name else "bạn"

            welcome_text = (
                f"👋 <b>Chào mừng {username_mention} gia nhập giới tinh hoa TradeCoinVN</b>\n\n"
                "‼️ Admin không nhắn tin trước và không yêu cầu chuyển tiền, hãy cảnh giác với lừa đảo!\n\n"
                "🌐 <a href='https://link3.to/tradecoinvn'>Hệ thống kênh Social Media TradeCoinVN</a>\n"
                "Tất cả nhận định là chia sẻ cá nhân, không phải lời khuyên hay quảng cáo. Chỉ dùng để tham khảo"

            )
            keyboard = InlineKeyboardMarkup(
                [
                    [
                        InlineKeyboardButton(
                            text="🔹Tham gia Premium Miễn Phí🔹",
                            url="https://t.me/margintradingTCVN/12736"
                        )
                    ]
                ]
            )
            m = message.reply_text(text=welcome_text, parse_mode=ParseMode.HTML, reply_markup=keyboard, disable_web_page_preview=True)
            t = int(time.time())
            sent_msg.insert_many(
            [
                {
                    't': t,
                    'gid': chat_id,
                    'mid': m.reply_to_message_id
                },
                {
                    't': t,
                    'gid': chat_id,
                    'mid': m.id
                },
            ]
        )
    else:
        try:
            message.delete()
        except MessageDeleteForbidden:
            pass



# def divide_chunks(l, n):
#     # looping till length l
#     for i in range(0, len(l), n):
#         yield l[i:i + n]

# @Client.on_message(
#     filters.command('randomize_player', '!') & filters.user(Constants.admin_list),
#     group=3
# )
# def randomize_player(_, message: Message):
#     # has_mention = all([f for f in message.entities if f.type == MessageEntityType.MENTION or f.type == MessageEntityType.TEXT_MENTION])
    
#     # if not has_mention:
#     #     message.reply('Must contain at least one mention.')
#     #     return
    
#     player_list = message.text.split('\n')[1:]
#     amount_in_chunk = int(message.command[1])
#     random.shuffle(player_list)
    
#     result = list(divide_chunks(player_list, amount_in_chunk))
#     p = '\n'.join(result)
#     text = f'''
# Randomized list below:

# {p}
# '''

#     message.reply(text)

WHALE_CHAT_GROUP_ID = -1001721376389
TWITTER_MONITOR_CHANNEL_ID = -1001362022174

# @Client.on_message(
    # filters.new_chat_members & filters.chat(TWITTER_MONITOR_CHANNEL_ID)
# )
# def check_new_member_in_required_group(client: Client, message: Message):
    # print('check_new_member_in_required_group')
    # chat_member = client.get_chat_member(
        # chat_id=WHALE_CHAT_GROUP_ID,
        # user_id=message.from_user.id
    # )
    # if not chat_member or chat_member.status == ChatMemberStatus.LEFT or chat_member.status == ChatMemberStatus.BANNED:
        # client.ban_chat_member(
            # chat_id=TWITTER_MONITOR_CHANNEL_ID,
            # user_id=message.from_user.id
        # )
        # print(f'{message.from_user.first_name} {message.from_user.last_name} ({message.from_user.id}) unsuccessfully attempted to join Twitter Sniper.')
    # print('check_new_member_in_required_group end')

@Client.on_message(filters.command('uid', ['.', '!']) & filters.private)
def get_uid_list(client: Client, message: Message):
    print('get_uid_list start')
    if len(message.command) < 2:
        message.reply('Invalid params, try again:\n<pre>!uid uid1 @username2 uid3 @username4 @us</pre>')
        return
    elif len(message.command) > 201:
        message.reply('You can only get 200 users at once, please try again.')
        return
    
    valid_query = []
    invalid_query = []
    for q in message.command[1:]:
        try:
            valid_query.append(client.get_users(int(q)))
        except PeerIdInvalid:
            invalid_query.append(q)
            continue
        except ValueError:
            valid_characters = string.ascii_letters + string.digits + '@_'
            for char in q:
                if char not in valid_characters:
                    invalid_query.append(q)
                    continue
            valid_query.append(client.get_users(q))
        
    
    return_string = '<pre>Telegram UID - Username</pre>'
    for user in valid_query:
        return_string += f'<pre>{user.id:>12} - {user.username}</pre>\n'
    
    return_string += '\nInvalid queries: <pre>' if len(invalid_query) != 0 else ''
    for q in invalid_query:
        return_string += f'{q}'
    return_string += '</pre>'
    
    message.reply(return_string)


