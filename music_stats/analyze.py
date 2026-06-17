import json
from collections import Counter

# 1. Загружаем объединенный файл с лайками
with open('likes_full.json', 'r', encoding='utf-8') as file:
    tracks = json.load(file)

print(f" Загружено треков: {len(tracks)}")

# 2. Собираем имена исполнителей и названия треков
artists = []
song_titles = []

for track in tracks:
    # Извлекаем исполнителей
    if 'artists' in track:
        for artist in track['artists']:
            artists.append(artist['name'])
    elif 'artist' in track:
        artists.append(track['artist'])

    # Извлекаем название трека
    if 'title' in track:
        song_titles.append(track['title'])
    elif 'name' in track:
        song_titles.append(track['name'])

# 3. Считаем топ-10
top_artists = Counter(artists).most_common(10)
top_songs = Counter(song_titles).most_common(10)

# 4. Выводим результаты
print("\n Топ-10 исполнителей (из лайков):")
for i, (name, count) in enumerate(top_artists, 1):
    print(f"{i}. {name} — {count} трек(а)")

print("\n🎵 Топ-10 треков (из лайков):")
for i, (title, count) in enumerate(top_songs, 1):
    print(f"{i}. {title} — {count} раз(а)")

# 5. Сохраняем статистику
stats = {
    'top_artists': top_artists,
    'top_songs': top_songs,
    'total_tracks': len(tracks)
}

with open('stats_likes.json', 'w', encoding='utf-8') as f:
    json.dump(stats, f, ensure_ascii=False, indent=2)

print(f"\n Итоговое количество треков: {len(tracks)}")
print(" Статистика сохранена в stats_likes.json")