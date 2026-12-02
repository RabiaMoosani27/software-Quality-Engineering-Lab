import unittest
import time
from selenium import webdriver

class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_website(self):
        self.driver.get("https://www.google.com")

        # Example test condition
        self.assertEqual(
            self.driver.title,
            "Wrong Title"
        )

    def tearDown(self):
        if hasattr(self, "_outcome"):
            result = self._outcome.result

            if result.failures or result.errors:
                timestamp = time.strftime("%Y%m%d_%H%M%S")

                filename = "failure_" + timestamp + ".png"

                self.driver.save_screenshot(filename)

                print("Failure screenshot saved:", filename)

        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
