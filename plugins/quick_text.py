from pyrogram import Client, filters
from plugins.constants import Constants
from pyrogram.types.messages_and_media.message import Message
import re

exchange_list = {
    'biconomy': ('Biconomy', 'https://go.tradecoinvn.com/biconomy'),
    'binance': ('Binance', 'https://go.tradecoinvn.com/binance'),
    'bingx': ('BingX', 'https://go.tradecoinvn.com/bingx'),
    'bitflex': ('BitFlex', 'https://go.tradecoinvn.com/bitflex'),
    'bitget': ('Bitget', 'https://go.tradecoinvn.com/bitget'),
    'bitmart': ('BitMart', 'https://go.tradecoinvn.com/bitmart'),
    'bybit': ('Bybit', 'https://go.tradecoinvn.com/bybit'),
    'coinex': ('Coinex', 'https://go.tradecoinvn.com/coinex'),
    'coinstore': ('Coinstore', 'https://go.tradecoinvn.com/coinstore'),
    'cointiger': ('CoinTiger', 'https://go.tradecoinvn.com/cointiger'),
    'coinw': ('CoinW', 'https://go.tradecoinvn.com/coinw'),
    'coin98': ('Coin98 Wallet', 'C988KWHWCP'),
    'c98': ('Coin98 Wallet', 'C988KWHWCP'),
    'gains': ('gTrade', 'https://go.tradecoinvn.com/gains'),
    'gate': ('Gate', 'https://go.tradecoinvn.com/gate'),
    'hoo': ('Hoo', 'https://go.tradecoinvn.com/hoo'),
    'houbi': ('Huobi', 'https://go.tradecoinvn.com/huobi'),
    'huobi': ('Huobi', 'https://go.tradecoinvn.com/huobi'),
    'kucoin': ('KuCoin', 'https://go.tradecoinvn.com/kucoin'),
    'lbank': ('LBank', 'https://go.tradecoinvn.com/lbank'),
    'mexc': ('MEXC', 'https://go.tradecoinvn.com/mexc'),
    'mxc': ('MEXC', 'https://go.tradecoinvn.com/mexc'),
    'okx': ('OKX', 'https://go.tradecoinvn.com/okx'),
    'poloniex': ('Poloniex', 'https://go.tradecoinvn.com/poloniex'),
}
msg_form = 'Đăng kí tài khoản <b>{exchange}</b> của TradeCoinVN 👉&nbsp;<b><a href="{link}">TẠI&nbsp;ĐÂY</a></b>&nbsp;👈'
# sent_msg = {}

@Client.on_message(
    filters.command(list(exchange_list.keys()), '!')
    & (
        filters.chat(Constants.targetted_groups)
    )
)
def send_ref_link(_, message: Message):
    print('send_ref_link')
    msg = message.reply_to_message if message.reply_to_message else message
    if message.command[0].lower() in ('c98', 'coin98'):
        msg.reply(
            f'Mã giới thiệu <b>{exchange_list[message.command[0].lower()][0]}</b> của TradeCoinVN: <code>{exchange_list[message.command[0].lower()][1]}</code>',
            disable_web_page_preview=True,
            quote=True if message.reply_to_message else False
        )
    elif message.command[0].lower() == 'pre':
        msg.reply(
            f'{exchange_list[message.command[0].lower()][1]}',
            disable_web_page_preview=True,
            quote=True if message.reply_to_message else False
        )
    else:
        msg.reply(
            msg_form.format(
                exchange=exchange_list[message.command[0].lower()][0],
                link=exchange_list[message.command[0].lower()][1]
            ),
            disable_web_page_preview=True,
            quote=True if message.reply_to_message else False
        )
    # try:
    #     client.delete_messages(msg.chat.id, sent_msg[msg.chat.id])
    # except:
    #     pass
    # sent_msg[msg.chat.id] = reply_msg.message_id
    message.delete()
    
@Client.on_message(
    filters.regex(r'\b(premium|pre)\b', flags=re.IGNORECASE)  # Lọc từ khóa 'premium' hoặc 'pre'
    & filters.chat(Constants.targetted_groups)               # Chỉ áp dụng cho nhóm cụ thể
)
async def reply_to_keywords(client, message):
    await message.reply("""
🔹 <b>2 BƯỚC THAM GIA NHÓM PREMIUM MIỄN PHÍ 

1️⃣ Đăng ký tài khoản dưới TradeCoinVN <a href='https://t.me/margintradingTCVN/12736'>TẠI ĐÂY</a> 
2️⃣ Nhắn tin @TCVN_Support để được hướng dẫn tiếp </b> 

🚀 Uptrend rồi, còn chờ gì nữa mà không lên tàu ae ơi!
""", disable_web_page_preview=True)

# @Client.on_message(
    # filters.regex(r'\b(premium|pre|giai trade|giải trade)\b', flags=re.IGNORECASE)  # Lọc từ khóa 'premium' hoặc 'pre'
    # & filters.chat(Constants.targetted_groups)               # Chỉ áp dụng cho nhóm cụ thể
# )
# async def reply_to_keywords(client, message):
    # await message.reply("""
# 🔹 <b>TradeCoinVN đang diễn ra Giải Trade Độc Quyền, phần thưởng $20,000:

# 1️⃣ Đăng ký Bybit <a href='https://go.tradecoinvn.com/bybit'>https://go.tradecoinvn.com/bybit</a> 
# 2️⃣ Tham gia Giải Trade <a href='https://www.bybitglobal.com/vi-VN/trading-contest/game/?name=TCVN19986012025&period_id=2423&affiliate_id=19886'>TẠI ĐÂY</a> </b> 

# 🚀 Đừng quên inbox @TCVN_Support vào nhóm call kèo Miễn Phí
# """, disable_web_page_preview=True)