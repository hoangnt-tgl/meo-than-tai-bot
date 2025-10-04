from pyrogram import Client, filters
from pyrogram.types.messages_and_media.message import Message
from plugins.constants import Constants
from pyrogram.types.user_and_chats import ChatPermissions, ChatPrivileges, ChatMember
from pyrogram.errors.exceptions import UserAdminInvalid, PeerIdInvalid
from pyrogram.types.user_and_chats.chat import Chat
from pyrogram import enums
from pymongo import MongoClient
import re
import time
from datetime import datetime, timedelta

mongo_client = MongoClient('mongodb://localhost:27017/')
db = mongo_client.tcvn
# warn_list = db.warn_list
sent_msg = db.tcvn_bot_sent_msg
class Moderation():
    @staticmethod
    def mute(
        client: Client,
        g_id: int,
        target_u_id: int,
        target_u_mention: str,
        reason: str = 'n/a',
        duration: int = 60,
        reply_to_message_id = None,
    ) -> None:
        until_date = int(time.time()) + duration
        try:
            result = client.restrict_chat_member(
                chat_id=g_id,
                user_id=target_u_id,
                permissions=ChatPermissions(can_send_messages=False),
                until_date=until_date
            )
        except UserAdminInvalid:
            result = False
            client.send_message(
                chat_id=g_id,
                text=f'An error occurred when muting {target_u_mention}.',
            )
        if isinstance(result, Chat):
            until_date = time.strftime(
                r'%H:%M, %A, %B %d, %Y',
                time.localtime(until_date)
            )
            client.send_message(
                chat_id=g_id,
                text=(
                    f'<b>{target_u_mention}</b> is muted for {duration} seconds until {until_date}.\n'
                    '\n'
                    f'Reason: <i>{reason}</i>'
                ),
                reply_to_message_id=reply_to_message_id
            )
    
    # @staticmethod
    # def warn(
    #     client: Client,
    #     g_id: int,
    #     g_username: str,
    #     actor_u_id: int,
    #     actor_u_mention: str,
    #     target_u_id: int,
    #     target_u_mention: str,
    #     reason: str = 'n/a',
    #     reply_to_message_id = None,
    # ) -> None:
    #     if not warn_list.find_one({'u_id': message.from_user.id}):
    #         data = {
    #             'id': message.from_user.id,
    #             'conversation_state': WARNING_CONFIRMATION,
    #             'waiting_for_approval': []
    #         }
    #         users.insert_one(data)
        
    #     warned_times = int(
    #         Storage.db.hget(
    #             f'{Constant.REDIS_PREFIX}:{Constant.BOT_USERNAME}:{g_id}:warn_count',
    #             target_u_id
    #         ) or 0
    #     ) + 1
    #     Storage.db.hincrby(
    #         f'{Constant.REDIS_PREFIX}:{Constant.BOT_USERNAME}:{g_id}:warn_count',
    #         target_u_id,
    #         1
    #     )
    #     client.send_message(
    #         chat_id=g_id,
    #         text=(
    #             f'<b>{target_u_mention}</b> has been warned ({warned_times}/{Constant.WARN_THRESHOLD}).\n'
    #             '\n'
    #             f'Reason: <i>{reason}</i>'
    #         ),
    #         reply_to_message_id=reply_to_message_id
    #     )
    #     if warned_times >= Constant.WARN_THRESHOLD:
    #         Moderation.reset_warn(g_id, target_u_id)
    #         Moderation.mute(
    #             client=client,
    #             g_id=g_id,
    #             g_username=g_username,
    #             actor_u_id=actor_u_id,
    #             actor_u_mention=actor_u_mention,
    #             target_u_id=target_u_id,
    #             target_u_mention=target_u_mention,
    #             reason='Warn threshold reached',
    #             duration=Constant.WARN_PERIOD
    #         )
    
    # @staticmethod
    # def reset_warn(g_id: int, u_id: int) -> bool:
    #     try:
    #         Storage.db.hdel(
    #             f'{Constant.REDIS_PREFIX}:{Constant.BOT_USERNAME}:{g_id}:warn_count',
    #             u_id
    #         )
    #         return True
    #     except:
    #         return False



@Client.on_message(
    filters.command('banall', '!')
    & filters.chat(Constants.targetted_groups)
)
def ban_all(client: Client, message: Message):
    print("ban_all")
    if message.from_user.id not in Constants.mod_id:
        message.delete()
        return
    if not message.reply_to_message and len(message.command) != 2:
        message.reply('Please reply to any message to use this command.')
        message.delete()
        return
    if message.reply_to_message and message.reply_to_message.from_user.id in Constants.admin_id:
        message.delete()
        return
    
    try:
        u_id = int(message.command[1])
    except:
        u_id = message.reply_to_message.from_user.id
    
    group_list = ''
    for g_id in Constants.interban_groups_and_channels:
        try:
            chat_member = client.get_chat_member(
                chat_id=g_id,
                user_id=u_id
            )
            if chat_member and chat_member.status == enums.ChatMemberStatus.MEMBER:
                client.ban_chat_member(
                    chat_id=g_id,
                    user_id=u_id
                )
                group_list += f'- {client.get_chat(g_id).title}\n'
        except:
            continue
    mention = client.get_users(u_id).mention
    message.reply(f'Banned {mention} from the following place(s):\n\n<b>{group_list or "All groups of TCVN"}</b>', quote=False)
    message.delete()


