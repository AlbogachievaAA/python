from selenium import webdriver
from selenium.webdriver.common.by import By
import json

driver = webdriver.Chrome()
driver.get('http://books.toscrape.com/')
allbooks = []

for m in range(5):
    
    for book in driver.find_elements(By.CLASS_NAME, 'product_pod'):
        b_title = book.find_element(By.TAG_NAME, 'a')
        b_title = book.get_attribute('title')
        allbooks.append({
            'Название': book.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title"),
            'Цена': book.find_element(By.CLASS_NAME, 'price_color').text,
            'Наличие': book.find_element(By.CLASS_NAME, 'instock').text
        })
    
    if m < 4:
        driver.find_element(By.CLASS_NAME, 'next').find_element(By.TAG_NAME, 'a').click()

with open('books.json', 'w', encoding='utf-8') as f:
    json.dump(allbooks, f, ensure_ascii=False, indent=4)

driver.get('http://books.toscrape.com/index.html')

found = False
for i in range(5):
    books = driver.find_elements(By.CLASS_NAME, 'product_pod')
    
    for book in books:
        title = book.find_element(By.TAG_NAME, 'h3').find_element(By.TAG_NAME, 'a')
        b_title = title.get_attribute('title')
        
        if 'Thirst' in b_title:
            title.click()
            found = True
            break
    
    if found:
        break
    
    if i < 4:
        next_button = driver.find_element(By.CLASS_NAME, 'next')
        next_link = next_button.find_element(By.TAG_NAME, 'a')
        next_link.click()

if found:
    driver.save_screenshot('t_book.png')
else:
    print("Книга не найдена")

driver.quit()