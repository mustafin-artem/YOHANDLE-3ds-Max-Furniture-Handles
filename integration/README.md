# YOHANDLE · интеграция с мебельными конструкторами

[JSON v1](https://raw.githubusercontent.com/mustafin-artem/YOHANDLE-3ds-Max-Furniture-Handles/main/docs/handles.v1.json) · [Пример подбора](https://mustafin-artem.github.io/YOHANDLE-3ds-Max-Furniture-Handles/select.html) · [Лицензия](../LICENSE.md)

## Проверить за минуту

Python 3, стандартная библиотека. Скачайте import_handles.py и запустите в отдельной папке.

```sh
python3 import_handles.py --collection Line --centers 128
```

Каждая строка вывода — JSON с артикулом, размерами и ссылками на коллекцию. Для локальной копии добавьте `--file handles.v1.json`. Для сохранения укажите `--db yohandle-cache.sqlite` с отдельным файлом. Импорт транзакционно заменяет содержимое только таблицы yohandle_v1 в указанном кеше. Не подключайте его напрямую к производственной базе.

## Контракт v1

- Снимок каталога. Версия структуры version, дата данных as_of. При обновлении проверяйте их и сохраняйте последнюю исправную копию. Нет цен и остатков.
- products — варианты, идентификатор в каталоге YOHANDLE — sku. Сохраняйте выбранный артикул и размеры в спецификации проекта. Не заменяйте выбранный артикул при обновлении.
- centers_mm — межцентровое расстояние. length_mm, width_mm и height_mm — отдельные габариты. null означает отсутствие данных. Не интерпретируйте его как ноль или одно отверстие.
- collections[product.collection] содержит preview при наличии и downloads с url, sha256. Изображения и ZIP относятся к коллекции целиком. До распаковки сверяйте SHA-256. Форматы f3d и fr3d требуют отдельной проверки совместимости.
- automatic_drilling=false. Нет привязки конкретного меша к артикулу, ориентации и схемы сверления. Предлагайте выбор файла вручную, не создавайте управляющие программы.
- Начните с отображения данных и ссылок на оригинал. Если планируется распространение файлов в составе продукта, заранее сверьте условия лицензии.

## Example

Line128Ni · 128 mm between centers · 168 × 12 × 33 mm. Filter locally by centers_mm, persist the SKU in the bill of materials and offer the collection download. Preview images illustrate the collection. Never derive manufacturing data from meshes.