# Remove messages sent from channel
# @Client.on_message(
    # filters.chat(Constants.interban_groups_and_channels)
    # & ~filters.user(Constants.admin_id)
    # & ~filters.linked_channel,
    # group=3
# )
def remove_msg_from_channel(_, message: Message):
    if message.sender_chat and not message.from_user and message.sender_chat.id not in Constants.linked_channels:
        print(f'(sent from channel) {message.chat.username} - {message.sender_chat.title} - {message.text}')
        message.delete()

# Permanently ban a user (alias: !b)
# !ban (@username|UserID) (reason)
@Client.on_message(filters.command(['ban', 'b'], '!') & filters.chat(Constants.targetted_groups))
def c_ban(client: Client, message: Message):
    print("c_ban")
    actor = message.chat.get_member(message.from_user.id)

    # Admin check
    if not (actor.privileges and actor.privileges.can_restrict_members):
        return
    
    if len(message.command) > 1 and message.reply_to_message:
        reason = ' '.join(message.command[1:])
        target = message.reply_to_message.from_user
        reply_to_message_id = message.reply_to_message.id
    elif len(message.command) > 2 and not message.reply_to_message:
        reason = ' '.join(message.command[2:])
        try:
            target = client.get_users(message.command[1])
        except:
            message.reply(
                'User not found, please try again.',
                False
            )
            return
        reply_to_message_id = None
    else:
        return
    try:
        success = message.chat.ban_member(int(target.id))
    except UserAdminInvalid:
        message.reply(
            f'An error occurred when banning {target.mention}.',
            reply_to_message_id=reply_to_message_id
        )
        return
    except AttributeError:
        pass
    if success:
        message.reply(
            f'{target.mention} is permanently banned.\n'
            f'Reason: <i>{reason}</i>',
            reply_to_message_id=reply_to_message_id
        )
        try:
            success.delete()
        except AttributeError:
            pass


# Unban a user (alias: !ub)
# !unban (@username|UserID)
@Client.on_message(filters.command(['unban', 'ub'], '!') & filters.chat(Constants.targetted_groups))
def c_unban(client: Client, message: Message):
    print("c_unban")
    actor = message.chat.get_member(message.from_user.id)

    # Admin check
    if not (actor.privileges and actor.privileges.can_restrict_members):
        return

    if len(message.command) == 1 and message.reply_to_message:
        reason = 'n/a'
        target = message.reply_to_message.from_user
        reply_to_message_id = message.reply_to_message.id
    elif len(message.command) == 2 and not message.reply_to_message:
        reason = 'n/a'
        try:
            target = client.get_users(message.command[1])
        except:
            message.reply(
                'User not found, please try again.',
                False
            )
            return
        reply_to_message_id = None
    
    try:
        success = message.chat.unban_member(int(target.id))
    except UserAdminInvalid:
        message.reply(
            f'An error occurred when unbanning {target.mention}.',
            False
        )
        return
    if success:
        message.reply(
            f'{target.mention} is unbanned.\n'
            f'Reason: <i>{reason}</i>',
            reply_to_message_id=reply_to_message_id
        )


# # Kick a user (alias: !k)
# # !kick (@username|UserID) (reason)
@Client.on_message(filters.command(['kick', 'k'], '!') & filters.group)
def c_kick(client: Client, message: Message):
    print("c_kick")
    if Role().has_permission(message.from_user.id, message.chat.id, 'CAN_KICK_USER'):
        if len(message.command) > 1 and message.reply_to_message:
            reason = ' '.join(message.command[1:])
            try:
                success = client.kick_chat_member(
                    chat_id=message.chat.id,
                    user_id=message.reply_to_message.from_user.id,
                    until_date=int(time.time() + 60)
                )
            except UserAdminInvalid:
                message.reply(
                    f'An error occurred when kicking {message.reply_to_message.from_user.mention}.',
                    False
                )
                return
            if success:
                message.reply(
                    f'{message.reply_to_message.from_user.mention} is kicked. They can rejoin after 1 minute.\n'
                    f'Reason: <i>{reason}</i>',
                    reply_to_message_id=message.reply_to_message.message_id
                )
                try:
                    success.delete()
                except AttributeError:
                    pass
                
        elif len(message.command) > 2 and not message.reply_to_message:
            reason = ' '.join(message.command[2:])
            try:
                user = client.get_users(message.command[1])
            except:
                message.reply(
                    'User not found, please try again.',
                    False
                )
                return
            try:
                success = client.kick_chat_member(
                    chat_id=message.chat.id,
                    user_id=user.id,
                    until_date=int(time.time() + 60)
                )
            except UserAdminInvalid:
                message.reply(
                    f'An error occurred when kicking {user.mention}.',
                    False
                )
                False
            if success:
                message.reply(
                    f'{user.mention} is kicked. They can rejoin after 1 minute.\n'
                    f'Reason: <i>{reason}</i>',
                    False
                )
                try:
                    success.delete()
                except AttributeError:
                    pass


