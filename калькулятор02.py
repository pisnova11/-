def main():
    print("Добро пожаловать в универсальный конвертер!")
    print("Эта программа позволяет конвертировать различные величины.\n")
    
    while True:
        # Меню выбора типа конвертации
        print("\n" + "="*50)
        print("Выберите тип конвертации:")
        print("1. Температура: Цельсий → Фаренгейт")
        print("2. Длина: Километры → Мили")
        print("3. Вес: Килограммы → Фунты")
        print("4. Объем: Литры → Галлоны (US)")
        print("5. Валюта: Рубли → Доллары (курс 0.011)")
        print("6. Выход из программы")
        print("="*50)
        
        try:
            choice = input("Введите номер выбора (1-6): ")
            
            if choice == '6':
                print("\nСпасибо за использование конвертера! До свидания!")
                break
            
            if choice not in ['1', '2', '3', '4', '5']:
                print("Ошибка: пожалуйста, введите число от 1 до 6")
                continue
            
            # Ввод числа для конвертации
            value = float(input("Введите число для конвертации: "))
            
            # Выполнение конвертации
            if choice == '1':
                result = value * 9/5 + 32
                print(f"{value}°C = {result:.2f}°F")
                
            elif choice == '2':
                result = value * 0.621371
                print(f"{value} км = {result:.2f} миль")
                
            elif choice == '3':
                result = value * 2.20462
                print(f"{value} кг = {result:.2f} фунтов")
                
            elif choice == '4':
                result = value * 0.264172
                print(f"{value} литров = {result:.2f} галлонов (US)")
                
            elif choice == '5':
                result = value * 0.011  # Примерный курс
                print(f"{value} рублей = {result:.2f} долларов")
            
            # Предложение продолжить
            continue_choice = input("\nХотите выполнить еще одну конвертацию? (да/нет): ").lower()
            if continue_choice not in ['да', 'д', 'yes', 'y']:
                print("Спасибо за использование конвертера! До свидания!")
                break
                
        except ValueError:
            print("Ошибка: пожалуйста, введите корректное число!")
        except KeyboardInterrupt:
            print("\n\nПрограмма прервана пользователем. До свидания!")
            break

if __name__ == "__main__":
    main()
