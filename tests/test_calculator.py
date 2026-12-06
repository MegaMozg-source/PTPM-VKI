import unittest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from src.calculator_page import CalculatorPage

class TestCalculator(unittest.TestCase):

    def setUp(self):
        # Запуск Chrome в безголовом режиме
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")

        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.implicitly_wait(5)
        self.page = CalculatorPage(self.driver)
        self.page.open()

    def tearDown(self):
        self.driver.quit()

    def test_addition(self):
        self.page.enter_first_number(10)
        self.page.enter_second_number(5)
        self.page.select_operation("+")
        time.sleep(0.5)  # Даем AngularJS время обновить текст на экране
        self.assertEqual(self.page.get_result(), "10 + 5 = 15")

    def test_subtraction(self):
        self.page.enter_first_number(10)
        self.page.enter_second_number(5)
        self.page.select_operation("-")
        time.sleep(0.5)
        self.assertEqual(self.page.get_result(), "10 - 5 = 5")

    def test_multiplication(self):
        self.page.enter_first_number(10)
        self.page.enter_second_number(5)
        self.page.select_operation("*")
        time.sleep(0.5)
        self.assertEqual(self.page.get_result(), "10 * 5 = 50")

    def test_division(self):
        self.page.enter_first_number(10)
        self.page.enter_second_number(5)
        self.page.select_operation("/")
        time.sleep(0.5)
        self.assertEqual(self.page.get_result(), "10 / 5 = 2")

    def test_division_by_zero(self):
        self.page.enter_first_number(10)
        self.page.enter_second_number(0)
        self.page.select_operation("/")
        time.sleep(0.5)
        self.assertEqual(self.page.get_result(), "10 / 0 = null")

    def test_negative_numbers(self):
        self.page.enter_first_number(-5)
        self.page.enter_second_number(3)
        self.page.select_operation("+")
        time.sleep(0.5)
        self.assertEqual(self.page.get_result(), "-5 + 3 = -2")

if __name__ == "__main__":
    unittest.main()
