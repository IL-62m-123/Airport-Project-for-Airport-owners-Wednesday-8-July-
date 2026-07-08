airport_name = "Stuttgart Terminal 1"
current_hour = 0
flight_numbers = []
flight_destinations = []
flight_statuses = []

def show_status():
    print()
    print(f"Текущее время {current_hour} :00")
   
    if not flight_numbers:
        print("Рейсов пока нет ❌")
    else:
        for i in range(len(flight_numbers)):
            print(f"✈️ Рейс: {flight_numbers[i]}. Направление: {flight_destinations[i]}. Статус: {flight_statuses[i]}")
    print("🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸")
    print()
   
def add_flight(number, destination):
    for flight in flight_numbers:
        if flight == number:
            print(f"⚠️🔈Ошибка! Рейс {number} --->введен ошибочно")
            return
   
    flight_numbers.append(number)
    flight_destinations.append(destination)
    flight_statuses.append("Ожидание")
   
    print(f"Рейс: {number} в: {destination} добавлен в расписание")
   
def change_status(number, new):
   
    if new != "Ожидание" and new != "Вылетел" and new != "Отменен":
        print("⚠️ Ошибка!")
        return
   
    for i in range(len(flight_numbers)):
        if flight_numbers[i] == number:
            print(f"📢  Рейс: {number} изменен на ➡ {new} ")
            flight_statuses[i] = new
            return
   
    print(f"⚠️ Ошибка! Рейс 🛩  {number} не найден.")
   
def calculate_fuel(*distances, fuel_per_km=12 ):
    total_distance = 0
   
    for distance in distances:
        total_distance += distance
   
    fuel = total_distance * fuel_per_km
    return fuel
   
def advance_time(hours):
    global current_hour
    current_hour = (current_hour + hours) % 24
   
def search_flights(destinations):
    found = False
   
    print("📣 Результаты: ")
    for i in range(len(flight_destinations)):
        if flight_destinations[i] == destinations:
            print(f"🔶 ✈️ Рейс: {flight_numbers[i]}, Статус: {flight_statuses[i]}")
            found = True
    if found == False:
        print(f"🛑  Рейсов в {destinations} нет🔴")
    print("🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸")

def starts_report():
    waiting= 0
    departed = 0
    canceled = 0
   
    for status in flight_statuses:
        if status == "Ожидание":
            waiting += 1
        elif status == "Вылетел":
            departed += 1
        else:
            canceled += 1
    print("Отчет:")
    print(f"Всего рейсов: {len(flight_numbers)}")
    print(f"🕐  Ожидание: {waiting}")
    print(f"🛫  Вылетел: {departed}")
    print(f"❌  Oтменен: {canceled}")
    print(f"🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸🔸")

while True:
    print("⚜️Управление аэропортом:")
    print(f"🕐 Время: {current_hour}")
    print("1.🆎 Показать табло")
    print("2.🛩 Добавить рейс")
    print("3.♣️ Изменить статус")
    print("4.⛽️ Расчет топлива")
    print("5.🕛 Пропустить время")
    print("6.🔹 Поиск по направлению")
    print("7.🔸 Статистика рейсов")
    print("8.╰┈➤🚪 Выход")
   
    choice = input("🔵 Выберите: (1-8):")
   
    if choice not in ["1", "2", "3", "4", "5", "6", "7", "8"]:
        print("🛑Ошибка!")
        continue
    if choice == "1":
        show_status()
    elif choice == "2":
        number = input("1️⃣2️⃣3️⃣Выюерите номер рейса           ")
        destination = input("💬 Введите город")
        add_flight(number, destination)
    elif choice == "3":
        number = input("🆔 Введите номер рейса который хотите изменить ")
        status = input("🛫🛬❌         Введите новый статус: Ожидание/Вылетел/Отменен")
        change_status(number, status)
    elif choice == "4":
        count = int(input("🛬 Сколько пересадок?"))
        distances = []
        total_distance = 0
        for i in range(count):
            distance = float(input(f"⚪️  Введите расстояние: {i + 1}"))
            total_distance += distance
            distances.append(distance)
       
        fuel = calculate_fuel(*distances)
        print(f"🔹 всего: {total_distance} км")
        print(f"⛽️ Топливо: {fuel} литров")
    elif choice == "5":
        hours = int(input("🕛 Сколько прошло часов?"))
        advance_time(hours)
        print(f"🕛 время: {current_hour}")
    elif choice == "6":
        destinations = input("🆔 Введите город:")
        search_flights(destinations)
    elif choice == "7":
        starts_report()
    elif choice == "8":
        print("╰┈➤🚪  Bыход")
        break
        search_flights(destination)