import requests

api_key = "YOUR_API_KEY"

city = input()

url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"

try:
    response = requests.get(url)
    data = response.json()

    if data["cod"] != "200":
        print("Invalid city or country name")
    else:
        seen_dates = set()
        count = 0

        for i in data["list"]:
            date = i["dt_txt"].split(" ")[0]

            if date not in seen_dates:
                seen_dates.add(date)
                print(date, i["main"]["temp"], i["weather"][0]["description"])
                count += 1

            if count == 3:
                break

except:
    print("Error fetching data")
