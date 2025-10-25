import logging
# logging.basicConfig(level=logging.INFO, format="{levelname}:{name}:{message}", style='{')
# logging.debug("This is a debug message")
# logging.info("This is an info message")
# logging.warning("Remain calm!")

logging.basicConfig(
    filename='app.log',
    encoding='utf-8',
    filemode='a',
    format='{asctime} - {levelname} - {message}',
    style='{',
    datefmt='%Y-%m-%d %H:%M',
    level=logging.INFO
)

donuts = 5
guests = 0

try:
    donuts_per_guest = donuts / guests
# except ZeroDivisionError:
#     logging.info('Donut Calculation Error', exc_info=True)

# Calling logging.exception() is like calling logging.error(exc_info=True)
except ZeroDivisionError as error:
    logging.exception(error)


