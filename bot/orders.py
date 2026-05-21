# bot/orders.py
from loguru import logger
from binance.exceptions import BinanceAPIException, BinanceRequestException

def place_market_order(client, symbol: str, side: str, quantity: float) -> dict | None:
    #places market order 
    logger.info(f"Request: Placing MARKET {side} order for {quantity} {symbol}")
    try:
        response = client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='MARKET',
            quantity=quantity
        )
        logger.success(f"Success Order ID: {response.get('orderId')}, Status: {response.get('status')}")
        logger.debug(f"Full Response: {response}")
        return response
    
    except (BinanceAPIException, BinanceRequestException) as e:
        logger.error(f"Binance API Error: {e}")
        return None
    except Exception as e:
        logger.error(f"Unexpected System Error: {e}")
        return None

def place_limit_order(client, symbol: str, side: str, quantity: float, price: float) -> dict | None:
    #places limit order
    logger.info(f"Request: Placing LIMIT {side} order for {quantity} {symbol} at price {price}")
    try:
        response = client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='LIMIT',
            quantity=quantity,
            price=price,
            timeInForce='GTC'  #required for limit orders
        )
        logger.success(f"Success Order ID: {response.get('orderId')}, Status: {response.get('status')}")
        logger.debug(f"Response: {response}")
        return response
    
    except (BinanceAPIException, BinanceRequestException) as e:
        logger.error(f"Binance API Error: {e}")
        return None
    except Exception as e:
        logger.error(f"Unexpected System Error: {e}")
        return None