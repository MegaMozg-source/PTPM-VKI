import unittest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from src.calculator_page import CalculatorPage  # Убедись, что путь импорта верный (src или pages)


class TestCalculator(unittest.TestCase):

    def setUp(self):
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

        expected = "10 + 5 = 15"
        actual = self.page.wait_for_result(expected)
        self.assertEqual(actual, expected)

    def test_subtraction(self):
        self.page.enter_first_number(10)
        self.page.enter_second_number(5)
        self.page.select_operation("-")

        expected = "10 - 5 = 5"
        actual = self.page.wait_for_result(expected)
        self.assertEqual(actual, expected)

    def test_multiplication(self):
        self.page.enter_first_number(10)
        self.page.enter_second_number(5)
        self.page.select_operation("*")

        expected = "10 * 5 = 50"
        actual = self.page.wait_for_result(expected)
        self.assertEqual(actual, expected)

    def test_division(self):
        self.page.enter_first_number(10)
        self.page.enter_second_number(5)
        self.page.select_operation("/")

        expected = "10 / 5 = 2"
        actual = self.page.wait_for_result(expected)
        self.assertEqual(actual, expected)

    def test_division_by_zero(self):
        self.page.enter_first_number(10)
        self.page.enter_second_number(0)
        self.page.select_operation("/")

        expected = "10 / 0 = null"
        actual = self.page.wait_for_result(expected)
        self.assertEqual(actual, expected)

    def test_negative_numbers(self):
        self.page.enter_first_number(-5)
        self.page.enter_second_number(3)
        self.page.select_operation("+")

        expected = "-5 + 3 = -2"
        actual = self.page.wait_for_result(expected)
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
