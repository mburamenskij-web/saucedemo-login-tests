# Автоматизация тестов для SauceDemo

Проект автоматизации тестирования логина на сайте [SauceDemo](https://www.saucedemo.com/) с использованием Python, Playwright и Pytest.

## Структура проекта

- `pages/`: Page Object модели
- `tests/`: Тесты и фикстуры
- `Dockerfile`: Конфигурация для запуска в контейнере
- `requirements.txt`: Зависимости

## Предварительные требования

### Для локального запуска
- Python 3.10+
- Java 8+ ([скачать](https://adoptium.net/))
- Allure CLI ([инструкция по установке](https://allurereport.org/docs/install/))

### Для запуска в Docker
- Docker ([скачать](https://www.docker.com/products/docker-desktop/))
- Java 8+ и Allure CLI — только если нужен просмотр отчёта

## Установка и запуск

### Локальный запуск

1.  **Установите зависимости:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Установите браузеры Playwright:**
    ```bash
    playwright install
    ```

3.  **Запустите тесты:**
    ```bash
    pytest --alluredir=allure-results
    ```

4.  **Просмотр отчета Allure:**
    ```bash
    allure serve allure-results
    ```

### Запуск в Docker

1.  **Соберите образ:**
    ```bash
    docker build -t saucedemo-tests .
    ```

2.  **Запустите контейнер (без сохранения отчёта):**
    ```bash
    docker run saucedemo-tests
    ```

3.  **Запустите контейнер с сохранением Allure-отчёта:**

    **PowerShell (Windows):**
    ```powershell
    docker run -v "${PWD}/allure-results:/app/allure-results" saucedemo-tests
    ```

    **Bash (Linux/macOS):**
    ```bash
    docker run -v "$(pwd)/allure-results:/app/allure-results" saucedemo-tests
    ```

4.  **Просмотр отчёта:**
    ```bash
    allure serve allure-results
    ```

> ⚠️ **Windows + Git Bash**: возможны проблемы с путями при монтировании. Рекомендуется использовать PowerShell.
