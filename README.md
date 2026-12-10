# Кристальная оборона

Браузерная игра, объединяющая Tower Defense и Match-3.

## Запуск

Играть: https://mobigametim-bit.github.io/crystal_defence/

Откройте `index.html` через локальный веб-сервер или GitHub Pages. Стартовая страница загружает фрагменты игрового HTML из каталога `src/` и собирает их в один документ.

## Управление

- Меняйте местами соседние кристаллы кликом или перетаскиванием.
- Совпадения из трёх и более кристаллов запускают соответствующие атаки башни.
- Четыре кристалла создают бомбу, пять — радугу, комбинация L/T — крест.
- После 7 секунд бездействия подсвечивается возможный ход.
- Если допустимых ходов не осталось, поле полностью перемешивается.

## Структура

- `index.html` — загрузчик игры для GitHub Pages.
- `src/game-01.txt` … `src/game-08.txt` — последовательные фрагменты исходного HTML.
- `.github/workflows/pages.yml` — автоматическая публикация на GitHub Pages после push в `main`.

Чтобы собрать исходный HTML локально, склейте файлы `src/game-*.txt` по порядку в один файл.


## Animated crystals

Three animated crystal sheets are currently integrated:

- `assets/crystal_fire.png` — fire
- `assets/crystal_ice.png` — ice
- `assets/crystal_lightning.png` — lightning

Each sheet is a transparent 1024×1024 PNG with 16 frames in a 4×4 grid. The Pages build runs `scripts/apply_crystal_sprites.py` after assembling the game HTML. Poison and light crystals remain on their existing static visuals until their sheets are added.
