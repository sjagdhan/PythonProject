CONTENTS OF THIS FILE
-------------------------------------------------------------------------------------
 * Introduction
 * Requirements
 * Recommended modules
 * Installation
 * Configuration
 * Procedure
 * Troubleshooting
 * FAQ
 * Maintainers
 * LICENSE
-------------------------------------------------------------------------------------

 * Introduction
------------------------------------------------------------------------------------- 
 This document explains the necessary information to get started with automated
 login on org firewall and MicroStrategy Web URLs.

 * Requirements
------------------------------------------------------------------------------------- 
- python
- ChromeDriver.exe
 
 * Recommended modules
------------------------------------------------------------------------------------- 
 Run below command in cmd to install selenium and yaml library

pip install --trusted-host=pypi.python.org --trusted-host=pypi.org --trusted-host=files.pythonhosted.org --trusted-host file.pythonhosted.org selenium
pip install --trusted-host=pypi.python.org --trusted-host=pypi.org --trusted-host=files.pythonhosted.org --trusted-host file.pythonhosted.org pyyaml
pip install --trusted-host=pypi.python.org --trusted-host=pypi.org --trusted-host=files.pythonhosted.org --trusted-host file.pythonhosted.org pytimedinput
pip install --trusted-host=pypi.python.org --trusted-host=pypi.org --trusted-host=files.pythonhosted.org --trusted-host file.pythonhosted.org pandas
pip install --trusted-host=pypi.python.org --trusted-host=pypi.org --trusted-host=files.pythonhosted.org --trusted-host file.pythonhosted.org keyring
pip install --trusted-host=pypi.python.org --trusted-host=pypi.org --trusted-host=files.pythonhosted.org --trusted-host file.pythonhosted.org pyinstaller==5.6.2


 * Installation
------------------------------------------------------------------------------------- 
Extract the website_login. zip file and place the downloaded ChromeDriver in it.

 * Configuration
------------------------------------------------------------------------------------- 
1) Store your username in Environment variables

Go to --> Control Panel\User Accounts\User Accounts --> select " Change my Environment variable" -->

under User varaible for <<your GID>>  --> select "NEW" --> add variable Name: globalSecretUser

--> add variable value : <<your GID>> --> click OK.

(note: globalSecretUser <-- is case sensitive. Please take care while copying it)

2) Store your password in Credential Manager

Go to --> Control Panel\User Accounts\Credential Manager\Add a Generic Credential

add values in below fields :

Interet or network address : system
User Name : <Your UID>
Password : <your system password>


(note: system <-- is case sensitive. Please take care while copying it)


3) make sure the folder contains file in structure below:

|--- website_login
|---|--- chromedriver.exe
|---|--- Monitoring.py
|---|--- FireWallLoginAutomation.py
|---|--- MSYLoginAutomation.py
|---|--- readme.txt
|---|--- All the .CSV file containing sites FireWall & MSY URL   

Note: Please don't change file name of all .CSV file. You can add/update/delete 
Firewall and MSY URL in .CSV file.

 * Procedure
------------------------------------------------------------------------------------- 
 Go to windows command prompt and change directory to your extracted folder.
 
Run below command first thing in the morning:

	python Monitoring.py


you can Run below commands in sequence too:

	python FireWallLoginAutomation.py
	python MSYLoginAutomation.py


 * Troubleshooting
------------------------------------------------------------------------------------- 
 Please refer the word document : FW_and_MSY_Login_Automation.docx  (not present)
 It contains procedure and known errors. For any other issues not found in document,
 Please report it. you can find the report person's emailID in below document.


 * FAQ
------------------------------------------------------------------------------------- 
1) I don't have python installed
A) Please reach out to service desk to get standalone software to get installed

2) Can I add another/update the existing firewall and MSY web URL in .csv file of 
respective squad/zone in future?
A) Yes, you can! 

3) Can I add other application URL in .CSV file to login?
A) NO! you can't. As the Python code for firewall and MSY web url have been written
   to capture web component of their login page. You would be able to open the page
   in chrome browser, but it won't login as it would not find the web component. 


 * MAINTAINERS
------------------------------------------------------------------------------------- 
 Current Maintainers : Srikanth Jagdhane
 
 * REPORT
 ------------------------------------------------------------------------------------ 
 Email : 
 
  * License
------------------------------------------------------------------------------------- 
 AUTHOR/S : Srikanth Jagdhane
 