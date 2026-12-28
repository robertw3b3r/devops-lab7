# Лабораторная работа №7

Автоматизация сборки и тестирования с GitHub Actions.

## Проверка backend

Из каталога `backend` установите приложение и зависимости для тестирования, затем запустите тесты:

```bash
python -m pip install -e ".[test]"
python -m pytest tests/
```

Тесты используют временную SQLite-базу и не требуют запущенного PostgreSQL.

## GitHub Actions

- `Regression test` проверяет `tests/test_user.py` при создании PR в `main`.
- `Full tests` запускает все тесты при push в `main`.
- `Build and Delivery` публикует образ `DOCKERHUB_USERNAME/my-app:latest` после успешного `Full tests`.

Для публикации образа настройте в GitHub Actions переменную `DOCKERHUB_USERNAME` и секрет `DOCKERHUB_TOKEN`.

## Остальные части проекта

Подробности о Docker-сборках Java и nginx см. в `java/README.md` и `docker-compose.yml`.