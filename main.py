from time import  sleep


from selenium.common import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver import Chrome, ChromeOptions, Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


def wait_element(browser, delay=3, by=By.TAG_NAME, value=None):
    try:
        return WebDriverWait(browser, delay).until(
            expected_conditions.presence_of_element_located((by, value))
        )
    except TimeoutException:
        return None


chrome_path = ChromeDriverManager().install()
# options = ChromeOptions()
# options.headless = True
# options.add_argument('--headless')
service = Service(executable_path=chrome_path)
browser = Chrome(service=service)

KEYWORDS = ['дизайн', 'фото', 'web', 'python']
browser.get('https://habr.com/ru/articles')
sleep(3)


articles_list1 = browser.find_elements(by=By.CSS_SELECTOR, value='article.tm-articles-list__item')

for article in articles_list1:
    information = (wait_element(browser=article, by=By.CSS_SELECTOR, value='div.tm-article-snippet')
                   .text)
    if any(str(w).lower() == word for word in information.lower().split() for w in KEYWORDS):
        data = wait_element(browser=article, by=By.CSS_SELECTOR, value='time').get_attribute('title')
        title = wait_element(browser=article, by=By.CSS_SELECTOR,value='a.tm-title__link').text
        link = wait_element(browser=article, by=By.CSS_SELECTOR,value='a.tm-title__link').get_attribute('href')
        print(f'{data} — {title} — {link}')



