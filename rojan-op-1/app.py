import faust
import json
import pandas as pd
import joblib

# Load trained ML model
model = joblib.load("bike_model.joblib")

# Create Faust app
app = faust.App(
    'bike-sharing-app',
    broker='kafka://localhost:9092',
    value_serializer='raw'
)

# Kafka topics
raw_topic = app.topic('raw-data')
predictions_topic = app.topic('predictions')

# Stream processor
@app.agent(raw_topic)
async def process(stream):

    async for event in stream:

        data = json.loads(event)

        df = pd.DataFrame([data])

        prediction = model.predict(df)[0]

        result = {
            "predicted_bike_count": round(float(prediction), 2)
        }

        await predictions_topic.send(
            value=json.dumps(result).encode('utf-8')
        )

        print(f"Prediction sent: {result}")


if __name__ == '__main__':
    app.main()