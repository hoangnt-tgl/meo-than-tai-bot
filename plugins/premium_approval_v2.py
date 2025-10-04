from pyrogram import Client
from pyrogram import enums
from plugins.constants import Constants

def send_reminder_scam_alert(client: Client):
    group = Constants.scam_alert_group
    can_send_messages = client.get_chat(group).permissions.can_send_messages
    if can_send_messages:
        client.send_message(
            group,
            '''
<a href="https://i.imgur.com/4zzkPjG.mp4">‌‌‌‌‎&#8288;</a>- Các kênh thông tin chính thức của TradeCoinVN:
👉&nbsp;<b>link3.to/tradecoinvn</b>&nbsp;👈
- Đăng ký tài khoản <b><a href="https://go.tradecoinvn.com/bybit">Bybit</a></b> và <b><a href="https://go.tradecoinvn.com/binance">Binance</a></b> tại đây để ủng hộ TradeCoinVN.
- Chỉ inbox một account support duy nhất: <b><a href="https://t.me/TCVN_Support">@TCVN_Support</a></b>.
            ''',
            enums.parse_mode.ParseMode.HTML,
            disable_web_page_preview=False
        )

def send_reminder_premium_rules(client: Client):
    group = Constants.premium_group
    can_send_messages = client.get_chat(group).permissions.can_send_messages
    if can_send_messages:
        client.send_message(
            group,
            '''
- Nhóm chat Premium Chat TradeCoinVN chào đón các thành viên tham gia thảo luận và tôn trọng lẫn nhau; <b>hạn chế thảo luận các chủ đề không liên quan đến crypto</b> (admin sẽ xóa tin nhắn)
- Thời gian hoạt động: <b>từ 6h sáng đến 24h tối</b>
- Vui lòng tham gia thảo luận <b>ít nhất 1 lần mỗi tháng</b>. Hàng tháng TradeCoinVN sẽ kiểm tra và <i>mời ra khỏi nhóm những bạn không hoạt động</i>
- Nếu có bất kì câu hỏi hay thắc mắc về crypto, đừng ngại hỏi trên nhóm nhé!

<b>TradeCoinVN xin cảm ơn và chúc bạn thành công 💖</b>
            ''',
            enums.parse_mode.ParseMode.HTML,
            disable_web_page_preview=True
        )