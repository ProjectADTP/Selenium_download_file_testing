# Импорт модуля time для работы с задержками
import glob
import os
import time
# Импорт необходимых модулей Selenium для работы с Chrome
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
# Импорт webdriver-manager для автоматической установки драйвера Chrome последней версии
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By


CONFIG = {
    'base_url': 'https://www.testmuai.com/selenium-playground/download-file-demo/',
    'window_size': (1920, 1080)
}


LOCATORS = {
    'download_button': (By.XPATH, "//button[@type='button']"),
}


TEST_KEYS = {
    'path': 'C:\\Users\\Andrey\\PycharmProjects\\Selenium_python\\download_files\\',
    'file_name': 'LambdaTest.pdf'
    }


def get_options(): # Опции драйвера с отключенными разрешениями и уведомлениями
    options = webdriver.ChromeOptions()
    # Не открывать браузер (режим headless)
    options.add_argument("--headless")
    options.add_experimental_option("excludeSwitches", ['enable-automation'])
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "download.default_directory": TEST_KEYS.get('path'),
        "plugins.always_open_pdf_externally": True,
        "profile.password_manager_leak_detection": False,
        "profile.default_content_setting_values.notifications": 2,
        "profile.default_content_setting_values.geolocation": 2,
        "profile.default_content_setting_values.media_stream": 2,
        "translate": {"enabled": False},
    }
    options.add_experimental_option("prefs", prefs)
    return options


def test_download_file(driver, locator_button):
    # Переход на страницу документа
    driver.find_element(*locator_button).click()
    time.sleep(5)

    # Проверка наличия скачаного файла в папке
    assert os.access(TEST_KEYS.get('path') + TEST_KEYS.get('file_name'), os.F_OK), \
        'Файл должен быть в папке'
    print("Файл скачан")

    # Проверка веса скачаного файла в папке
    for file in glob.glob(os.path.join(TEST_KEYS.get('path'), '*.pdf')):
        # Если файл больше 1 Мб то он не считается пустым
        if os.path.getsize(file) > 1:
            print(f'Файл {file} не пуст')
        else:
            print(f'Файл {file} пуст')


def main(): # Основная программа
    driver = None
    try:
        # Получение web драйвера браузера Chrome
        driver = webdriver.Chrome(
            options=get_options(),
            service=ChromeService(ChromeDriverManager().install())
        )
        # Переход на указанную страницу в браузере
        driver.get(CONFIG.get('base_url'))
        # Установка размера окна браузера в разрешение 1920x1080 (FHD)
        driver.set_window_size(*CONFIG.get('window_size'))
        print("Сайт открыт\n")
        time.sleep(5)

        # Тестирование загрузки файла
        test_download_file(driver, LOCATORS.get('download_button'))
        print('Проверка загрузки файла успешно завершена')

    finally:
        if driver:
            time.sleep(1) #Задержка
            driver.quit() # Закрытие браузера
            print("\nСайт закрыт")
        else:
            print("Драйвер отсутсвует")
        # Удаление файлов из папки загрузки
        for file in glob.glob(os.path.join(TEST_KEYS.get('path'), '*.pdf')):
            os.remove(file)
            print('Очистка папки завершена')


if __name__ == '__main__':
    main()