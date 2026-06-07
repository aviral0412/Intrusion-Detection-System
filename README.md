 Intrusion Detection System (IDS)

## Overview

This project is a Machine Learning-based Intrusion Detection System (IDS) developed using Python, Flask, Pandas, Scikit-Learn, and Matplotlib.

The system analyzes network traffic data and classifies it as either Normal Traffic or Malicious Traffic (Attack) using a Random Forest Classifier trained on the NSL-KDD dataset.

## Features

* Detects malicious network traffic
* Uses Random Forest Machine Learning algorithm
* Web-based interface built with Flask
* Visualizes attack and normal traffic distribution
* Utilizes NSL-KDD cybersecurity dataset

## Technologies Used

* Python
* Flask
* Pandas
* Scikit-Learn
* Matplotlib

## Dataset

* NSL-KDD Dataset
* KDDTrain+.txt
* KDDTest+.txt

## Project Structure

IDS_Project/
│
├── app.py
├── ids.py
├── index.html
├── graph.png
│
├── KDDTrain+.txt
└── KDDTest+.txt

## How to Run

1. Install dependencies:

pip install flask pandas scikit-learn matplotlib

2. Run the application:

py app.py

3. Open your browser and visit:

http://127.0.0.1:5000

## Future Enhancements

* Real-time network traffic monitoring
* Deep Learning-based attack detection
* User input-based traffic analysis
* Advanced attack classification

## Author

Aviral Singh

Cybersecurity Enthusiast | Electronics & Communication Engineering Student

GitHub: https://github.com/aviral0412
