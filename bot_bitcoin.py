import websocket
import json
import bitstamp.client
import credenciais

def on_open(ws):
    print('Abriu a conexao')
    json = """ {
    "event": "bts:subscribe",
    "data": {
        "channel": "live_trades_btcusd"
        }
    } """
    ws.send(json)

def on_closed(ws):
    print('Fechou conexao')

def error(ws, error):
    print(error)

def comprar(quantidade):
    trading_cliente = cliente()
    trading_cliente.buy_market_order(quantidade, base="btc", quote="usd")

def vender(quantidade):
    trading_cliente = cliente()
    trading_cliente.sell_market_order(quantidade, base="btc", quote="usd")


def cliente():
    return bitstamp.client.Trading(username=credenciais.USERNAME, key=credenciais.KEY, secret=credenciais.SECRET)

def on_messege(ws, messege):
    messege = json.loads(messege)
    price = messege['data']['price']
    print(price)

    if price > 117000:
        vender()
    elif price < 114500:
        comprar(quantidade=1)
    else:
        print('aguardar')
if __name__ == "__main__":
    ws = websocket.WebSocketApp("wss://ws.bitstamp.net",
                                    on_open=on_open,
                                    on_close=on_closed,
                                    on_error=error,
                                    on_message=on_messege)
    ws.run_forever()