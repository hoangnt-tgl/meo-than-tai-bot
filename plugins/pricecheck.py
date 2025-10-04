from pyrogram import Client, filters
from pyrogram.types.messages_and_media.message import Message
from pyrogram.errors.exceptions import MessageEmpty
from pyrogram.types.bots_and_keyboards import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from pycoingecko import CoinGeckoAPI
from binance.spot import Spot # pip install binance-connector
from youtubesearchpython import VideosSearch
from plugins.constants import Constants
from tvDatafeed import TvDatafeed, Interval
from xml.etree import ElementTree
import re
import mplfinance as mpf
import pandas as pd
import pandas_ta as ta
import time
import requests
import logging
from pymongo import MongoClient
from datetime import datetime
from numpy import format_float_positional
logging.getLogger('tvDatafeed').setLevel(logging.CRITICAL)

class PriceCheck:
    cg = CoinGeckoAPI()
    id_list = cg.get_coins_list()
    # c_coin_list = {
    #     'aura': {
    #         'id': 'aura-network',
    #         'name': 'Aura Network'
    #     },
    #     'leo': {
    #         'id':'leo-token',
    #         'name':'LEO Token'
    #     },
    #     'thg': {
    #         'id':'thetan-arena',
    #         'name':'Thetan Arena'
    #     },
    #     'dc': {
    #         'id':'dogechain',
    #         'name':'Dogechain'
    #     },
    # }
    for coin in id_list:
        if (
            coin.get('symbol', '').lower() in Constants.coingecko_coin_list
            or 'Binance-Peg' in coin.get('name')
            or '-bsc' in coin.get('id')
        ):
            continue
        Constants.coingecko_coin_list[coin.get('symbol', '').lower()] = {
            'id': coin.get('id'),
            'name': coin.get('name')
        }
    
    mongodb_client = MongoClient('mongodb://localhost:27017/')
    db = mongodb_client.tcvn
    cooldown_timer = db['tcvn_bot_cooldown']
    sent_msg = db['tcvn_bot_sent_msg']

    bnb = Spot()
    #('PEDWHQFIjLuQMA3npOhzdw4fDbu2IAuLBjWHhIwF5Uo4bNQSNDX9WVBWeZHpK4WI', 'HiP4DWVk55n3pqOPQtVEWLCwHiiBrvm8cjxRWv2uKHGDW9UnWkDuSt5JdvkXUkBj')
    col_label = [
        'openTime', 'open', 'high', 'low', 'close', 'volume', 'closeTime', 'quoteAssetVolume', 'numberOfTrades',
        'takerBuyBaseVolume', 'takerBuyQuoteVolume', 'ignore'
    ]

    b_last_updated = 0
    b_usdt_list = {}
    b_busd_list = {}
    

    @staticmethod
    async def b_update_price():
        time_now = int(time.time())
        if time_now - PriceCheck.b_last_updated < 6:
            return
        try:
            exchange_info = PriceCheck.bnb.ticker_24hr()
        except requests.exceptions.ReadTimeout:
            return
        for s in exchange_info:
            if s['symbol'][-4:] == 'USDT':
                PriceCheck.b_usdt_list[s['symbol'][0:-4]] = {
                    'lastPrice': float(s['lastPrice']),
                    # 'priceChangePercentText': f'{float(s["priceChangePercent"]):+.1f}%{"🟢" if float(s["priceChangePercent"]) > 5 else "🔴" if float(s["priceChangePercent"]) > 5 else " "}',
                    'volume': float(s['volume']),
                    'priceChangePercent': float(s["priceChangePercent"])
                }
            elif s['symbol'][-4:] == 'BUSD':
                PriceCheck.b_busd_list[s['symbol'][0:-4]] = {
                    'lastPrice': float(s['lastPrice']),
                    # 'priceChangePercentText': f'{float(s["priceChangePercent"]):+.1f}%{"🟢" if float(s["priceChangePercent"]) > 5 else "🔴" if float(s["priceChangePercent"]) > 5 else " "}',
                    'volume': float(s["volume"]),
                    'priceChangePercent': float(s["priceChangePercent"])
                }
        PriceCheck.b_last_updated = time_now
    
    b_p2p_last_updated = 0
    b_usdt_vnd_rate = (0, 0)
    @staticmethod
    def b_p2p_update_price():
        time_now = int(time.time())
        if time_now - PriceCheck.b_p2p_last_updated < 6:
            return
        try:
            p1 = '{"page":1,"rows":1,"payTypes":[],"asset":"USDT","tradeType":"BUY","fiat":"VND","publisherType":null,"merchantCheck":false}'
            r1 = requests.post(
                url='https://c2c.binance.com/bapi/c2c/v2/friendly/c2c/adv/search',
                headers={'content-type': 'application/json'},
                data=p1
            )
            p2 = '{"page":1,"rows":1,"payTypes":[],"asset":"USDT","tradeType":"SELL","fiat":"VND","publisherType":null,"merchantCheck":false}'
            r2 = requests.post(
                url='https://c2c.binance.com/bapi/c2c/v2/friendly/c2c/adv/search',
                headers={'content-type': 'application/json'},
                data=p2
            )
            PriceCheck.b_usdt_vnd_rate = (int(r1.json()['data'][0]['adv']['price']), int(r2.json()['data'][0]['adv']['price']))
        except:
            pass
        PriceCheck.b_p2p_last_updated = time_now


    vcb_last_updated = 0
    vcb_usd_rate = (0, 0, 0)
    @staticmethod
    def vcb_update_rate():
        time_now = int(time.time())
        if time_now - PriceCheck.vcb_last_updated < 5*60:
            return
        r = requests.get('https://portal.vietcombank.com.vn/Usercontrols/TVPortal.TyGia/pXML.aspx')
        tree = ElementTree.fromstring(r.content)
        for child in tree:
            if child.get('CurrencyCode') == 'USD':
                usd_buy = int(child.get('Buy').replace(',', '').replace('.00', ''))
                usd_transfer = int(child.get('Transfer').replace(',', '').replace('.00', ''))
                usd_sell = int(child.get('Sell').replace(',', '').replace('.00', ''))
                PriceCheck.vcb_usd_rate = (usd_buy, usd_transfer, usd_sell)
        PriceCheck.vcb_last_updated = time_now




    # mihong_last_updated = 0
    # mihong_usd_rate = 0
    # @staticmethod
    # def mihong_update_rate():
    #     time_now = int(time.time())
    #     if time_now - PriceCheck.mihong_last_updated >= 5*60:
    #         while True:
    #             response = requests.get('https://mihong.vn/api/v1/currency/dateType?currency_code=USD&date_type=0').json()
    #             if response['success'] and response['data']:
    #                 break
    #             time.sleep(0.5)
    #         usd_sell = int(response['data'][1]['sell'])
    #         PriceCheck.mihong_usd_rate = usd_sell
    #         PriceCheck.mihong_last_updated = time_now
    
    tygiadola_last_updated = 0
    tygiadola_usd_rate = (0, 0)
    @staticmethod
    def tygiadola_update_rate():
        time_now = int(time.time())
        if time_now - PriceCheck.tygiadola_last_updated < 5*60:
            return
        while True:
            page = requests.get('https://tygiausd.org/')
            if page.status_code == 200:
                break
            time.sleep(0.5)
        content = page.text

        # print(content)
        match = re.search(
            pattern=r'USD chợ đen.*\n.*"text-right">(\d+,\d+).*\n.*"text-right">(\d+,\d+)',
            string=content,
        )
        
        try:
            result = [int(m.replace(',', '')) for m in match.groups()]
            PriceCheck.tygiadola_usd_rate = (result[0], result[1])
        except AttributeError:
            PriceCheck.tygiadola_usd_rate = (0, 0)
        PriceCheck.tygiadola_last_updated = time_now
    

    # TradingView-related constants
    interval_dict = {
        '1m': Interval.in_1_minute,
        '3m': Interval.in_3_minute,
        '5m': Interval.in_5_minute,
        '15m': Interval.in_15_minute,
        '30m': Interval.in_30_minute,
        '45m': Interval.in_45_minute,
        '1h': Interval.in_1_hour,
        '2h': Interval.in_2_hour,
        '3h': Interval.in_3_hour,
        '4h': Interval.in_4_hour,
        '1d': Interval.in_daily,
        '1w': Interval.in_weekly,
        'mm': Interval.in_monthly
    }

    ticker_list_str = '|'.join(list(Constants.tradingview_ticker_info.keys()))

