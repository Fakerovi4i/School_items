import re

text = "How much wood would a woodchuck chuck if a woodchuck could chuck wood?"

comp = re.compile('wo')

result = re.match('wo', text)
print(result)

result = re.search(comp, text)
print(result)
print(result.group(0))
print(result.start())
print(result.end())

result = re.findall(comp, text)
print(result)

result = re.sub(comp, 'ЗАМЕНА', text)
print(result)