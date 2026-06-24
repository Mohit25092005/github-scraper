from selenium import webdriver
import time
from selenium.webdriver.common.by import By
time.sleep(2)
driver= webdriver.Chrome()

driver.get("https://github.com/snarktank")
repo="https://github.com/snarktank"

res=driver.find_elements(By.CLASS_NAME, "repo")

links=[]
repolinks=[]
sh_files=[]
def opener(last):
    driver.get(last)
    raw = driver.find_element(By.CLASS_NAME, "prc-Button-Label-FWkx3")
    raw.click()
    html=driver.page_source
    html1=f"{html}"
    if "Iteration" in html1:
        print("Iteration found")
    else:
        print("failed")

for i in res:
    links.append(i.text)

for l in links:
    repo_page=f"{repo}/{l}"
    repolinks.append(repo_page)

for j in repolinks:
    # time.sleep(5)
    driver.get(f"{j}")
    res2=driver.find_elements(By.CLASS_NAME, "Link--primary")
    for k in res2:
        sh_files.append(k.text)

    for h in sh_files:
        if ".sh" in h:
            last= f"{j}/blob/main/{h}"
            opener(last)


print(repolinks)
driver.quit()
