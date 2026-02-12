from flask import Flask, request, jsonify
import json

from Myblueprints.cars_apikey_bp import cars_apikey_bp
from Myblueprints.program_messy_bp import program_messy_bp

app = Flask(__name__)
app.register_blueprint(program_messy_bp, url_prefix='/api/v2/cars')
app.register_blueprint(cars_apikey_bp, url_prefix='/api/v2/cars/apikey')

#Metod för att hämta all data
@app.route('/', methods=['GET'])
def get_cars():
    #Öppnar cars.json
    with open('cars.json', 'r')as get_data:
        data=json.load(get_data)
    return jsonify(data), 200

#Metod för att hämta en enstaka bils data
@app.route('/<car_license>', methods=['GET'])
def get_specific_car(car_license):
    with open('cars.json', 'r')as get_data:
        data= json.load(get_data)
    #Går igenom listan för att se ifall någon matchar
    for car in data:
        #Om samma regnr som skrivs in hittades skrivs bara den ut
        if car['license'] == car_license:
            return jsonify(car), 200
    #Felmeddelande ifall ingen bil hittades
    return jsonify({'error':'Hittades inte'}), 404

#Metiod för att ta bort bilar ur JSON filen
@app.route('/<car_license>', methods=['DELETE'])
def delete_cars(car_license):
    with open('cars.json', 'r') as get_data:
        data = json.load(get_data)
    #skapar en ny lista att lagra bilarna i
    new_data= []
    for car in data:
        #lägger till alla bilar förutom vald bil i nya listan
        if car['license']!= car_license:
            new_data.append(car)
        #Uppdaterar json.filen med den nya listan
    with open('cars.json', 'w') as get_data:
        json.dump(new_data, get_data, indent=4)
        return jsonify({'message':'Bil borttagen'}), 200
    #Om registreringsnummret inte finns skrivs felmeddelande ut
    return jsonify({"error": "Ingen bil hittades"}), 404

#funktion för att lägga till en bil i json filen
@app.route('/', methods=['POST'])
def add_cars():
    with open('cars.json', 'r') as get_data:
        data=json.load(get_data)
    new_car= request.json
    #Append för att lägga till ett element i listan i JSON filen
    data.append(new_car)
    with open('cars.json','w') as get_data:
        #Dumpa all ny data i JSON filen
        json.dump(data, get_data, indent=4)
    return jsonify(new_car), 201

#Metod för att redigera bilar i listan
@app.route('/<car_license>', methods=['PUT'])
def edit_cars(car_license):
    with open ('cars.json', 'r') as edit_car:
        data = json.load(edit_car)
        edited_car = request.json
        #Om regnr som användaren skrivit in matchar uppdateras datan
        for car in data:
            if car['license']== car_license:
                car.update(request.json)
    #Dumpar all ny data i JSON filen
    with open ('cars.json', 'w') as edit_car:
        json.dump(data, edit_car, indent=4)
    return jsonify(edited_car), 201


if __name__ == '__main__':
    app.run(debug=True)