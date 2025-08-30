import requests
from bs4 import BeautifulSoup
import xlsxwriter as excel
from time import sleep
import fake_useragent

user = fake_useragent.UserAgent().random
headers = {"user-agent": user}

# создание таблицы excel
workbook = excel.Workbook(r"C:\Users\ИЛЬЯ-ПК1\Desktop\DataBase_casio_1.xlsx")
page = workbook.add_worksheet("часы")
page.set_column("A:A", 10)   # номер(айди)
page.set_column("B:B", 15)   # серия
page.set_column("C:C", 20)   # название
page.set_column("D:D", 50)   # ссылка
page.set_column("E:E", 20)   # размер
page.set_column("F:F", 10)   # вес
row = 0
column = 0

number = 0
# link = "https://www.casio.com/intl/watches/all.filter.K84vKnGqtC0oykxO9ckv98hMzwAA/"
# response = requests.get(link, headers=headers).text
# я вручную скопировал html код с главной страницы, проскролив ее до конца и нажав "сохранить страницу как..."
with open("Watches _ CASIO.html", "r", encoding="utf-8") as file:
    src = file.read()
soup = BeautifulSoup(src, "lxml")
li_list = soup.find("ul", class_="cmp-product_panel_list__items").find_all("li")
all_number = len(li_list)
for li in li_list:
    try:
        number += 1
        page.write(row, column, number)
        sleep(2.5)
        title = li.find("div", class_="cmp-product_panel__title").text
        page.write(row, column+1, title)
        name = li.find("div", class_="cmp-product_panel__code").text
        page.write(row, column+2, name)
        href = li.find("div", class_="cmp-product_panel__inner").find("a").get("href")
        page.write(row, column+3, href)

        # проходится по карточкам товаров
        response = requests.get(href, headers=headers).text
        soup = BeautifulSoup(response, "lxml")
        size = soup.find_all("div", class_="p-product_detail-spec-accordion__panel-item-cont")[0].text
        page.write(row, column+4, size)
        weigh = soup.find_all("div", class_="p-product_detail-spec-accordion__panel-item-cont")[1].text
        page.write(row, column+5, weigh)
        row += 1
        print(str(number) + ")" + "\n" + title + "\n" + name + "\n" + href + "\n" + size + "\n" + weigh)
        print(f"обработано: {number} страниц \nосталось обработать: {all_number-number} страниц \n")
    except:
        print("исключение")

workbook.close()































