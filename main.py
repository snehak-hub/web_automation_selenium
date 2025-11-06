import os

from selenium import webdriver
from selenium.webdriver.chrome.service  import Service
from selenium.webdriver.chrome.options  import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class WebAutomation:
    def __init__(self):
        # define drivers, options ,and service
        chrome_option = Options()
        chrome_option.add_argument("--disable-search-engine-choice-screen")

        download_path = os.getcwd()
        prefs = {'download.default_directory': download_path}
        chrome_option.add_experimental_option("prefs", prefs)

        service = Service('chromedriver-win32/chromedriver.exe')
        self.driver = webdriver.Chrome(options=chrome_option, service=service)

    def login(self,username,password):
        # Load the web page
        self.driver = self.driver
        self.driver.get('https://demoqa.com/login')

        # Locate username and password and  login button
        username_field = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.ID, 'userName')))
        password_field = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.ID, 'password')))
        login_button = self.driver.find_element(By.ID, 'login')

        # fill in username and paasword and click the button
        username_field.send_keys('username')
        password_field.send_keys('password')
        self.driver.execute_script("arguments[0].click();", login_button)

    def fill_form(self,fullname, email,current_address,permanent_address):
        # Locate elements dropdown and Textbox
        elements = (WebDriverWait(self.driver, 10).
                    until(
            EC.visibility_of_element_located((By.XPATH, '//*[@id="app"]/div/div/div/div[1]/div/div/div[1]/span/div'))))
        elements.click()

        text_box = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.ID, 'item-0')))
        text_box.click()

        # Locate form fields
        fullname_field = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.ID, 'userName')))
        email_field = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.ID, 'userEmail')))
        current_address_field = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.ID, 'currentAddress')))
        permanent_address_field = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.ID, 'permanentAddress')))
        submit_button = self.driver.find_element(By.ID, 'submit')

        # fill in  the form fields
        fullname_field.send_keys(fullname)
        email_field.send_keys(email)
        current_address_field.send_keys(current_address)
        permanent_address_field.send_keys(permanent_address)
        self.driver.execute_script("arguments[0].click();", submit_button)

    def download(self):
        # Locate download nd upload button
        self.driver = self.driver
        upload_download = (WebDriverWait(self.driver, 10).
                           until(EC.visibility_of_element_located((By.ID, 'item-7'))))
        upload_download.click()
        download_button = self.driver.find_element(By.ID, 'downloadButton')
        self.driver.execute_script("arguments[0].click();", download_button)

    def close(self):
        self.driver.quit()


if __name__ == "__main__":
    webautomation = WebAutomation()
    webautomation.login('snehakumbhar','snehak@2015')
    webautomation.fill_form("sneha kumbhar","sneha@23gmail.com","street1","street2")
    webautomation.download()
    webautomation.close()






