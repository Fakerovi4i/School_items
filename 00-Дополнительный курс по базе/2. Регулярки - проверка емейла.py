import re
def validation_email(email):
    email_regexp = r'^[a-zA-Z0-9_\.]+@[a-zA-Z0-9-]+\.[a-z]{2,3}$'
    email_pattern = re.compile(email_regexp)
    validation_result = 'valid' if email_pattern.fullmatch(email) else 'not valid'
    return email, validation_result


print(validation_email('i_am_faker@bk.ru'))

