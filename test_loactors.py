from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()
def test_open_url(driver):
    driver.get("https://www.guvi.in/")
    driver.maximize_window()
def test_relative_xpath(driver):
   test_open_url(driver)
   courses=driver.find_element(By.XPATH,"//div[@id='solutions']/p[contains(text(),'Courses')]")
   parent = courses.find_element(By.XPATH, "parent::div")
   print("Parent Name:", parent.text)
   navbar=driver.find_element(By.XPATH,"//div[@class='⭐️f6lmuc-0 invisible absolute z-50 bg-white group-hover:visible min-w-fit rounded-b-lg dropdown-container -left-3/4']/div[2]")
   first_child = navbar.find_element(By.XPATH, ".//div[1]/p")
   print("First Child tagname:", first_child.tag_name)

   first_child.find_elements(By.XPATH, "ancestor::*")

   # following siblings
   first_child.find_elements(By.XPATH, "following-sibling::*")

   # preceding siblings
   first_child.find_elements(By.XPATH, "preceding-sibling::*")


