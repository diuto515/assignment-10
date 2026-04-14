from flask import Flask, jsonify

app = Flask(__name__)

# Database sân bay mẫu
airports = [
    {"icao": "LFLL", "name": "Lyon Saint-Exupery Airport", "city": "Lyon", "country": "FR"},
    {"icao": "EGLL", "name": "Heathrow Airport", "city": "London", "country": "GB"},
    {"icao": "KLAX", "name": "Los Angeles International Airport", "city": "Los Angeles", "country": "US"},
]


@app.route("/airport/<icao_code>")
def get_airport(icao_code):
    for airport in airports:
        if airport["icao"] == icao_code.upper():
            return jsonify(airport)

    return jsonify({"error": "Airport not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)