@Client.on_callback_query(filters.regex(f'^keep_msg$'))
def keep_msg(_, query: CallbackQuery):
    print("keep_msg")
    message = query.message
    if query.from_user.id in Constants.admin_id:
        PriceCheck.sent_msg.delete_one(
            {
                'gid': message.chat.id,
                'mid': message.id
            }
        )
        query.edit_message_reply_markup()
        query.answer(
            text='Got it, will not delete this message ✅'
        )
    else:
        query.answer(
            text='Chỉ admin mới có thể giữ lại tin nhắn này ❌',
            show_alert=True
        )

@Client.on_message(
    filters.regex(f'^({PriceCheck.ticker_list_str}) (1m|3m|5m|15m|30m|45m|1h|2h|3h|4h|1d|1w|mm)$', 2) # 2 means re.I (ignore case)
    # & filters.chat(Constants.targetted_groups)
)
async def c_tradingview_check(_, message: Message):
    print("c_tradingview_check")
    if message.from_user.id in Constants.admin_id:
        pass
    elif message.chat.id not in Constants.targetted_groups:
        message.continue_propagation()
        return
    else: # message.from_user.id not in Constants.admin_id:
        user = PriceCheck.cooldown_timer.find_one(
            {
                'uid': message.from_user.id,
                'gid': message.chat.id
            }
        )
        if user:
            await message.delete()
            return
    parsed_ticker = message.matches[0].group(1).lower()
    parsed_interval = message.matches[0].group(2).lower()
    tv = TvDatafeed()
    Constants.tradingview_ticker_info[parsed_ticker]['symbol']
    try:
        df = tv.get_hist(
            symbol=Constants.tradingview_ticker_info[parsed_ticker]['symbol'],
            exchange=Constants.tradingview_ticker_info[parsed_ticker]['exchange'],
            interval=PriceCheck.interval_dict[parsed_interval],
            n_bars=500
        )
    except TimeoutError:
        m = await message.reply('An error occurred, please try again')
        if message.chat.username in Constants.scam_checking_groups or message.chat.id in Constants.scam_checking_groups:
            PriceCheck.cooldown_timer.insert_one(
                {
                    'createdAt': datetime.utcnow(),
                    'uid': message.from_user.id,
                    'gid': message.chat.id
                }
            )
        t = int(time.time())
        PriceCheck.sent_msg.insert_many(
            [
                {
                    't': t,
                    'gid': message.chat.id,
                    'mid': message.id
                },
                {
                    't': t,
                    'gid': message.chat.id,
                    'mid': m.id
                },
            ]
        )
        return
    y_min = min(df['low'][375:])*0.9975
    y_max = max(df['high'][375:])*1.0025
    mpf.plot(
        df,
        type='candle',
        style='yahoo',
        title=dict(
            title=f'{Constants.tradingview_ticker_info[parsed_ticker]["name"]} - {parsed_interval}',
            x=0.1175,
            y=0.945,
            ha='left',
        ),
        figscale=2.5,
        volume=False,
        tight_layout=True,
        ylabel='',
        ylabel_lower='',
        xrotation=0,
        addplot=[
            # mpf.make_addplot(ta.ema(df['close'], 7), panel=0),
            mpf.make_addplot(ta.ema(df['close'], 34), panel=0),
            # mpf.make_addplot(ta.ema(df['close'], 50), panel=0),
            mpf.make_addplot(ta.ema(df['close'], 89), panel=0),
            mpf.make_addplot(ta.ema(df['close'], 200), panel=0),
            mpf.make_addplot(ta.rsi(df['close'], 14), panel=1),
            mpf.make_addplot(ta.kdj(df['high'], df['low'], df['close']), panel=2),
        ],
        panel_ratios=(3,1),
        xlim=[375, 510],
        ylim=[y_min, y_max],
        savefig='chart/fig1.jpg'
    )
    try:
        reply_to_msg_id = message.reply_to_message.id
        should_del_msg = True
    except AttributeError:
        reply_to_msg_id = message.id
        should_del_msg = False
    markup = InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton(
                        '✅',
                        callback_data=f'keep_msg'
                    ),
                ],
            ]
        )
    m = await message.reply_photo(
        photo='chart/fig1.jpg',
        caption=f'<code>{Constants.tradingview_ticker_info[parsed_ticker]["name"]} = {df.iloc[-1]["close"]:.3f}</code>',
        reply_to_message_id=reply_to_msg_id,
        reply_markup=markup
    )
    if should_del_msg:
        await message.delete()
    if message.chat.username in Constants.scam_checking_groups or message.chat.id in Constants.scam_checking_groups:
        PriceCheck.cooldown_timer.insert_one(
            {
                'createdAt': datetime.utcnow(),
                'uid': message.from_user.id,
                'gid': message.chat.id
            }
        )
    t = int(time.time())
    PriceCheck.sent_msg.insert_many(
        [
            {
                't': t,
                'gid': message.chat.id,
                'mid': message.id
            },
            {
                't': t,
                'gid': message.chat.id,
                'mid': m.id
            },
        ]
    )


