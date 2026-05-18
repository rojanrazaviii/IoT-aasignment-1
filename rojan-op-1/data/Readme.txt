# Real-Time Bike Sharing Prediction using Kafka & Faust
## video Demo
Google Drive Demo Video: 
https://drive.google.com/file/d/1H7qsnGcAZR61mY1iTRpeRIiGy_j0uaJT/view?usp=sharing
## Overview

This project implements a real-time machine learning streaming pipeline using:

* Apache Kafka
* Faust Stream Processing
* Python
* Random Forest Regressor
* Docker

The system streams bike-sharing data through Kafka and predicts the number of bike rentals in real time using a trained machine learning model.

---

# Dataset

Bike Sharing Dataset

Source:
https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset

Dataset file used:

copy


hour.csv

---

# Machine Learning Model

Model Used:

Python


RandomForestRegressor

The model was trained offline using historical bike-sharing data and saved as:

copy


bike_model.joblib

---

# Project Components

## 1. Producer (producer.py)

The producer reads rows from the dataset and publishes them to the Kafka topic:

copy


raw-data

Each row represents bike-sharing information such as:

* season
* weather
* humidity
* temperature
* hour
* working day
* windspeed

---

## 2. Stream Processor (app.py)

Faust consumes streaming messages from the raw-data topic.

The application:

1. Receives streaming bike-sharing data
2. Loads the trained ML model
3. Predicts bike rental demand
4. Sends prediction results to the Kafka topic:

copy


predictions

---

## 3. Consumer (consumer.py)

The consumer listens to the predictions topic and prints real-time prediction results.

Example output:

copy


Received Bike Prediction:
{'predicted_bike_count': 179.58}

---

# Technologies Used

* Python
* Apache Kafka
* Faust
* Docker
* Pandas
* Scikit-learn
* Confluent Kafka Python Client

---

# How to Run the Project

## 1. Start Kafka and Zookeeper

Bash


docker compose up -d

---

## 2. Run Faust Worker

Bash


py -3.10 -m faust -A app worker -l info

---

## 3. Run Producer

Bash


py -3.10 producer.py

---

## 4. Run Consumer

Bash


py -3.10 consumer.py

---

# Real-Time Pipeline Flow

copy


Bike Sharing Dataset
        ↓
Producer
        ↓
Kafka Topic (raw-data)
        ↓
Faust Stream Processor
        ↓
Machine Learning Prediction
        ↓
Kafka Topic (predictions)
        ↓
Consumer

---

# Sample Prediction Output

copy


Received Bike Prediction:
{'predicted_bike_count': 93.9}

Received Bike Prediction:
{'predicted_bike_count': 179.58}

---

# Conclusion

This project demonstrates how machine learning can be integrated with real-time streaming systems using Kafka and Faust.

The system successfully predicts bike rental demand in real time using streaming data and a trained machine learning model.