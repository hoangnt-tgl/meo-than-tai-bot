def format_p_message(price_info:list):
    lines = list(list(item.values()) for item in price_info)
    max_col = max([len(line) for line in lines])
    width = list()

    for i in range(max_col):
        width.append(max([len(line[i]) for line in lines]))

    formatted_lines = list()
    for line in lines:
        formatted_line = '  '.join([f'{line[i]:<{width[i]}}' for i in range(max_col)])
        formatted_lines.append(formatted_line)

    return '\r\n'.join(formatted_lines)

def format_pp_message(price_info:list):
    formatted_lines = list()
    for item in price_info:
        components = list()
        components.append(f'{item["symbol"]}')
        components.append(f'Price  {item["lastPrice"]}')
        components.append(f'24h    {item["priceChangePercent"]} Vol {item["quoteVol"]}')
        components.append(f'High   {item["high"]}')
        components.append(f'Low    {item["low"]}')
        formatted_lines.append('\r\n'.join(components))

    return '\r\n\r\n'.join(formatted_lines)

def format_string_number(number, signed=False, prefix='', suffix=''):
    parsed = float(number)
    if parsed == 0 and signed:
        return str(f'{prefix}+0{suffix}')

    if parsed == 0:
        return str(f'{prefix}0{suffix}')

    if parsed > 0 and signed:
        return prefix + str(f'+{parsed:.10f}').rstrip('0').rstrip('.') + suffix

    return prefix + str(f'{parsed:.10f}').rstrip('0').rstrip('.') + suffix


def format_info_callback(price_info):
    formatted_lines = list()
    formatted_lines.append(f'Price       {format_string_number(price_info["current_price"], suffix="$")}')
    formatted_lines.append(f'Mkt Cap     {format_string_number(price_info["market_cap"], suffix="$")}')
    formatted_lines.append(f'24h         {format_string_number(price_info["high_24h"], prefix="↑ ", suffix="$")}    {format_string_number(price_info["low_24h"], prefix="↓ ", suffix="$")}')
    formatted_lines.append(f'24h Vol     {format_string_number(price_info["total_volume"], suffix="$")}')
    formatted_lines.append(f'24h Chg     {format_string_number(price_info["price_change_24h"], signed=True, suffix="%")}')
    formatted_lines.append(f'7d/30d Chg  {format_string_number(price_info["price_change_7d"], signed=True, suffix="%")} / {format_string_number(price_info["price_change_30d"], signed=True, suffix="%")}')
    formatted_lines.append(f'ATH         {format_string_number(price_info["ath"], suffix="$")} ({price_info["ath_date"].split("T")[0]})')
    formatted_lines.append(f'ATL         {format_string_number(price_info["atl"], suffix="$")} ({price_info["atl_date"].split("T")[0]})')
    formatted_lines.append(f'ATH/ATL %   {format_string_number(price_info["ath_change_percentage"], signed=True, suffix="%")} / {format_string_number(price_info["atl_change_percentage"], signed=True, suffix="%")}')
    formatted_lines.append(f'Supply      {format_string_number(price_info["circulating_supply"])} / {format_string_number(price_info["max_supply"])}')

    return '\r\n'.join(formatted_lines)