@Client.on_message(
    filters.command('c', ['', '/'])
    # & filters.chat(Constants.targetted_groups)
)
async def c_get_chart(_, message: Message):
    print("c_get_chart")
    if message.from_user.id in Constants.admin_id:
        pass
    elif message.chat.id not in Constants.targetted_groups:
        message.continue_propagation()
        return
    else: # message.from_user.id not in Constants.admin_id:
        user = PriceCheck.cooldown_timer.find_one(
            {
                'uid': message.from_user.id,
                'gid': message.chat.id
            }
        )
        if user:
            await message.delete()
            return
    await PriceCheck.b_update_price()
    if (
        len(message.command[1:]) == 2
        and (message.command[1].upper() in PriceCheck.b_usdt_list or message.command[1].upper() in PriceCheck.b_busd_list)
        and message.command[2].lower() in '1m 3m 5m 15m 30m 1h 2h 4h 6h 8h 12h 1d 3d 1w mm'
    ):
        symbol = message.command[1].upper()
        symbol += 'USDT' if symbol in PriceCheck.b_usdt_list else 'BUSD'
        interval = message.command[2].lower() if message.command[2].lower() != 'mm' else '1M'

        data = PriceCheck.bnb.klines(symbol=symbol, interval=interval, limit=500)
        df = pd.DataFrame(data, columns=PriceCheck.col_label)
        df['openTime'] = pd.to_datetime(df['openTime'], utc=True, unit='ms').dt.tz_convert('Asia/Ho_Chi_Minh')
        df.index = pd.DatetimeIndex(df['openTime'])
        df.drop(['openTime', 'closeTime', 'quoteAssetVolume', 'numberOfTrades', 'takerBuyBaseVolume', 'takerBuyQuoteVolume', 'ignore'], axis=1, inplace=True)
        df['open'] = pd.to_numeric(df['open'])
        df['high'] = pd.to_numeric(df['high'])
        df['low'] = pd.to_numeric(df['low'])
        df['close'] = pd.to_numeric(df['close'])
        df['volume'] = pd.to_numeric(df['volume'])

        y_min = min(df['low'][375:])*0.9975
        y_max = max(df['high'][375:])*1.0025
        vol_min = min(df['volume'][375:])*0.9975
        vol_max = max(df['volume'][375:])*1.1
        fig, axlist = mpf.plot(
            df,
            type='candle',
            style='yahoo',
            title=dict(
                title=f'{symbol} - {interval}',
                x=0.1175,
                y=0.945,
                ha='left',
            ),
            figscale=2.5,
            volume=True,
            tight_layout=True,
            ylabel='',
            ylabel_lower='',
            xrotation=0,
            addplot=[
                # mpf.make_addplot(ta.ema(df['close'], 7), panel=0),
                mpf.make_addplot(ta.ema(df['close'], 34), panel=0),
                # mpf.make_addplot(ta.ema(df['close'], 50), panel=0),
                mpf.make_addplot(ta.ema(df['close'], 89), panel=0),
                mpf.make_addplot(ta.ema(df['close'], 200), panel=0),
                mpf.make_addplot(ta.rsi(df['close'], 14), panel=2),
                mpf.make_addplot(ta.kdj(df['high'], df['low'], df['close']), panel=3),
            ],
            panel_ratios=(3,1),
            xlim=[375, 510],
            ylim=[y_min, y_max],
            returnfig=True,
            # savefig='chart/fig2.jpg'
        )
        axlist[2].set_ylim(vol_min, vol_max)
        fig.savefig('chart/fig2.jpg', bbox_inches='tight')
        try:
            reply_to_msg_id = message.reply_to_message.id
            should_del_msg = True
        except AttributeError:
            reply_to_msg_id = message.id
            should_del_msg = False
        markup = InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton(
                        '✅',
                        callback_data=f'keep_msg'
                    ),
                ],
            ]
        )
        m = await message.reply_photo(
            photo='chart/fig2.jpg',
            caption=f'<code>{symbol} = {df.iloc[-1]["close"]}</code>',
            reply_to_message_id=reply_to_msg_id,
            reply_markup=markup
        )
        if should_del_msg:
            await message.delete()
        if message.chat.username in Constants.scam_checking_groups or message.chat.id in Constants.scam_checking_groups:
            PriceCheck.cooldown_timer.insert_one(
                {
                    'createdAt': datetime.utcnow(),
                    'uid': message.from_user.id,
                    'gid': message.chat.id
                }
            )
        t = int(time.time())
        PriceCheck.sent_msg.insert_many(
            [
                {
                    't': t,
                    'gid': message.chat.id,
                    'mid': message.id
                },
                {
                    't': t,
                    'gid': message.chat.id,
                    'mid': m.id
                },
            ]
        )

