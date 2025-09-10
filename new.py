while True:
    from time import sleep
    from bs4 import BeautifulSoup
    from selenium import webdriver
    from selenium.webdriver.common.keys import Keys
    # Add these new imports for updated Selenium syntax
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.service import Service
    from webdriver_manager.chrome import ChromeDriverManager

    print("Started")
    # Update the driver initialization
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://www.spareroom.co.uk/")
    sleep(5)
    try:
        # Update from find_element_by_id to find_element(By.ID, ...)
        driver.find_element(By.ID, "onetrust-accept-btn-handler").click()
        sleep(1)
    except:
        pass
    
    # Update from find_element_by_xpath to find_element(By.XPATH, ...)
    driver.find_element(By.XPATH, '//*[@id="header"]/div/div[3]/div[2]/a').click()
    sleep(2)
    
    # Update all other element finding methods similarly
    login = driver.find_element(By.ID, "loginemail")
    login.send_keys("Hello@spencerlettings.co.uk")
    sleep(2)

    password = driver.find_element(By.ID, "loginpass")
    password.send_keys("24Spencer")
    sleep(2)

    # Login Button Pressed
    driver.find_element(By.ID, "sign-in-button").click()
    sleep(4)
    driver.get('https://www.spareroom.co.uk/flatshare/mylistings.pl')
    max_pages = int(driver.find_element(By.XPATH, '//*[@id="pagination"]/p/strong[2]').text)

    for pagination in range(0, max_pages, 10):
        print('Page ', int(pagination / 10))
        URL = 'https://www.spareroom.co.uk/flatshare/mylistings.pl?offset=' + str(pagination)
        driver.get(URL)
        sleep(3)

        soup = BeautifulSoup(driver.page_source, 'html.parser')

        ad_rfes = soup.find_all('span', class_='ad_ref')
        print(f'the ad refs and lenght is {len(ad_rfes)}')
        for ad in ad_rfes:
            sleep(3)
            ad_ref = str(ad.get_text().split("#")[-1]).strip()
            xpath = '//*[@id="advert-' + ad_ref + '"]/div[1]/div/button'
            try:
                print('in try block')
                driver.find_element(By.XPATH, xpath).click()
                xpath = '//*[@id="renew-' + ad_ref + '-dialog"]/div[2]/div/a'
            #     //*[@id="advert-17757147"]/div[1]/div/button
            #     //*[@id="renew-17757147-dialog"]/div[2]/div/a
            #     //*[@id="advert-17757147"]/div[1]/div/button
                sleep(3)
                driver.find_element(By.XPATH, xpath).click()
                print("Ad renewed")
            except:
                print('in except block')
                try:
                    xpath = '//*[@id="renew-' + ad_ref + '-dialog"]/button'
                    driver.find_element(By.XPATH, xpath).click()
                    print('done')
                except Exception as e:
                    print(f'Expired listing')


    driver.quit()  # Better to use quit() instead of close()
    print("All the ads have been renewed, it will run again after 1 hour")
    sleep(3600)