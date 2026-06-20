from smartphone import Smartphone

Catalog = [
    Smartphone("Samsung", "A1856", "+79119420487"),
    Smartphone("Xiaomi", "XXO563", "+79214563218"),
    Smartphone("Redmi", "2315", "+79185621459"),
    Smartphone("Siemens", "Zero Flip 8", "+79235698741"),
    Smartphone("Sony", "Mate X6", "+79112405678")
]

for smartphone in Catalog:
    print(f"{smartphone.brand} - {smartphone.model} - {smartphone.number}")
