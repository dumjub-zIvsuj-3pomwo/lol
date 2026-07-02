#1
import tkinter as tk
from tkinter import messagebox
import requests
import json


class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Погода")
        self.root.geometry("300x280")

        # Интерфейс
        tk.Label(root, text="🌤️ Погода", font=("Arial", 20)).pack(pady=10)

        self.entry = tk.Entry(root, font=("Arial", 14), width=15)
        self.entry.pack(pady=5)
        self.entry.bind("<Return>", lambda e: self.get_weather())

        tk.Button(root, text="Узнать", font=("Arial", 12),
                  bg="#3498db", fg="white", command=self.get_weather).pack(pady=5)

        self.result = tk.Label(root, text="", font=("Arial", 14), justify="center")
        self.result.pack(pady=20)

        self.status = tk.Label(root, text="Введите город", font=("Arial", 10), fg="gray")
        self.status.pack(side=tk.BOTTOM)

    def get_weather(self):
        city = self.entry.get().strip()
        if not city:
            messagebox.showwarning("Ошибка", "Введите город")
            return

        try:
            # Сначала получаем координаты города
            geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=ru"
            geo_response = requests.get(geo_url, timeout=5)

            if geo_response.status_code == 200:
                geo_data = geo_response.json()

                if geo_data.get('results'):
                    result = geo_data['results'][0]
                    lat = result['latitude']
                    lon = result['longitude']
                    city_name = result.get('name', city)
                    country = result.get('country', '')

                    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&timezone=auto"
                    weather_response = requests.get(weather_url, timeout=5)

                    if weather_response.status_code == 200:
                        weather_data = weather_response.json()
                        temp = weather_data['current_weather']['temperature']


                        weather_code = weather_data['current_weather'].get('weathercode', 0)
                        desc = self.get_weather_description(weather_code)

                        self.result.config(text=f"{city_name}, {country}\n🌡️ {temp}°C\n{desc}")
                        self.status.config(text="Обновлено")
                    else:
                        self.result.config(text="Ошибка получения погоды")
                        self.status.config(text="Ошибка API")
                else:
                    self.result.config(text="❌ Город не найден")
                    self.status.config(text="Проверьте название")
            else:
                self.result.config(text="Ошибка геокодинга")
                self.status.config(text="Ошибка")

        except requests.exceptions.ConnectionError:
            self.result.config(text="❌ Нет интернета")
            self.status.config(text="Проверьте подключение")

        except Exception as e:
            self.result.config(text="❌ Ошибка")
            self.status.config(text=str(e)[:30])

    def get_weather_description(self, code):
        descriptions = {
            0: "☀️ Ясно",
            1: "🌤️ Преимущественно ясно",
            2: "⛅ Переменная облачность",
            3: "☁️ Пасмурно",
            45: "🌫️ Туман",
            48: "🌫️ Туман",
            51: "🌧️ Морось",
            53: "🌧️ Морось",
            55: "🌧️ Морось",
            61: "🌧️ Дождь",
            63: "🌧️ Дождь",
            65: "🌧️ Дождь",
            71: "❄️ Снег",
            73: "❄️ Снег",
            75: "❄️ Снег",
            80: "🌧️ Ливень",
            81: "🌧️ Ливень",
            82: "🌧️ Ливень",
            95: "⛈️ Гроза",
            96: "⛈️ Гроза",
            99: "⛈️ Гроза"
        }
        return descriptions.get(code, "☁️ Облачно")


root = tk.Tk()
app = WeatherApp(root)
root.mainloop()

#2
import tkinter as tk
from tkinter import messagebox
import requests
import urllib.parse


def get_facts():
    city = city_entry.get().strip()
    if not city:
        messagebox.showerror("Ошибка", "Введите город")
        return

    info_label.config(text="Загрузка...")
    root.update()

    try:
        url = f"https://ru.wikipedia.org/w/api.php?action=query&titles={urllib.parse.quote(city)}&prop=extracts&exintro=1&explaintext=1&format=json&origin=*"
        data = requests.get(url, timeout=10).json()

        page = None
        for pid, pdata in data.get('query', {}).get('pages', {}).items():
            if int(pid) > 0:
                page = pdata
                break

        if not page:
            info_label.config(text="❌ Город не найден")
            return

        text = page.get('extract', '')
        if len(text) > 400:
            text = text[:400] + '...'

        info_label.config(text=f"🏛️ {page.get('title')}\n\n{text}")

    except:
        info_label.config(text="❌ Ошибка")


# Окно
root = tk.Tk()
root.title('Исторические факты')
root.geometry('400x350')

tk.Label(root, text='Исторические факты', font=('Arial', 18, 'bold')).pack(pady=10)

city_entry = tk.Entry(root, font=('Arial', 14), width=20)
city_entry.pack(pady=5)
city_entry.bind('<Return>', lambda e: get_facts())

tk.Button(root, text='Найти', font=('Arial', 12), command=get_facts).pack(pady=5)

info_label = tk.Label(
    root,
    text='Введите город',
    font=('Arial', 12),
    wraplength=350,
    justify='left',
    relief='solid',
    padx=10,
    pady=10
)
info_label.pack(pady=10, padx=20, fill='both', expand=True)

root.mainloop()
