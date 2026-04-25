import queue
import time
import random

request_queue = queue.Queue()
request_id_counter = 1

def generate_request():
    global request_id_counter
    if random.choice([True, False]):
        request_name = f"Заявка №{request_id_counter}"
        print(f"Генерація: {request_name} додана до черги.")
        request_queue.put(request_name)
        request_id_counter += 1
    else:
        print("Нових заявок наразі немає.")

def process_request():
    if not request_queue.empty():
        current_request = request_queue.get()
        print(f"Обробка: {current_request} у процесі...")
        
        time.sleep(1) 
        print(f"Завершено: {current_request} успішно оброблена.")
    else:
        print("Черга порожня: Всі заявки оброблені, оператори відпочивають.")

def main():
    print("--- Система обробки заявок запущена ---")
    print("Натисніть Ctrl+C для виходу з програми.\n")
    
    try:
        while True:
            generate_request()
            process_request()
            print("-" * 40)
            
            time.sleep(1.5)
    except KeyboardInterrupt:
        print("\n--- Робота системи завершена. Гарного дня! ---")

if __name__ == "__main__":
    main()