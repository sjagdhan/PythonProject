#import all the necessary libraries
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import WebDriverException
from pytimedinput import timedInput
import keyring
import os
import sys
import yaml
import csv

#Present the options to user to select their zone/squad
print ("-----------------------------------------------------------------------")
print ("-----------This script helps to auto login to firewall links-----------")
print ("-----------------------------------------------------------------------")
print ("-------------------select the squad/site/zone--------------------------")
print ("select 1 for Zone1")
print ("select 2 for Zone2")
print ("select 3 for Zone3")
print ("select 4 for Zone4")
print ("select 5 for Zone4")
print ("select 0 for All sites firewall")

option, timedOut = timedInput("Please, do enter something: ")
if(timedOut):
    print("Timed out when waiting for input, selected 1 by default.")
    option = "1"
else:
    print(f"User-input: '{option}'")

if option == "1": 
    print("Option selected : " + option)
    file = '1_FW_URLS.csv'
elif option == "2": 
    print("Option selected : " + option)
    file = '2_FW_URLS.csv'
elif option == "3": 
    print("Option selected : " + option)
    file = '3_FW_URLS.csv'
elif option == "4": 
    print("Option selected : " + option)
    file = '4_FW_URLS.csv'
elif option == "5": 
    print("Option selected : " + option)
    file = '5_FW_URLS.csv'
elif option == "0": 
    print("Option selected : " + option)
    file = '0_FW_URLS.csv'
else: 
    sys.exit('Please select the correct option!')

myFWUserID = os.environ.get('globalSecretUser')
myFWPassword = keyring.get_password("system", myFWUserID)
delay = 10 # seconds
options = webdriver.ChromeOptions()
options.add_experimental_option('excludeSwitches', ['enable-logging'])
driver = webdriver.Chrome(options=options)

#define login function
def login(url, usernameId, username, passwordId, password, submit_buttonId):
   driver.set_page_load_timeout(10)
   driver.get(url)
   driver.implicitly_wait(delay)
   driver.find_element(By.ID, "LoginUserPassword_auth_username").send_keys(username)
   driver.find_element(By.ID, "LoginUserPassword_auth_password").send_keys(password)
   driver.find_element(By.ID, "UserCheck_Login_Button").click()
   driver.switch_to.new_window()

#Parse firewall URLs present in CSV files 
try:
    with open(file,'rt') as f:
        data = csv.reader(f)
        for row in data:
            print(row)
            try:
                login(row[0], "LoginUserPassword_auth_username", myFWUserID, "LoginUserPassword_auth_password", myFWPassword, "UserCheck_Login_Button")
            except WebDriverException:
                print ("WebDriverException has been occurred!")
                continue
            except TimeoutException:
                print ("Loading took too much time!")
                continue
            except NoSuchElementException:
                print ("NoSuchElementException has been occurred!")
                continue
except IOError:
    print ("Error: can\'t find CSV file containing Firewall URL\'s") 
else:
    print ("read CSV file successfully")