import re

sym_list = "[АВЕКМНОРСТУХ]"

text = 'А578ВЕ777 ОР233787 К901МН666 СТ46599 СНИ2929П777 666АМР666'

template_common_auto = r'\b' + sym_list + r'\d{3}' + sym_list + r'{2}\d{2,3}\b'
template_taxi_auto = r'\b' + sym_list + r'{2}\d{3}\d{2,3}\b'
common_auto = re.findall(template_common_auto, text)
taxi_auto = re.findall(template_taxi_auto, text)

print('Список номеров частных автомобилей:', common_auto)
print('Список номеров такси:', taxi_auto)
