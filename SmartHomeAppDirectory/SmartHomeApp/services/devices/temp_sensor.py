import adafruit_dht, board

DHT_SENSOR = adafruit_dht.DHT11(board.D4) #DHT11 Sensor is connected to Pi

#@app.route('/api/sensor/dht')
def get_dht_sensor():
    try:
        temperature = DHT_SENSOR.temperature
        humidity = DHT_SENSOR.humidity
        if humidity is not None and temperature is not None:
            return {
                'temperature' : round(temperature, 1),
                'humidity' : round(humidity, 1),
                'unit': 'C'
            }, 200
        return {'error' : 'Sensor did not return'}, 500
    except RuntimeError as e:
        return {'error': str(e)}, 500