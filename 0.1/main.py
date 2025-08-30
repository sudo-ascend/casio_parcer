from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium_stealth import stealth
import time
import xlsxwriter as excel
import pandas as pd
import requests
from bs4 import BeautifulSoup




options = webdriver.ChromeOptions()
options.add_argument("start-maximized")

# options.add_argument("--headless")

options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)
browser = webdriver.Chrome(options=options)

stealth(browser,
        languages=["en-US", "en"],
        vendor="Google Inc.",
        platform="Win32",
        webgl_vendor="Intel Inc.",
        renderer="Intel Iris OpenGL Engine",
        fix_hairline=True,
        )

# workbook = excel.Workbook("DataBase_casio_2.xlsx")
# page = workbook.add_worksheet("description")
# row1 = 0
# col1 = 0


file = "DataBase_casio_1.xlsx"
tbl = pd.read_excel(file)
row = 0
col = 0

file = "DataBase_casio_2.xlsx"
tbl1 = pd.read_excel(file)



url = "http://wp/wp-admin/edit.php?post_type=product"
browser.get(url)
time.sleep(1)
browser.find_elements(By.CLASS_NAME, "input")[0].send_keys("admin")
browser.find_elements(By.CLASS_NAME, "input")[1].send_keys("admin")
browser.find_element(By.ID, "wp-submit").click()
browser.find_element(By.CLASS_NAME, "page-title-action").click()
while row <= 10:
    # browser.get("http://wp/wp-admin/media-upload.php?post_id=120&type=image&TB_iframe=1&width=753&height=830")
    # browser.find_element(By.ID, "plupload-browse-button").click()
    # подгрузка картинок дело геморное, мне лень

    browser.find_elements(By.TAG_NAME, "body")[1].find_element(By.TAG_NAME, "p").send_keys(tbl1.at[row, "description"])
    browser.find_elements(By.TAG_NAME, "body")[2].find_element(By.TAG_NAME, "p").send_keys(tbl1.at[row, "description"])
    browser.find_element(By.ID, "_product_url").send_keys("2500")
    browser.find_element(By.ID, "publish").click()
    browser.find_element(By.ID, "titlediv").find_element(By.TAG_NAME, "input").send_keys(tbl.at[row, "name"])
    browser.find_element(By.ID, "new-tag-product_tag").send_keys(tbl.at[row, "tag"])
    browser.find_element(By.ID, "tagsdiv-product_tag").find_element(By.CLASS_NAME, "jaxtag").find_element(By.CLASS_NAME,"button").click()
    row += 1


# while row <= 10:
#     a = 0
#     try:
#         link = tbl.at[row, "href"]
#         response = requests.get(link).text
#         soup = BeautifulSoup(response, "lxml")
#         li = soup.find_all("li", class_="p-product_detail-visual__itm")
#         for i in li:
#             if a <= 5:
#                 png = "https://www.casio.com" + i.find("img").get("src")
#                 print(png)
#                 p = requests.get(png)
#                 out = open(fr"C:\Users\ИЛЬЯ-ПК1\PycharmProjects\парсинг\avtomatizacia magasina\png\{tbl.at[row, "name"] + str(a)}.jpg", "wb")
#                 out.write(p.content)
#                 out.close()
#                 a += 1
#                 time.sleep(3)
#         description = soup.find("div", class_="p-product_detail-feature-txt").find("p").text
#         page.write(row1, col1, description.replace("  ", ""))
#         row += 1
#         row1 += 1
#         time.sleep(3)
#     except:
#         print("на каком-то этапе возникла ошибка!")
#         row += 1
#         row1 += 1
#         time.sleep(3)
#
# workbook.close()



