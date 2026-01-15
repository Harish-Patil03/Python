
import os
from urllib.request import *
from bs4 import BeautifulSoup

def scarpe_images(url):
    folder_name = "scraped_images"

    if not os.path.exists(folder_name):
        os.mkdir(folder_name)

    try:

        htmldata = urlopen(url)
        soup = BeautifulSoup(htmldata,'lxml')
        images = soup.find_all('img')

        for index , item in enumerate(images):
            img_url = item['src']

            if img_url.startswith('//'):
                img_url = 'https:'+img_url
            elif img_url.startswith('/'):
                img_url = url + img_url.lstrip('/')

            img_name = f"image_{index}.jpg"
            img_path = os.path.join(folder_name,img_name)

            urlretrieve(img_url,img_path)

            print("DOWNLOADED :",img_url)
    except Exception as err:
        print("Error while scrapping :",err)


def main():
    url = 'https://www.amazon.in/?tag=msndeskabkin-21&ref=pd_sl_1tmvcmz30t_e&adgrpid=1329311168025487&hvadid=83082214468070&hvnetw=o&hvqmt=e&hvbmt=be&hvdev=c&hvlocint=&hvlocphy=149333&hvtargid=kwd-83082829756950:loc-90&hydadcr=5650_2377261&mcid=6233a7c588f136ff9af0c63d9f6745bc'
    print("----- DSDA AUTOMATION SCRIPT -----")
    print("-------- DSDA IMAGE SCRAPER --------")

    
    print("IMAGE SCRAPTING INITIATED !!!")

    scarpe_images(url)
    print()
    print("IMAGE SCRAPING DONE !!!")



if __name__ == "__main__":
    main()
