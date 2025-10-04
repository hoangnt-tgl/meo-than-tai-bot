from pyrogram import Client
from pyrogram import enums
from plugins.constants import Constants

async def get_pinned_template(client: Client, channel_id: int):
    chat = await client.get_chat(channel_id)
    return chat.pinned_message

async def send_reminder_global(client: Client):
    template = await get_pinned_template(
        client,
        Constants.global_template_channel
    )
    if not template:
        return

    await client.copy_message(
        chat_id=Constants.scam_alert_group,
        from_chat_id=Constants.global_template_channel,
        message_id=template.id
    )

async def send_reminder_premium(client: Client):
    template = await get_pinned_template(
        client,
        Constants.premium_template_channel
    )
    if not template:
        return

    groups = Constants.reminder_multigroups_1
    for group in groups:
        await client.copy_message(
            chat_id=group,
            from_chat_id=Constants.premium_template_channel,
            message_id=template.id
        )