@Client.on_message(
    filters.command('p', ['', '/'])
    # & filters.chat(Constants.targetted_groups)
)
async def c_price_check(_, message: Message):
    print("c_price_check")
    # if message.from_user.id not in Constants.admin_id:
    #     user = PriceCheck.cooldown_timer.find_one(
    #         {
    #             'uid': message.from_user.id,
    #             'gid': message.chat.id
    #         }
    #     )
    #     if user:
    #         message.delete()
    #         return
    if message.from_user.id in Constants.admin_id:
        pass
    elif message.chat.id not in Constants.targetted_groups:
        message.continue_propagation()
        return
    else: # message.from_user.id not in Constants.admin_id:
        user = PriceCheck.cooldown_timer.find_one(
            {
                'uid': message.from_user.id,
                'gid': message.chat.id
            }
        )
        if user:
            await message.delete()
            return
    await PriceCheck.b_update_price()
    if len(message.command[1:]) == 1 and message.command[1].lower() in Constants.pricecheck_categories:
        symbols_list = Constants.pricecheck_categories[message.command[1].lower()].split(' ')
    elif len(message.command[1:]) == 1 and message.command[1].lower() in Constants.pricecheck_aliases:
        symbols_list = Constants.pricecheck_aliases[message.command[1].lower()].split(' ')
    else:
        symbols_list = message.command[1:]
    
    # Get price and sort by 24h change decreasing
    percent_change_list = {}
    price_list = {}
    for s in symbols_list:
        symbol = s.upper()
        # USDT
        if symbol in PriceCheck.b_usdt_list:
            percent_change_list[symbol] = PriceCheck.b_usdt_list[symbol]['priceChangePercent']
            price_list[symbol] = PriceCheck.b_usdt_list[symbol]['lastPrice']
        # BUSD
        elif symbol in PriceCheck.b_busd_list:
            percent_change_list[symbol] = PriceCheck.b_busd_list[symbol]['priceChangePercent']
            price_list[symbol] = PriceCheck.b_busd_list[symbol]['lastPrice']
        # Coingecko
        elif symbol.lower() in Constants.coingecko_coin_list:
            id = Constants.coingecko_coin_list.get(symbol.lower()).get('id')
            try:
                result = PriceCheck.cg.get_price(
                    ids=Constants.coingecko_coin_list[symbol.lower()]['id'],
                    vs_currencies='usd',
                    include_market_cap=True,
                    include_24hr_vol=True,
                    include_24hr_change=True
                )
                percent_change_list[symbol] = float(result[id]['usd_24h_change'])
                price_list[symbol] = float(result[id]['usd'])
            except:
                continue
    final_percent_change_list = {k: v for k, v in sorted(percent_change_list.items(), key=lambda item: item[1], reverse=True)}
    
    price_text = ''
    max_symbol_len = 0
    max_price_len = 0

    # Check max symbol text length
    for s in symbols_list:
        max_symbol_len = len(s) if max_symbol_len < len(s) else max_symbol_len

    for s in price_list:
        max_price_len = len(format_float_positional(price_list[s])) if max_price_len < len(format_float_positional(price_list[s])) else max_price_len

    for s in final_percent_change_list:
        price_text += f'{s:<{max_symbol_len}} $ {format_float_positional(price_list[s]):>{max_price_len}} {final_percent_change_list[s]:>+5.1f}%\n'
    payload = (
        f'<code>{price_text}</code>'
    )
    try:
        try:
            reply_to_msg_id = message.reply_to_message.id
            should_del_msg = True
        except AttributeError:
            reply_to_msg_id = message.id
            should_del_msg = False
        markup = InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton(
                        '✅',
                        callback_data=f'keep_msg'
                    ),
                ],
            ]
        )
        m = await message.reply(
            text=payload,
            reply_to_message_id=reply_to_msg_id,
            disable_web_page_preview=True,
            reply_markup=markup
        )
        if should_del_msg:
            await message.delete()
    except MessageEmpty:
        m = await message.reply('Could not find that symbol, please try again.')
    if message.chat.username in Constants.scam_checking_groups or message.chat.id in Constants.scam_checking_groups:
        PriceCheck.cooldown_timer.insert_one(
            {
                'createdAt': datetime.utcnow(),
                'uid': message.from_user.id,
                'gid': message.chat.id
            }
        )
    t = int(time.time())
    PriceCheck.sent_msg.insert_many(
        [
            {
                't': t,
                'gid': message.chat.id,
                'mid': message.id
            },
            {
                't': t,
                'gid': message.chat.id,
                'mid': m.id
            },
        ]
    )
    print("c_price_check end")