# Mute a user by username or replying to the message (alias: !m)
# !mute (reason) -> defaults to 15 minutes
# !mute (time) (reason)
# !mute (@username|UserID) (reason) -> defaults to 15 minutes
# !mute (@username|UserID) (time) (reason)
@Client.on_message(filters.command(['mute', 'm'], '!') & filters.chat(Constants.targetted_groups))
def c_mute(client: Client, message: Message):
    print("c_mute")
    actor = message.chat.get_member(message.from_user.id)

    # Admin check
    if not (actor.privileges and actor.privileges.can_restrict_members):
        return
        
    if len(message.command) == 2 and message.reply_to_message:
        # period = Utility.get_seconds_from_regex(message.command[1])
        raw_period = message.command[1]
        # reason = ' '.join(message.command[2:]) or 'n/a'
        target = message.reply_to_message.from_user
        reply_to_message_id = message.reply_to_message.id
        # if not raw_period:
        #     period = int(15 * 60) # Defaults to 15 minutes
        #     reason = ' '.join(message.command[1:]) or 'n/a'
        #     if not reason:
        #         reason = 'n/a'
    elif len(message.command) == 3 and not message.reply_to_message:
        # period = Utility.get_seconds_from_regex(message.command[2])
        raw_period = message.command[2]
        # reason = ' '.join(message.command[3:]) or 'n/a'
        reply_to_message_id = None
        try:
            target = client.get_users(message.command[1])
        except:
            message.reply(
                'User not found, please try again.',
                False
            )
            return
        # if not raw_period:
        #     period = int(15 * 60) # Defaults to 15 minutes
        #     reason = ' '.join(message.command[2:])
        #     if not reason:
        #         reason = 'n/a'
    else:
        m = message.reply('Syntax error, please try again.')
        t = int(time.time())
        sent_msg.insert_many(
        [
            {
                't': t,
                'gid': message.chat.id,
                'mid': message.id,
            },
            {
                't': t,
                'gid': message.chat.id,
                'mid': m.id,
            },
        ]
    )
        return

    x = re.search(r'^(\d+)(m|h|d|w|y)$', raw_period, re.I)
    if x:
        number = int(x.group(1))
        unit = x.group(2).lower()
        if unit == 'm':
            period = number * 60
        elif unit == 'h':
            period = number * 60 * 60
        elif unit == 'd':
            period = number * 60 * 60 * 24
        elif unit == 'w':
            period = number * 60 * 60 * 24 * 7
        elif unit == 'y':
            period = number * 60 * 60 * 24 * 365
    else:
        period = 15 * 60 # defaults to 15 minutes

    until_date = datetime.now() + timedelta(seconds=period)
    try:
        result = message.chat.restrict_member(
            user_id=int(target.id),
            permissions=ChatPermissions(can_send_messages=False),
            until_date=until_date
        )
    except UserAdminInvalid:
        message.reply(
            f'An error occurred when muting {target.mention}.',
            False,
        )
        return
    except PeerIdInvalid:
        message.reply(
            f'An error occurred when muting {target.mention}.',
            False,
        )
        return
    if isinstance(result, Chat):
        until_date = until_date.strftime(r'%H:%M, %A, %B %d, %Y')
        message.reply(
            f'{target.mention} is muted for {period} seconds until {until_date}.\n',
            reply_to_message_id=reply_to_message_id
        )


# Unmute a user (alias: !um)
# !unmute
# !unmute (@username|UserID)
@Client.on_message(filters.command(['unmute', 'um'], '!') & filters.chat(Constants.targetted_groups))
def c_unmute(client: Client, message: Message):
    print("c_unmute")
    actor = message.chat.get_member(message.from_user.id)

    # Admin check
    if not (actor.privileges and actor.privileges.can_restrict_members):
        return
    
    if message.reply_to_message:
        reason = 'n/a'
        target = message.reply_to_message.from_user
        reply_to_message_id = message.reply_to_message.id
    elif len(message.command) == 2 and not message.reply_to_message:
        reason = 'n/a'
        try:
            target = client.get_users(message.command[1])
        except:
            message.reply(
                'User not found, please try again.',
                False
            )
            return
        reply_to_message_id = None
    
    
    try:
        result = message.chat.restrict_member(
            user_id=int(target.id),
            permissions=ChatPermissions(
                can_send_messages=True,
                can_send_media_messages=True,
            ),
        )
    except UserAdminInvalid:
        message.reply(
            f'An error occurred when unmuting {message.reply_to_message.from_user.mention}.',
            False
        )
        return
    if isinstance(result, Chat):
        message.reply(
            f'{target.mention} is unmuted.\n'
            f'Reason: <i>{reason}</i>',
            reply_to_message_id=reply_to_message_id
        )
