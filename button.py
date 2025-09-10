while True:
    from time import sleep
    from bs4 import BeautifulSoup
    from selenium import webdriver
    from selenium.webdriver.common.keys import Keys
    
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.service import Service
    from webdriver_manager.chrome import ChromeDriverManager

    print("Started")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

    # driver = webdriver.Chrome('./chromedriver')
    driver.get("https://www.spareroom.co.uk/")
    sleep(5)
    try:
        driver.find_element_by_id("onetrust-accept-btn-handler").click()
        sleep(1)
    except:
        pass
    driver.find_element_by_xpath('//*[@id="header"]/div/div[3]/div[2]/a').click()
    sleep(2)
    login = driver.find_element_by_id("loginemail")
    login.send_keys("Hello@spencerlettings.co.uk")
    sleep(2)

    password = driver.find_element_by_id("loginpass")
    password.send_keys("24Spencer")
    sleep(2)

    # Login Button Pressed
    driver.find_element_by_id("sign-in-button").click()
    sleep(4)
    driver.get('https://www.spareroom.co.uk/flatshare/mylistings.pl')
    max_pages = int(driver.find_element_by_xpath('//*[@id="pagination"]/p/strong[2]').text)

    for pagination in range(0, max_pages, 10):
        print('Page ', int(pagination / 10))
        URL = 'https://www.spareroom.co.uk/flatshare/mylistings.pl?offset=' + str(pagination)
        driver.get(URL)
        sleep(3)

        soup = BeautifulSoup(driver.page_source, 'html.parser')

        ad_rfes = soup.find_all('span', class_='ad_ref')
        for ad in ad_rfes:
            sleep(3)
            ad_ref = str(ad.get_text().split("#")[-1]).strip()
            xpath = '//*[@id="advert-' + ad_ref + '"]/div[1]/div[2]/button'
            try:
                driver.find_element_by_xpath(xpath).click()
                xpath = '//*[@id="renew-' + ad_ref + '-dialog"]/div[2]/div/a'
                sleep(3)
                driver.find_element_by_xpath(xpath).click()
                print("Ad renewed")
            except:
                try:
                    xpath = '//*[@id="renew-' + ad_ref + '-dialog"]/button'
                    driver.find_element_by_xpath(xpath).click()
                except:
                    pass

    driver.close()
    print("All the ads has been renewed, it will run again after 1 hour")
    sleep(3600)