import json
import random
from datetime import datetime

start_year=2021
end_year=2024
start_date = datetime(start_year, 1, 1)
end_date = datetime(end_year, 12, 31)
days_between = (end_date - start_date).days
random_days = random.randrange(days_between)


def create_servers():
    servers_data = {
        "network": "RU Craft",
        "servers": [
            {
                "id": "survival",
                "name": "Выживание",
                "max_players": 100,
                "region": "Москва",
                "created_at": "2023-01-01"
            },
            {
                "id": "creative",
                "name": "Творчество",
                "max_players": 50,
                "region": "Санкт-Петербург",
                "created_at": "2025-07-07"
            },
            {
                "id": "anarchy",
                "name": "Анархия",
                "max_players": 200,
                "region": "Новосибирск",
                "created_at": "2022-12-23"
            }
        ]
    }
    return servers_data

with open("servers.json", "w", encoding="utf-8") as f:
    json.dump(create_servers(), f, ensure_ascii=False, indent=4)

name = ["Иван","Александр","Максим","Артём","Дмитрий","Сергей","Андрей","Алексей","Михаил","Илья","Мария","Анна","Дарья","Алина","Виктория","Елена","Наталья","Полина","Елизавета","Ксения"]
familiya = [ "Иванов","Смирнов","Кузнецов","Попов","Васильев","Петров","Соколов","Михайлов","Новиков","Фёдоров","Морозов","Волков","Алексеев","Лебедев","Семёнов","Егоров","Павлов","Козлов","Степанов","Николаев","Орлов","Андреев","Макаров","Никитин","Захаров"]
city = ["Москва","Санкт-Петербург","Новосибирск","Екатеринбург","Казань","Нижний Новгород","Челябинск","Самара","Омск","Ростов-на-Дону","Уфа","Красноярск","Воронеж","Пермь","Волгоград"]
email = ["mail.ru", "yandex.ru", "gmail.com"]
players = random.randint(50,100)
year = random.randint(2022, 2026)
month = random.randint(1, 12)
day = random.randint(1, 30)
last_year = random.randint(2025, 2026)
server_tip = "survival","creative","anarchy"
servers = create_servers()
server = random.choice(server_tip)
for i in range(players):
    players_data = {
  "generated_at": "2026-12-17",
  "players": [
    {
      "id": 1,
      "name": "Иван Петров",
      "nick": "ivan_petrov",
      "email": "ivan.petrov@mail.ru",
      "password": "x7Kp2mQ9",
      "registered_at": f"{year}-{month}-{day}",
      "last_login": f"{last_year}-{month}-{day}",
      "server": f"{server_tip}",
      "status": "gold",
      "city": random.choice(city)
    }
  ]
}