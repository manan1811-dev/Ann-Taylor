import requests as re

def request(url):
    headers={
        'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
        'referer':'https://www.anntaylor.com/clothing/tops-and-blouses/cata000010/perfect-shirt/387660.html',
        'accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7'
    }

    responce=re.get(url,headers=headers)
    # print(responce.status_code)
    if responce.status_code==200:
        return responce.text
    else:
        print("Error!!")