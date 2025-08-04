# Bot Bitcoin V1

Este projeto é um bot automatizado para operar Bitcoin (BTC/USD) na exchange Bitstamp utilizando Python. O bot conecta-se ao WebSocket da Bitstamp, monitora o preço do Bitcoin em tempo real e executa ordens de compra ou venda conforme critérios definidos.

## Funcionalidades
- Conexão em tempo real com o canal de trades da Bitstamp via WebSocket
- Compra automática de Bitcoin quando o preço cai abaixo de um limite
- Venda automática de Bitcoin quando o preço sobe acima de um limite
- Parâmetros de autenticação seguros via arquivo de credenciais

## Requisitos
- Python 3.7+
- Conta na Bitstamp com API habilitada
- Biblioteca `websocket-client`
- Biblioteca `bitstamp-python`

## Instalação
1. Clone este repositório:
   ```bash
   git clone <repo-url>
   cd bot-bitcoinV1.py
   ```
2. Instale as dependências:
   ```bash
   pip install -r requeriments.txt
   ```
3. Crie um arquivo `credenciais.py` na raiz do projeto com o seguinte conteúdo:
   ```python
   USERNAME = "seu_usuario_bitstamp"
   KEY = "sua_api_key"
   SECRET = "seu_api_secret"
   ```

## Como usar
Execute o bot com:
```bash
python bot_bitcoin.py
```
O bot irá:
- Comprar 1 BTC se o preço for menor que 114500 USD
- Vender todo o saldo de BTC se o preço for maior que 117000 USD
- Aguardar caso o preço esteja entre esses valores

## Observações Importantes
- **Risco real:** O bot executa ordens reais na sua conta Bitstamp. Use com cautela e preferencialmente em ambiente de testes.
- **Limites de preço:** Os valores de compra/venda estão definidos no código e podem ser ajustados conforme sua estratégia.
- **Segurança:** Nunca compartilhe seu arquivo `credenciais.py`.

## Estrutura do Projeto
```
bot-bitcoinV1.py/
├── bitcoin/                # (diretório auxiliar, se necessário)
├── bot_bitcoin.py          # Código principal do bot
├── requeriments.txt        # Dependências do projeto
└── README.md               # Este arquivo
```

## Licença
Este projeto é apenas para fins educacionais. Use por sua conta e risco. 