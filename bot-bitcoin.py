import websocket
import json
import bitstamp.client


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

def vender():
    print('vendendo')

def comprar():
    print('comprando')

def cliente():
    trading_client = bitstamp.client.Trading(username=None, key=None, secret=None)

def on_messege(ws, messege):
    messege = json.loads(messege)
    price = messege['data']['price']
    print(price)

    if price > 117000:
        vender()
    elif price < 114500:
        comprar()
    else:
        print('aguardar')
if __name__ == "__main__":
    ws = websocket.WebSocketApp("wss://ws.bitstamp.net",
                                    on_open=on_open,
                                    on_close=on_closed,
                                    on_error=error,
                                    on_message=on_messege)
    ws.run_forever()