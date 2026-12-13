product_name = input("Введите название товара: ")
price = float(input("Введите цену товара: "))
quantity = int(input("Введите количество: "))
budget = float(input("Введите свой бюджет: "))
age = int(input("Введите возраст: "))

total_price = price * quantity
difference = budget - total_price

print()
print("========== ИНФОРМАЦИЯ О ПОКУПКЕ ==========")

print("Товар:", product_name)
print("Цена:", price)
print("Количество:", quantity)
print("Общая стоимость:", total_price)
print("Бюджет:", budget)

print()
print("========== ПРОВЕРКА ПОКУПКИ ==========")

if budget > total_price:
    print("Покупка доступна.")
    print("Остаток денег:", difference)

elif budget == total_price:
    print("Покупка доступна.")
   

print()
print("========== КАТЕГОРИЯ ПОКУПКИ ==========")

if total_price < 1000:
    print("Небольшая покупка.")

elif total_price < 5000:
    print("Средняя покупка.")

elif total_price <= 15000:
    print("Крупная покупка.")

else:
    print("Очень крупная покупка.")

print()
print("========== ПРОВЕРКА ВОЗРАСТА ==========")

if age < 14:
  print("Доступ ограничен.")

elif age < 18:
  print("Доступ для подростков.")

else:
  print("Полный доступ.")

print()
print("========== ДОПОЛНИТЕЛЬНЫЕ ПРОВЕРКИ ==========")

if age >= 18 and budget >= total_price:
  print("Совершеннолетний пользователь может позволить себе покупку.")

if age < 18 or budget < total_price:
  print("Есть ограничения для совершения покупки.")

if not budget < total_price:
  print("Бюджета достаточно для покупки.")