@Client.on_message(
    filters.command('music', '')
    # & filters.chat(Constants.targetted_groups)
)
async def c_search_video(_, message: Message):
    print('c_search_video')
    # if message.from_user.id not in Constants.admin_id:
    #     user = PriceCheck.cooldown_timer.find_one(
    #         {
    #             'uid': message.from_user.id,
    #             'gid': message.chat.id
    #         }
    #     )
    #     if user:
    #         message.delete()
    #         return
    if message.from_user.id in Constants.admin_id:
        pass
    elif message.chat.id not in Constants.targetted_groups:
        message.continue_propagation()
        return
    else: # message.from_user.id not in Constants.admin_id:
        user = PriceCheck.cooldown_timer.find_one(
            {
                'uid': message.from_user.id,
                'gid': message.chat.id
            }
        )
        if user:
            await message.delete()
            return
    query = ' '.join(message.command[1:])
    videosSearch = VideosSearch(query, limit = 1)
    try:
        reply_to_msg_id = message.reply_to_message.id
        should_del_msg = True
    except AttributeError:
        reply_to_msg_id = message.id
        should_del_msg = False
    await message.reply(
        text=f'<b><a href="{videosSearch.result()["result"][0]["link"]}">YouTube</a></b>',
        reply_to_message_id=reply_to_msg_id
    )
    if should_del_msg:
        await message.delete()
    if message.chat.username in Constants.scam_checking_groups or message.chat.id in Constants.scam_checking_groups:
        PriceCheck.cooldown_timer.insert_one(
            {
                'createdAt': datetime.utcnow(),
                'uid': message.from_user.id,
                'gid': message.chat.id
            }
        )

