import json
import glob

# 1. Собираем все файлы с историей
all_tracks = []

# Ищем все файлы, которые начинаются с 'history_' и заканчиваются на '.json'
for filename in sorted(glob.glob('history_*.json')):
    print(f" Загружаю {filename}...")
    with open(filename, 'r', encoding='utf-8') as file:
        data = json.load(file)

        # Определяем, где лежат треки
        if isinstance(data, list):
            tracks = data
        elif isinstance(data, dict) and 'tracks' in data:
            tracks = data['tracks']
        elif isinstance(data, dict) and 'items' in data:
            tracks = data['items']
        else:
            print(f" Неизвестная структура в {filename}, показываю ключи:")
            print(data.keys())
            continue

        all_tracks.extend(tracks)
        print(f"   Добавлено {len(tracks)} треков")

# 2. Сохраняем объединенный файл
with open('likes_full.json', 'w', encoding='utf-8') as f:
    json.dump(all_tracks, f, ensure_ascii=False, indent=2)

print(f"\n Объединено ВСЕГО треков: {len(all_tracks)}")
print(" Результат сохранен в likes_full.json")