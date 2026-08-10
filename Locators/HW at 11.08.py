from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def pause(seconds):
    time.sleep(seconds)

driver = webdriver.Chrome()
try:
    driver.get("https://telranedu.web.app/login")
    input("Press Enter to close the browser...")

    driver.find_element(By.XPATH,"//a[@href='/home']") #to find a link HOME
    driver.find_element(By.XPATH,"//input[@placeholder='Password']") #to find the field Password
    driver.find_element(By.XPATH, "//input[@placeholder='Email' or @name='email']") #to find the field Email
    driver.find_elements(By.XPATH, "//button[@type='submit']") #to find both buttons Login & Registration


    driver.find_element(By.XPATH,"//button[text()='Registration']") #to find the button Registration by text
    reg = driver.find_element(By.XPATH,"//div[@class='login_login__3EHKB']//button[@name='registration']") #to find the button Registration by its parent div
    reg.click() #to check the button press
    pause(5)

finally:
    driver.quit()