@Client.on_message(filters.command('guide', ''))
async def c_send_guide(_, message: Message):
    print('c_send_guide')
    # if message.from_user.id not in Constants.admin_id:
    #     user = PriceCheck.cooldown_timer.find_one(
    #         {
    #             'uid': message.from_user.id,
    #             'gid': message.chat.id
    #         }
    #     )
    #     if user:
    #         message.delete()
    #         return
    if message.from_user.id in Constants.admin_id:
        pass
    elif message.chat.id not in Constants.targetted_groups:
        message.continue_propagation()
        return
    else: # message.from_user.id not in Constants.admin_id:
        user = PriceCheck.cooldown_timer.find_one(
            {
                'uid': message.from_user.id,
                'gid': message.chat.id
            }
        )
        if user:
            await message.delete()
            return
    pricecheck_categories_str = ' '.join(list(Constants.pricecheck_categories.keys())).upper()
    tradingview_ticker_info_str = ' '.join(list(Constants.tradingview_ticker_info.keys())).upper()
    guide = {
        'newmember': '<i>Thành viên mới airdrop cho thành viên cũ mỗi người $100 nếu uptrend, $50 nếu downtrend hoặc sideway. Thời hạn 3 ngày kể từ ngày tham gia.</i>',
        'bot': f'''
<b>Tính năng bot hỗ trợ:</b>


- Xem giá token:
<pre>p btc
p eth near sol</pre>
Ngoài ra, bot cũng hỗ trợ xem giá nhiều coin/token cùng lúc theo danh sách có sẵn:
<pre>{pricecheck_categories_str}</pre>

- Xem chart token:
<pre>c btc 15m
c eth 1h</pre>

- Xem chart các chỉ số chung: cú pháp như trên, tuy nhiên <b>bỏ chữ c đầu</b>. Các chỉ số được hỗ trợ:
<pre>{tradingview_ticker_info_str}</pre>

- Xem tỉ giá USDT:
<pre>usdt</pre>

- Tìm video trên YouTube:
<pre>music lạc trôi
music nơi đảo xa</pre>

- Lấy mã ref của TradeCoinVietNam:
<pre>!binance !bybit !c98 !coinex !gate !hoo !huobi !kucoin !mexc !okx !bitflex !cointiger !biconomy !poloniex !coinstore !coinw !bitmart !lbank !gains</pre>

- Lấy link vào Premium TradeCoinVietNam:
<pre>!pre</pre>
        ''',
        'nhomcoin': f'<pre>{pricecheck_categories_str}</pre>',
    }
    query = message.command[1]
    if query in guide:
        try:
            reply_to_msg_id = message.reply_to_message.id
            should_del_msg = True
        except AttributeError:
            reply_to_msg_id = message.id
            should_del_msg = False
        await message.reply(
            guide[query],
            reply_to_message_id=reply_to_msg_id,
        )
        if should_del_msg:
            await message.delete()
    if message.chat.username in Constants.scam_checking_groups or message.chat.id in Constants.scam_checking_groups:
        PriceCheck.cooldown_timer.insert_one(
            {
                'createdAt': datetime.utcnow(),
                'uid': message.from_user.id,
                'gid': message.chat.id
            }
        )


