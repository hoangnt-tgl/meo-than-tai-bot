class Constants:
    bot_token = '1760929746:AAGWtc5vCoPaMENRztKWzNPPd-Xg86KixGc' #bot token
    bot_username = 'TradeCoinVietNam_bot' #'TradeCoinVietNam_bot'

    api_id = 6353991 #telegram api id
    api_hash = 'ebeb1aba514558f8e68c7392827928e9' #telegram api hash

    door_access = {
        'group': -1262204441, # group mo cua
        'IFTTT_KEY': 'dn6Pv4OsiXQKEvjntP_I5f',
        'IFTTT_EVENT_NAME': 'tcvn_garage_door_opened',
        'location': [10.83521, 106.67092],
        'distance': 10 # ban kinh de mo duoc cua (10m)
    }

    premium_group = -1001618152162
    scam_alert_group = 'vietnamtradecoin'
    
    #template msg reminder
    global_template_channel = -1002814640454 #GLOBAL TEMPLATE
    premium_template_channel = -1002588293533 #PREMIUM TEMPLATE
    
    
    reminder_multigroups_1 = [
        -1001848162414, #BYBIT CHAT
        -1001618152162, #BINANCE CHAT
        -1002228444144, #BIGET CHAT
        -1001862193908, #OKX CHAT
    ]

    ama_question_channel_id = -1001598349373

    coingecko_coin_list = {
        'aura': {
            'id': 'aura-network',
            'name': 'Aura Network'
        },
        'leo': {
            'id': 'leo-token',
            'name': 'LEO Token'
        },
        'thg': {
            'id': 'thetan-arena',
            'name': 'Thetan Arena'
        },
        'dc': {
            'id': 'dogechain',
            'name': 'Dogechain'
        },
        'bone': {
            'id': 'bone-shibaswap',
            'name': 'Bone ShibaSwap'
        },
        'velo': {
            'id': 'velodrome-finance',
            'name': 'Velodrome Finance'
        },
        'boo': {
            'id': 'spookyswap',
            'name': 'Spookyswap'
        },
        'thena': {
            'id': 'thena',
            'name': 'Thena'
        },
        # 'lunc': {
        #     'id': 'terra-luna',
        #     'name': 'Terra Luna Classic'
        # },
        # 'prom': {
        #     'id': 'prometeus',
        #     'name': 'Prom'
        # },
        # 'aergo': {
        #     'id': 'aergo',
        #     'name': 'Aergo'
        # },
        # 'ustc': {
        #     'id': 'terrausd',
        #     'name': 'TerraClassicUSD'
        # },
        # 'uft': {
        #     'id': 'unlend-finance',
        #     'name': 'UniLend Finance'
        # },
        # 'cream': {
        #     'id': 'cream-2',
        #     'name': 'Cream'
        # },
        # 'perl': {
        #     'id': 'perlin',
        #     'name': 'PERL.eco'
        # },
        # 'snm': {
        #     'id': 'sonm',
        #     'name': 'SONM'
        # },
    }

    tradingview_ticker_info = {
        'btcd': {
            'name': 'Bitcoin Dominance (BTC.D)',
            'symbol': 'BTC.D',
            'exchange': 'CRYPTOCAP'
        },
        'btc.d': {
            'name': 'Bitcoin Dominance (BTC.D)',
            'symbol': 'BTC.D',
            'exchange': 'CRYPTOCAP'
        },
        'dom': {
            'name': 'Bitcoin Dominance (BTC.D)',
            'symbol': 'BTC.D',
            'exchange': 'CRYPTOCAP'
        },
        'ethd': {
            'name': 'Ethereum Dominance (ETH.D)',
            'symbol': 'ETH.D',
            'exchange': 'CRYPTOCAP'
        },
        'othersd': {
            'name': 'Altcoin Dominance (OTHERS.D)',
            'symbol': 'OTHERS.D',
            'exchange': 'CRYPTOCAP'
        },
        'usdtd': {
            'name': 'USDT Dominance (USDT.D)',
            'symbol': 'USDT.D',
            'exchange': 'CRYPTOCAP'
        },
        'usdcd': {
            'name': 'USDC Dominance (USDC.D)',
            'symbol': 'USDC.D',
            'exchange': 'CRYPTOCAP'
        },
        'btccme': {
            'name': 'Bitcoin CME Futures (BTC1!)',
            'symbol': 'BTC1!',
            'exchange': 'CME'
        },
        'btclong': {
            'name': 'BTCUSD Longs (Bitfinex)',
            'symbol': 'BTCUSDLONGS',
            'exchange': 'BITFINEX'
        },
        'btcshort': {
            'name': 'BTCUSD Shorts (Bitfinex)',
            'symbol': 'BTCUSDSHORTS',
            'exchange': 'BITFINEX'
        },
        'ethlong': {
            'name': 'ETHUSD Longs (Bitfinex)',
            'symbol': 'ETHUSDLONGS',
            'exchange': 'BITFINEX'
        },
        'ethshort': {
            'name': 'ETHUSD Shorts (Bitfinex)',
            'symbol': 'ETHUSDSHORTS',
            'exchange': 'BITFINEX'
        },
        'dxy': {
            'name': 'US Dollar Currency Index (DXY)',
            'symbol': 'DXY',
            'exchange': 'TVC'
        },
        'total': {
            'name': 'Crypto Total Market Cap (TOTAL)',
            'symbol': 'TOTAL',
            'exchange': 'CRYPTOCAP'
        },
        'total2': {
            'name': 'Crypto Total Market Cap Exclude BTC (TOTAL2)',
            'symbol': 'TOTAL2',
            'exchange': 'CRYPTOCAP'
        },
        'xau': {
            'name': 'Gold Spot / US Dollar (XAUUSD)',
            'symbol': 'XAUUSD',
            'exchange': 'OANDA'
        },
        'xag': {
            'name': 'Silver / US Dollar (XAGUSD)',
            'symbol': '',
            'exchange': ''
        },
        'oil': {
            'name': 'WTI Crude (OIL) / US Dollar (OILUSD)',
            'symbol': 'OILUSD',
            'exchange': 'EASYMARKETS'
        },
        'eur': {
            'name': 'Euro / US Dollar (EURUSD)',
            'symbol': 'EURUSD',
            'exchange': 'OANDA'
        },
        'gbp': {
            'name': 'British Pound / US Dollar (GBPUSD)',
            'symbol': 'GBPUSD',
            'exchange': 'OANDA'
        },
        'jpy': {
            'name': 'US Dollar / Japanese Yen (USDJPY)',
            'symbol': 'USDJPY',
            'exchange': 'OANDA'
        },
        'cny': {
            'name': 'US Dollar / Chinese Yuan (USDCNH)',
            'symbol': 'USDCNH',
            'exchange': 'OANDA'
        },
        'cnh': {
            'name': 'US Dollar / Chinese Yuan (USDCNH)',
            'symbol': 'USDCNH',
            'exchange': 'OANDA'
        },
        'vnindex': {
            'name': 'Vietnam Index (VNINDEX)',
            'symbol': 'VNINDEX',
            'exchange': 'HOSE'
        },
        'sp500': {
            'name': 'S&P 500 (SP500)',
            'symbol': 'SP500',
            'exchange': 'FRED'
        },
        'nasdaq': {
            'name': 'NASDAQ (US 100 Index) (NDQ)',
            'symbol': 'NDQ',
            'exchange': 'TVC'
        },
    }

    pricecheck_aliases = {
        'shitcoin'      : 'btc',
        'theshy'        : 'celo',
        'milktrudge'    : 'bone',
    }

    pricecheck_categories = {
        'bscbnb'        : 'alpaca asr atm auction auto bake bel beth bifi bnb bnx bsw btcst burger c98 cake cocos ctk dar dodo for gala inj juv lina mbox mdx og ont pols psg sfp sparta sxp tct tlm twt unfi xvs',
        'defibnb'       : '1inch aave aca akro alcx alpaca alpha amp anc ast auction auto badger bake bal band bel beta bifi bnt bond bsw btcst bts burger c98 cake celo chess comp cream crv cvp cvx dego dexe df dia dodo dydx ez farm fida fis flm for forth front fxs ghst hard idex inj joe jst kava klay knc kp3r ldo lina lit lrc luna mdx mft mkr mln nbs nmr oax om ooki orn perl perp pnt pros qi quick ramp ray reef ren rep req rif rsr rune snx sparta spell srm sun super sushi torn trb tribe tru uft uma unfi uni waxp win wnxm woo xvs yfi yfii zrx',
        'fanbnb'        : 'acm alpine asr atm bar chz city juv lazio og porto psg santos',
        'gamingbnb'     : 'agld alice axs burger cocos dar enj gala ghst hook ilv loka magic mana mbox mc pla pyr sand slp tlm voxel waxp ygg',
        'innobnb'       : '1inch agld akro alice alpha asr ata atm auto badger bake bar bel bifi bsw burger chess cream cvp cvx dego dexe df dodo epx ern fis flm for front fxs gal ghst gmx gns hard hft hook juv kp3r lever lina lit luna magic mdx mir og om ooki osmo people perp pha pols pond prom pros psg reef rpl shib slp stg sun super sushi tru tvk twt uft unfi vidt wing wnxm',
        'lpadbnb'       : 'alpha alpine axs band beta bttc c98 celr ctsi egld fet gmt hook inj kava lazio loka matic one perl porto sand sfp tko troy voxel win wrx',
        'lpoolbnb'      : 'alice alpha anc asr ata atm bel city ctk dar dodo flm gal hard hft high juv klay lit mbox mc og psg qi reef santos tlm unfi wing xvs',
        'l12bnb'        : 'ada algo apt astr atom avax bnb celo ckb ctsi dot eos eth flow flux ftm glmr icp imx kava kda klay ksm luna lunc matic movr near neo omg one ont op polyx rose skl sol ssv strax trx vet waves waxp xtz',
        'metabnb'         : 'alice axs dar ghst high ilv mana pyr sand slp tvk',
        'nftbnb'        : 'alice ape audio axs bake chr chz cocos dar dego enj ern fio gala ghst gmt high imx magic mana ogn pyr rare sand slp super tvk',
        'polkadotbnb'   : 'aca akro astr ata dot glmr ksm lit pha reef',
        'posbnb'        : 'ada aergo aion algo amb ankr ant ardr ark atom avax band bnb bts bttc clv ctk ctsi dash dcr dia dot drep egld elf eos eth fet fio ftm hbar hive icx inj iost iotx iris kava ksm lpt lsk lto luna lunc matic mina near neo nuls omg one ont osmo pivx polyx qkc qlc qtum ren scrt sol steem strax sys theta tomo trb trx vet vite wabi wan waves wtc xem xtz',
        'powbnb'        : 'ankr bch btc cfx ckb ctxc dash dcr dgb doge etc flux iota kda kmd ltc nkn ont qkc rif rvn sc stx sys trb wtc xmr xvg zec zen zil',
        'storagebnb'    : 'ar blz bttc fil glm hot prom rif sc snm storj stx',
        'trendcointq'   : 'key fil icp ar blz cocos cfx tfuel vet qkc algo arpa theta eos ont bch flm trx audio neo bttc elf iost qtum vtho ong gas',
        'trendzk'       : 'lrc mina imx zec ont celr matic sys zen metis firo dusk rose',
        'trendai'       : 'cos agi fet grt ctx chr rose rlc nmr ocean mdt vidt rei',
        'trendlsd'      : 'ldo rpl ankr fxs ssv fis chess qi',

        # 'amm'           : 'uni osmo cake crv sushi bnt 1inch jewel perp knc ray boo kncl bal erowan dvf quick spirit orca cream banana pendle mta brush dana rin unic apw ube lua viper bscs swrv wasp rvf shard mtlx cofi value fast wex snob tho zero sake lien dino zm cmp stella gen alm burger fuzz any tcs latte',
        # 'cex'           : 'bnb cro ftt leo okb kcs ht gt ln woo flex zmt mx asd bmx nmx qash htb deto hbc bir zb la tch eqo res lgo exm acxt bia xin lion bnk sxut dft one tkx bf max zaif tok bst bkk bito atlm lkk best dt aab mcs bmex',
        # 'dao'           : 'uni ape aave mkr crv dash dcr comp zrx knc snx ens uma sushi ilv ckb bit badger',
        # 'defi'          : 'nabox thg zone ygg ggg raca mbox soul cra aury gf cgg chain revv vidt pgx avg chi paper dfl realm cws tus dps betu revo bmon ice tower moov klee gaia fear fiwa dnxc dpet rpg pkr vibe pvu byg snk etna alice sand mat kwt zoon bzn mny  airx game rogue apein bpet',
        # 'dex'           : 'luna link uni osmo frax mim grt aave cake mkr rune fxs amp anc cvx crv lrc snx comp yfi nxm gno sushi bnt 1inch uma kava dydx ohm keep zrx rpl ren api3 spell jewel jst perp inj srm knc c98 tribe dpx time ray kp3r dpx time gmx toke ldo rgt joe mir rsr nmr gfi band sure alpha bifi alcx bal stpt dodo tru pols xvs orn bake fida idex rep eps ampl auction torn qi mpl cqt',
        # 'eco'           : 'bnb luna matic atom ftm avax movr near abt gno sol ada dot one celo kai',
        # 'fan'           : 'psg city atm bar inter lazio juv santos gal tra acm afc asr ufc og lufc mengo nap arg davis goz sccp uch am avl sauber sam spfc ybo asm navi leg ibfk stv ala dzg lev vit all apl roush cai th nov for ksk porto tbft anka snft rft vcf efc eses',
        # 'gamefi'        : 'axs sand gala enj slp waxp ilv jewel uos raca mbox ygg pyr ufo bezoge starl dep mc dg soul tlm alice ghst xdg vra cra rofx ntvrk gf atlas sps saito derc cate cocos blz gods atri polis rome sipher stt raini cgg chain revv vidt xed pgx ghx bpt polc avg chi qin gog ggg ygg zone guild falme revo gswap',
        # 'insurance'     : 'nxm sure insur dip uno bmi tiadl armor cvr usf yam cover nssure bright unn coli pis nút fors infi',
        # 'lending'       : 'aave mkr cel anc comp kava gfi alcx tru xvs mpl qi bzx alpaca hard lqty jet cream ramp scream uft inv for tarot dana dop warp bifi ersdl kae eqz rcn arcx bnc smartcredit fin filda duck trava sync rabbit finn mfi agf open moar pie ele ruler bmxx ez kun titan steel ply',
        # 'm2e'           : 'gmt gene moov dose gst wirtual step',
        # 'meme'          : 'doge shib babydoge elon kishu samo cate hoge dobo monsta dog polydoge woofy ban dogegf kuma cummies smi doe 1-up wsb shih edoge vinu shibx corgi cả metadoge kitty ppblz kawa bobo slab updog dogefi goat vitoge spookyshiba ioshib meme cabo hotdoge shibm letsgo mona ass donk jshiba starsb bhiba bluto cock hodl yooshi hua supdog titan tct flo boxer rip bill boss',
        # 'metaverse'     : 'sand mana axs enj rndr ilv jewel raca mbox pyr ygg ufo magic starl mc rmrk wild dg soul alice vr ghst xdg cube rfox ntvrk aury atlas ern boson ovr atri ncr polis boa raini revv bpt polc avg arv mars4 dfl vemp xtm vfox realm dps bondly husl revo bmon ice arcona sph klo ioi genesis zone vibe mona moca emon bzn xblade oasis mega avxt ethv gmx high spat ddl coc capp chaincade senso wrld shoe',
        # 'nft'           : 'theta mana axs waxp dgp chr lyxe sure tlm ogn alice bake sand omi flow enj chz rfox whale dego bondly slp audio uos gala rndr pla pyr ygg ufo fet rad lyxe super bezoge starl magic dep rmrk dg soul xdg hns cra cube xyz rare rfox coval aury xmon ntvrk ern boson sps derc cate tvk cocos cos rari ovr alu gods atri get vid fine cgg pgx muse bpt ghx polc avg dego dog paper mars4 k21',
        # 'oracle'        : 'link uma api3 win band rlc dia nest trb wit skey orai umb kyl hapi bog xeq xfund mod flx marsh idna bird april razor ares zap data utu odin dos bry zora room ork win trips bog',
        # 'privacy'       : 'xmr zec dcr scrt keep zen flux dgb arrr erg xvg dusk dero bdx coval wan bcn grs firo beam xhv apl sero oxen hopr epic pivx grin part zano blank nav ghost crp onion eng ccx hush trtl cloak sumo ryo veil phr zcl krb xla prcy daps zer bc msr ird axe xwp xfg lthn phoon wscrt aeon dev alias kurt',
        # 'storage'       : 'fil ar hot sc ocean maid storj soul aleph blz scp stos pac cpct cru  zcn xpx xnm data sin bdp cls ss kfx scc tft sss upr iag fol bttold',
        # 'topcoin'       : 'btc eth bnb xrp sol ada avax dot doge',
        # 'web3'          : 'dot link icp fil theta grt near hnt iota kda amp bat stx btt ar lpt iotx ens sc audio glm mask xyo ocean fet storj cspr flux cvc nkn gtc band rad ach steem ata phala clv lit  trb dia cere prq oct pond blt cru num nabox swash data bico cqt',
    }

    targetted_groups = [
        -1001281256891, # vietnamtradecoin
        -1590518979,    # tcvncommunity
        -1001340108780, # kienthucfarm
        -100691744356,  # senhub_chat
        -100790519880,  # auranwchat
        -1001618152162, # Group TCVN PREMIUM | CHAT
        -1001289588040, # Group Futures TCVN | Group chat
        -1001848162414, # Group PREMIUM BYBIT | CHAT
        -1001862193908, # Group PREMIUM OKEX | CHAT
        -1002228444144, # Group PREMIUM BITGET | CHAT
        -1001383258274, # Whale
        -1001619335392, # Nhóm private anh Nghĩa
        -1001721376389, # Whale mới
        -1001210527843, # Quản lí TCVN
        -1001700938317, # Social Media TCVN
        -1001816433199, # Phổ cập crypto
        -1001728294067, # chat ⚡️ Portal TCVN
        -1001430935899, # CTV - TCVN 🙌 🙌
        -1001506568022, # Angel Investor K300 Ventures
        -1001948368312, # 108 anh em Lương Hương Khói
        -1001773065415, # TradeCoinVN - Săn Campaign/Event Group
        -1002135519575, ##testgroup
    ]

    welcome_targetted_groups = [
        -1002135519575, ##testgroup
        -1001281256891, ##vietnamtradecoin
        -1001618152162, # Group PREMIUM BINANCE  | CHAT
        -1001848162414, # Group PREMIUM BYBIT | CHAT
        -1001862193908, # Group PREMIUM OKEX | CHAT
        -1002228444144, # Group PREMIUM BITGET | CHAT

    ]

    scam_checking_groups = [
        -1001281256891, # vietnamtradecoin
        -1590518979,    # tcvncommunity
        -1001340108780, # kienthucfarm
        -1001289588040, # Margin
        -1002069910969, # Test group
        -1001790519880, # Aura Network Chat VN
    ]

    interban_groups_and_channels = [
        -1001281256891, # Group TradeCoinVietNam @vietnamtradecoin
        -1001590518979, # Group Hỗ Trợ Người Mới | TradeCoinVietNam @tcvncommunity
        -1001340108780, # Group Gem Insights - TCVN @kienthucfarm
        -1001289588040, # Group Futures TCVN | Group chat
        -1001618152162, # Group TCVN PREMIUM | CHAT
        -1001848162414, # Group PREMIUM BYBIT | CHAT
        -1001862193908, # Group PREMIUM OKEX | CHAT
        -1002228444144, # Group PREMIUM BITGET | CHAT
        -1001590518979, # Group Hỗ Trợ Người Mới | TradeCoinVietNam @tcvncommunity

        -1001128353406, # Channel Margin Broadcast - TradeCoinVietNam @margintradingTCVN
        -1001486980594, # Channel TCVN Premium GEM INSIGHTS | Channel
        -1001459885111, # Channel Futures TCVN | Channel
        -1001370834861, # Channel Trade Crypto MXC - Gate - Kucoin
        -1001466082781, # Channel TCVN Premium Binance| Channel
        -1001760995899, # Channel PREMIUM OKEX | CHANNEL
        -1001703091555, # Channel PREMIUM BYBIT | CHANNEL
        -1001582253105, # Channel Kênh Hỗ Trợ Người Mới | TradeCoinVietNam @tcvnnewbie
    ]

    linked_channels = [
        -1001128353406, # Channel Margin Broadcast - TradeCoinVietNam @margintradingTCVN
        -1001486980594, # Channel TCVN Premium GEM INSIGHTS | Channel
        -1001459885111, # Channel Futures TCVN | Channel
        -1001370834861, # Channel Trade Crypto MXC - Gate - Kucoin
        -1001466082781, # Channel TCVN Premium Binance| Channel
        -1001760995899, # Channel PREMIUM OKEX | CHANNEL
        -1001703091555, # Channel PREMIUM BYBIT | CHANNEL
        -1001582253105, # Channel Kênh Hỗ Trợ Người Mới | TradeCoinVietNam @tcvnnewbie
    ]

    admin_list = [   #bật tắt scam detector, premium approval
        # 'bichuatexl',
        'cuongtran92',
        #'halosz',
        #'hientcvn',
        'hoangminhthien',
        'hun9haohoa',
        'mainghiatcvn',
        # 'naomi_nguyen',
        # 'ryannguyenhc',
	# 'Mjnhaacon',
        'tcvn99',
        'tcvnbott',
        'tcvnconfettibot',
        'tradecoinvietnam_bot',
        'tcvnbot',
        # 'vanmei',
        # 'jason201',
        # 'wiiiiamm',
        # 'hamy0799',
        # 'basilla',
        #'gauoaiz',
        # 'cachep257',
        #'jayyjee99',
        #'danny220997',
        # 'thanhletcvn',
        #'truongtuvann',
        #'caoanh1996',
        #'tonytcvn',
        #'theshytcvn',
        #'vuhhai1',
        #'liq_tcvn',
        #'anhstein97',
        'tcvn_support',
        #'alex_tcvn',
        # 'sieuuuu',
        #'ducnguyen79',
        #'danhliu',
    ]

    mod_id = [ #ban_all
        419996154, #'cuongtran92',
        472927022, #'halosz',
        1422312561, #'hientcvn',
        318856159, #'hoangminhthien',
        425954366, #'hun9haohoa',
        520159238, #'mainghiatcvn',
        # 1319663684, #'naomi_nguyen',
        758749786, #'tcvn99',
        1506514555, #'tcvnbott',
        # 1333266809, #'vanmei',
        # 794891926, #'wiiiiamm',
        626894099, #'Mjnhaacon',
        5054511697, # 'liq_tcvn',
        5230056892, # 'anhstein97',
        5544828606, # 'tcvn_support',
        # 1749651534, # 'jokerwiki',
        5005129324, # 'alex_tcvn',
        6698177785, # 'TyD01',
        7146272028, # 'LiuTCVN',
        6368641157, # 'Tobi | TradeCoinVN',
        # 1452040954, # 'sieuuuu',
    ]

    admin_id = [ #lệnh banall, remove_msg_from_channel, keep price_check, bypass scam_detector
        # 1266918374, #'bichuatexl',
        419996154, #'cuongtran92',
        472927022, #'halosz',
        1422312561, #'hientcvn',
        318856159, #'hoangminhthien',
        425954366, #'hun9haohoa',
        520159238, #'mainghiatcvn',
        758749786, #'tcvn99',
        1506514555, #'tcvnbott',
        1844930968, #'tcvnconfettibot',
        1760929746, #'tradecoinvietnam_bot',
        1624025985, #'tcvnbot',
        998606185, #'gauoaiz',
        725216305, #'jayyjee99',
        1458668453, #'danny220997',
        1767379946, #'truongtuvann',
        1547072405, #'caoanh1996',
        703622115, #'tonytcvn',
        2028755203, #'theshytcvn',
        1173914008, #'vuhhai1',
        5054511697, # 'liq_tcvn',
        5230056892, # 'anhstein97',
        5544828606, # 'tcvn_support',
        5005129324, # 'alex_tcvn',
        1763516016, # 'ducnguyen79',
        5031470574, # 'danhliu',
        6698177785, # 'TyD01',
        6255901004,  #ppntradersOne
        6747207838,  #ryasnosh
        5815142560,  #TylerHero_TCVN
        626894099,   #Mjnhaacon
        6956253455, #NameTradeCoinVN
        2060804610, #sangbt7415963
        1731880775, #pinat7
	    6229005771, #pinattradecoinvn
        6483336668, #Dam019_TradeCoinVN
        5190131970, #justin_TradeCoinVN
        6809772787, #NameTraderAllinTCVN
        6099148063, #anhstein
        6866250565, #NameTraderTCVN
        2089673389, #VincentOKX
        1342342994, #HuynhQuocTuan
        1923033147, #AOE369
        1048291056, #Hv0423
        450879278, #HoldBitcoin147k
        401614819, #imdainguyen
        2116460380, #dathuynhtrung
        7146272028, #DanhLiuTCVN
        7092501056, #justinTCVN
        6499492881, #asherTCVN
        6712583995, #tylerTCVN
        6229005771, #pinatshi_TCVN
        7178242010, #KayoproTCVN
        7478262588, #crypto_d0nut
        7370152496, #asherTradeCoinVN
        6368641157, #tobilove24
        7750381904, #AsherTradeCoin
        5255606577, #@Tracyneee
        7082139994, #@@TradeCoinVN_Support
        6058262564, #@Jammy | TradeCoinVN 🇻🇳
        6109925243, #@hoangnt197
        
    ]

    authorized_tcvn_office_staff_id = [
        419996154, #'cuongtran92',
        472927022, #'halosz',
        1422312561, #'hientcvn',
        318856159, #'hoangminhthien',
        520159238, #'mainghiatcvn',
        758749786, #'tcvn99',
        # 794891926, #'wiiiiamm',
        725216305, #'jayyjee99',
        1458668453, #'danny220997',
        1767379946, #'truongtuvann',
        703622115, #'tonytcvn',
        2028755203, #'theshytcvn',
        1173914008, #'vuhhai1',
        1882838660, #'coolman43',
    ]

    regex_rules = (
        # r'@\w+\n\w+$',
        r'0x[a-fA-F0-9]{40}',
    )

    banned_words_in_name = (
        # 'mei van',
        # 'mie van',
        'cuong tran',
        'halos',
        'hoang minh thien',
        'hoangminhthien',
        'hoangminhthiem',
        'hoang minhthien',
        'hoangminh thien',
        'hoan minh thien',
        'hoanminh thien',
        'hoan minhthien',
        'hoanminhthien',
        'hoang min thien',
        'hoan min thien',
        'hoan ming thien',
        'hoangminthien',
        'thlen',
        'jp morgan',
        'lai nghia',
        'mai nghia',
        'naomi',
        'nguyen ba vuong',
        'pq hien',
        'ryan nguyen',
        't.a',
        'tc viet nam',
        'tc vlet nam',
        'tc vietnam',
        'tc vletnam',
        'tc vn',
        'tcvn',
        'trade coin',
        'tradecoin',
        'trade up',
        'inbox truoc = lua dao',
        'nhan tin',
        'lien he',
        'tradecoinvn',
        'tradecolnvn',
        'tradec0invn',
        'tradec0lnvn',
        'tradecoinvietnam',
        'tradecolnvletnam',
        'tradecolnvietnam',
        'tradecoinvletnam',
        'tradec0lnvletnam',
        'tradec0lnvletnam',
        'tradec0lnvletnam',
        'tradec0lnvletnam',
        'tradecoinvietnam',
        'tradecoinvletnam',
        'tradecoinv1etnam',
        'tradecolnvietnam',
        'tradecolnvletnam',
        'tradecolnv1etnam',
        'tradeco1nvietnam',
        'tradeco1nvletnam',
        'tradeco1nv1etnam',
        'tradec0invietnam',
        'tradec0invletnam',
        'tradec0inv1etnam',
        'tradec0lnvietnam',
        'tradec0lnvletnam',
        'tradec0lnv1etnam',
        'tradec01nvietnam',
        'tradec01nvletnam',
        'tradec01nv1etnam',
        'vietnamtradecoin',
        'vietnamtradecoin',
        'vietnamtradecoln',
        'vietnamtradeco1n',
        'vietnamtradec0in',
        'vietnamtradec0ln',
        'vietnamtradec01n',
        'vletnamtradecoin',
        'vletnamtradecoln',
        'vletnamtradeco1n',
        'vletnamtradec0in',
        'vletnamtradec0ln',
        'vletnamtradec01n',
        'v1etnamtradecoin',
        'v1etnamtradecoln',
        'v1etnamtradeco1n',
        'v1etnamtradec0in',
        'v1etnamtradec0ln',
        'v1etnamtradec01n',
        'basilla',
        'thmas',
        'thomas',
        'thomes',
        'thomis',
        'thomos',
        'thomus',
        'thamas',
        'thames',
        'thamis',
        'thamos',
        'thamus',
        'themas',
        'themes',
        'themis',
        'themos',
        'themus',
        'thimas',
        'thimes',
        'thimis',
        'thimos',
        'thimus',
        'thumas',
        'thumes',
        'thumis',
        'thumos',
        'thumus',
        'th0mas',
        'th0mes',
        'th0mis',
        'th0m0s',
        'th0mus',
        'tham0s',
        'them0s',
        'thim0s',
        'thum0s',
        'th0mos',
        'thom0s',
        'thomaz',
        'thomez',
        'thomiz',
        'thomoz',
        'thomuz',
        'thamaz',
        'thamez',
        'thamiz',
        'thamoz',
        'thamuz',
        'themaz',
        'themez',
        'themiz',
        'themoz',
        'themuz',
        'thimaz',
        'thimez',
        'thimiz',
        'thimoz',
        'thimuz',
        'thumaz',
        'thumez',
        'thumiz',
        'thumoz',
        'thumuz',
        'th0maz',
        'th0mez',
        'th0miz',
        'th0m0z',
        'th0muz',
        'tham0z',
        'them0z',
        'thim0z',
        'thum0z',
        'th0moz',
        'thom0z',
        'thomls',
        'thamls',
        'themls',
        'thlmas',
        'thlmes',
        'thlmls',
        'thlmos',
        'thlmus',
        'thumls',
        'th0mls',
        'thlm0s',
        'thomlz',
        'thamlz',
        'themlz',
        'thlmaz',
        'thlmez',
        'thlmlz',
        'thlmoz',
        'thlmuz',
        'thumlz',
        'th0mlz',
        'thlm0z',
        'tkomas',
        'tkomes',
        'tkomis',
        'tkomos',
        'tkomus',
        'tkamas',
        'tkames',
        'tkamis',
        'tkamos',
        'tkamus',
        'tkemas',
        'tkemes',
        'tkemis',
        'tkemos',
        'tkemus',
        'tkimas',
        'tkimes',
        'tkimis',
        'tkimos',
        'tkimus',
        'tkumas',
        'tkumes',
        'tkumis',
        'tkumos',
        'tkumus',
        'tk0mas',
        'tk0mes',
        'tk0mis',
        'tk0m0s',
        'tk0mus',
        'tkam0s',
        'tkem0s',
        'tkim0s',
        'tkum0s',
        'tk0mos',
        'tkom0s',
        'tkomaz',
        'tkomez',
        'tkomiz',
        'tkomoz',
        'tkomuz',
        'tkamaz',
        'tkamez',
        'tkamiz',
        'tkamoz',
        'tkamuz',
        'tkemaz',
        'tkemez',
        'tkemiz',
        'tkemoz',
        'tkemuz',
        'tkimaz',
        'tkimez',
        'tkimiz',
        'tkimoz',
        'tkimuz',
        'tkumaz',
        'tkumez',
        'tkumiz',
        'tkumoz',
        'tkumuz',
        'tk0maz',
        'tk0mez',
        'tk0miz',
        'tk0m0z',
        'tk0muz',
        'tkam0z',
        'tkem0z',
        'tkim0z',
        'tkum0z',
        'tk0moz',
        'tkom0z',
        'tkomls',
        'tkamls',
        'tkemls',
        'tklmas',
        'tklmes',
        'tklmls',
        'tklmos',
        'tklmus',
        'tkumls',
        'tk0mls',
        'tklm0s',
        'tkomlz',
        'tkamlz',
        'tkemlz',
        'tklmaz',
        'tklmez',
        'tklmlz',
        'tklmoz',
        'tklmuz',
        'tkumlz',
        'tk0mlz',
        'tklm0z',
    )

    banned_words_in_text = (
        'harrypotterobamasonic10inu',
        'anhbatracu',
        'bitcityz',
        'bigcityz',
        'sieucacuoc',
        'baby_floki_team',
        'tradecoinwhalesvn',
        'ahtcvn',
        'ai can inbox',
        'ai can nhan tin',
        'ai can nt',
        'ai can inb',
        'ai can ib',
        'aj can inbox',
        'aj can nhan tin',
        'aj can nt',
        'aj can inb',
        'aj can ib',
        'ai tham gia',
        'aj tham gia',
        'chua join',
        'chua tham gia',
        'chua vao',
        'chuavao',
        'chua vo',
        'chuavo',
        'duyet.',
        'can ho tro',
        'inbox',
        'ib ngay',
        'nhan tin',
        'nhantin',
        'nhom vip',
        'nhom vjp',
        'nhomvjp',
        'nhomvip',
        'vip inbox',
        'vipinbox',
        'group vip',
        'group vjp',
        'gr vip',
        'gr vjp',
        'vip ai',
        'vip can',
        'vip vo',
        'vjp vo',
        'vip vao',
        'vjp vao',
        'vo nt',
        'vao nt',
        'vip nt',
        'vjp nt',
        'ai vo',
        'nt ad',
        'p r e',
        'pr e',
        'p re',
        ' pre',
        'pre ',
        'pm ad',
        'pm admin',
        'pm minh',
        'premium',
        'p remium',
        'pr emium',
        'pre mium',
        'prem ium',
        'premi um',
        'premiu m',
        'premlum',
        'p remlum',
        'pr emlum',
        'pre mlum',
        'prem lum',
        'preml um',
        'premlu m',
        'tvcn',
        'vao nhom',
        'vo nhom',
    )

    whitelisted_words_in_text = (
        'duoc',
        'xin',
        'theo',
        'cach',
        'dc',
        'huong dan',
        'voi',
        'ntn',
    )

    allowed_characters = 'abcdefghijklmnopqrstuvwxyz0123456789 '
    banned_characters = '©§ª®™℗'