from flask import Flask, render_template,request
import requests
 
app=Flask(__name__)

API_KEY="YOUR_API_KEY"
BASE_URL="http://api.openweathermap.org/data/2.5/weather?"

@app.route('/', methods=['GET','POST'])
def index():
    if request.method=='POST':
        city=request.form['city']
        if city:
            url=f"{BASE_URL}q={city}&appid={API_KEY}&units=metric"
            response=requests.get(url)
            if response.status_code ==200:
                data=response.json()
                print(data)
                weather_data={
                    "city": data["name"],
                    "temperature":data["main"]["temp"],
                    "description":data["weather"][0]["description"],
                    "icon":data["weather"][0]["icon"]
                }
            else:
                weather_data={f"error!! {city} not Found. Error {response.status_code}"}


    return render_template("index.html",weather=weather_data)

if __name__=="__main__":
    app.run(debug=True) 