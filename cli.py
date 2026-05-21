import typer
from typing import Optional
from loguru import logger
from pydantic import ValidationError

from bot.logging_config import setup_logger
from bot.client import get_binance_client
from bot.validators import OrderModel
from bot.orders import place_market_order, place_limit_order

app = typer.Typer(help="Binance Futures Testnet Trading Bot")

@app.command()
def trade(
    symbol: str = typer.Argument(..., help="The trading pair (e.g., BTCUSDT)"),
    side: str = typer.Argument(..., help="Strictly BUY or SELL"),
    order_type: str = typer.Argument(..., help="Strictly MARKET or LIMIT"),
    quantity: float = typer.Argument(..., help="The amount to trade"),
    price: Optional[float] = typer.Option(None, "--price", "-p", help="Target price (Mandatory for LIMIT orders)")
):
    """
    executes trade
    """
    #initialize logger to write to file
    setup_logger()
    logger.info("Initializing trade request...")

    #validate user inputs with Pydantic
    try:
        order_data = OrderModel(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )
    except ValidationError as e:
        logger.error(f"Input Validation Failed:\n{e}")
        raise typer.Exit(code=1)

    #authenticate and connect client
    try:
        client = get_binance_client()
    except ValueError as e:
        logger.error(str(e))
        raise typer.Exit(code=1)

    #execute order
    if order_data.order_type == "MARKET":
        place_market_order(client, order_data.symbol, order_data.side, order_data.quantity)
    elif order_data.order_type == "LIMIT":
        place_limit_order(client, order_data.symbol, order_data.side, order_data.quantity, order_data.price)
        
    logger.info("Process finished.")

if __name__ == "__main__":
    app()