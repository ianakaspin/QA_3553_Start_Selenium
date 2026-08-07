#var1
from selenium.webdriver.common.by import By

# page_url = "file:///D:/21.index.html" #вариант привязан к локальному компьютеру, нельзя делиться
from pathlib import Path
from selenium import webdriver

html_file = Path(__file__).parent / "21.index.html"
page_url = html_file.as_uri()


driver = webdriver.Chrome()

try:
    driver.get(page_url)

    input("Press Enter to close the browser...")

    button = driver.find_element(By.TAG_NAME,"button")
    button_1 = driver.find_element(By.CSS_SELECTOR, "button")

    print(button.tag_name)
    print(button.text)

    links = driver.find_elements(By.TAG_NAME, "a")
    links_1 = driver.find_elements(By.CSS_SELECTOR, "a")
    print(len(links))

    for link in links:
        print(link.text)

    print(len(links_1))
    for link in links_1:
        print(link.text)

    print(button_1.tag_name)
    print(button_1.text)

#driver.close() #закроет только одно окно
finally:
    driver.quit() #закрывает все окна и сам браузер

#by class

    container = driver.find_element(By.CLASS_NAME,"container")
    container_1 = driver.find_element(By.CSS_SELECTOR, ".container")
    print("container class: ", container.get_attribute("class"))

#by id
    nav = driver.find_element(By.ID,"nav")
    nav_1 = driver.find_element(By.CSS_SELECTOR,"#nav")

    print("NAV id: ",nav.tag_name)
    print("NAV id: ", nav_1.tag_name)

    #в локаторах создать файл про фонбук: открыть браузер, открыть сайт, искать элементы:
    #by tag name, by class, by id двумя способами: by tag name, by CSS

    

