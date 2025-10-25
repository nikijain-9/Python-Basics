print('''
================================================
Small Exercise (must do)

✅ Create a file logger_demo.py and:

Log an info message: “App started”.

Log a warning message: “Low memory”.

Log an error message: “File not found”.

Save all logs to app.log.

Use a custom format:
'%(levelname)s | %(asctime)s | %(message)s'
================================================
''')

import logging

logging.basicConfig(
    filename='new_app.log',
    encoding='utf-8',
    filemode='a',
    format='{asctime} - {levelname} - {message}',
    style='{',
    datefmt='%Y-%m-%d %H:%M',
    level=logging.INFO
)

logging.info('App started')
logging.warning('Low memory')
logging.error('File not found')