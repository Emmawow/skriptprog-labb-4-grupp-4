from flask import Blueprint, request, jsonify
import json

cars_apikey_bp = Blueprint('cars_apikey_bp', __name__)

VALID_API_KEY = 'GMI35S'

#checkar ifall användaren skrivit in apikey, om inte kommer felmeddelande
@cars_apikey_bp.before_request
def check_api_key():
    api_key = request.headers.get('x-api-key')

    if not api_key:
        api_key = request.args.get('api_key')

    if api_key != VALID_API_KEY:
        return jsonify({
            'error':'unauthorized',
            'message':'Please use the valid API key to continue'
        }), 401

#Metod för att hämta all data
@cars_apikey_bp.route('/', methods=['GET'])
def get_cars():
    #Öppnar cars.json
    with open('cars.json', 'r')as get_data:
        data=json.load(get_data)
    return jsonify(data), 200

#Metod för att hämta en enstaka bils data
@cars_apikey_bp.route('/<car_license>', methods=['GET'])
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
@cars_apikey_bp.route('/<car_license>', methods=['DELETE'])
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
@cars_apikey_bp.route('/', methods=['POST'])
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
@cars_apikey_bp.route('/<car_license>', methods=['PUT'])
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