@Client.on_message(
    filters.regex(r'^usdt$', 2) # 2 means re.I (ignore case)
    # & filters.chat(Constants.targetted_groups)
)
async def c_usdt_rate(_, message: Message):
    print('c_usdt_rate')
    # if message.from_user.id not in Constants.admin_id:
    #     user = PriceCheck.cooldown_timer.find_one(
    #         {
    #             'uid': message.from_user.id,
    #             'gid': message.chat.id
    #         }
    #     )
    #     if user:
    #         message.delete()
    #         return
    if message.from_user.id in Constants.admin_id:
        pass
    elif message.chat.id not in Constants.targetted_groups:
        message.continue_propagation()
        return
    else: # message.from_user.id not in Constants.admin_id:
        user = PriceCheck.cooldown_timer.find_one(
            {
                'uid': message.from_user.id,
                'gid': message.chat.id
            }
        )
        if user:
            await message.delete()
            return
    await PriceCheck.b_update_price()
    PriceCheck.b_p2p_update_price()
    PriceCheck.vcb_update_rate()
    # PriceCheck.mihong_update_rate()
    PriceCheck.tygiadola_update_rate()
    try:
        reply_to_msg_id = message.reply_to_message.id
        should_del_msg = True
    except AttributeError:
        reply_to_msg_id = message.id
        should_del_msg = False
    markup = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    '✅',
                    callback_data=f'keep_msg'
                ),
            ],
        ]
    )
    m = await message.reply(
        '<code>'
        'USD-USDT     You BUY | SELL\n'
        f'Binance:      {PriceCheck.b_usdt_vnd_rate[0]:,} | {PriceCheck.b_usdt_vnd_rate[1]:,}\n'
        f'VCB:          {PriceCheck.vcb_usd_rate[2]:,} | {PriceCheck.vcb_usd_rate[0]:,}\n'
        f'Tự do:        {PriceCheck.tygiadola_usd_rate[1]:,} | {PriceCheck.tygiadola_usd_rate[0]:,}\n'
        '</code>',
        reply_to_message_id=reply_to_msg_id,
        reply_markup=markup
    )
    if should_del_msg:
        await message.delete()
    if message.chat.username in Constants.scam_checking_groups or message.chat.id in Constants.scam_checking_groups:
        PriceCheck.cooldown_timer.insert_one(
            {
                'createdAt': datetime.utcnow(),
                'uid': message.from_user.id,
                'gid': message.chat.id
            }
        )
    t = int(time.time())
    PriceCheck.sent_msg.insert_many(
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