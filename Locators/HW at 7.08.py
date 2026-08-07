#написать поиск элементов по названию, классу и id на странице login сайта PhoneBook

from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
try:
    driver.get("https://telranedu.web.app/login")
    input("Press Enter to close the browser...")

    button = driver.find_element(By.TAG_NAME,"button")
    button_1 = driver.find_element(By.CSS_SELECTOR, "button")
    a = driver.find_element(By.CSS_SELECTOR, "a")
    links = driver.find_elements(By.TAG_NAME, "a")
    for link in links:
        print(link.text)

    print(button.tag_name)
    print(button.text)
    print(button_1.tag_name)
    print(a.text)
finally:
    driver.quit()


