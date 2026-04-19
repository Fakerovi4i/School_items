import re

with open("Sample.html", 'r') as file:
    html_file = file.read()

# print(html_file)
template = r'<h3.*?>(.*?)</h3>'
result = re.findall(template, html_file, re.DOTALL)

print(result)

