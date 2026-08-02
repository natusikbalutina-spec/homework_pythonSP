from Address import Address
from Mailing import Mailing

to_Address = Address("193056", "Санкт-Петербург", "Космонавтов", "35", "393")
from_Address = Address("186512", "Оренбург", "Заводская", "6", "54")

mailing = Mailing(to_Address=to_Address, from_Address=from_Address,
                  cost=685, track="8952130557962116")
track_info = f"Отправление {mailing.track} из "
from_info = f"{from_Address.formatted_Address()}"
to_info = f" в {mailing.to_Address.formatted_Address()}"
cost_info = f" . Стоимость {mailing.cost} рублей. "
print(track_info + from_info + to_info + cost_info)
