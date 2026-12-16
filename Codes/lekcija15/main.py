from flask import Flask, render_template, request

import requests

import os

app = Flask(__name__)

# Handler
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == "GET":
        return render_template('index.html')

    if request.method == "POST":
        # API klic zahteva 3 parametre
        
        
        ## Kraj 
        city = request.form.get('city')

        #Merska enota: metric ali imperial
        units = "metric"

        # API ključ
        api_key = os.environ.get("API_KEY")

        # URL za klic/zahtevek ki vklučuje zgornje 3 parametre 
                url = "https://api.openweathermap.org/data/2.5/weather?q={0}&units={1}&appid={2}".format(city, units, api_key)

        # Klic/zahtevek , povratne infi sharnjene v spremeljivki
        data = requests.get(url=url)

        print(data.json())

        return render_template('index.html', data=data.json())


if __name__ == "__main__":
    app.run()