import smtplib
from email.message import EmailMessage
from string import Template
from pathlib import Path


my_email = EmailMessage()

html_template = Template(Path('Templates').joinpath('first_html.html').read_text())
html_content = html_template.substitute({'name': 'Aleaonushka', 'time': '12:00'})

my_email['from'] = 'Vitalea'
my_email['to'] = 'some_friend_email@gmail.com'
my_email['subject'] = 'Go out'
my_email.set_content(html_content, 'html')

with open('images/1997ef85282f33bde5e368225cf041071'
          '9ad070e51a36ccbfb0a9b6fc423ad2f.gif', 'rb') as img:
    image = img.read()
    my_email.add_attachment(image, maintype='image',
                            subtype='gif', filename='1997ef85282f33bde5e368225cf041071'
          '9ad070e51a36ccbfb0a9b6fc423ad2f.gif')

with smtplib.SMTP(host='127.0.0.1', port=2525) as smpt_server:
    smpt_server.ehlo()
    # smpt_server.starttls() #для шифровки
    # smpt_server.login('username', 'password') #Для авторизации
    smpt_server.send_message(my_email)
    print('Email was sent!')
