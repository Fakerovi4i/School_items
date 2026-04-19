import re

text = "Even if they are djinns, I will get djinns that can outdjinn them."

templatte = r'\b[AEIOUYaeiouy]\w*'

result = re.findall(templatte, text)
print(result)

templatte_2 = r'\b[^AEIOUYaeiouy\W]\w*'
result_2 = re.findall(templatte_2, text)

print(result_2)
