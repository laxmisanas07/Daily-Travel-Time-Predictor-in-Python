# 🚍 Daily Travel Time Predictor

## 📌 Project Description

The Daily Travel Time Predictor is a simple data science project that estimates travel time based on distance, time of day, and traffic conditions. It uses a Linear Regression machine learning model to analyze data and generate predictions.

---

## 🎯 Objective

* To predict travel time using machine learning
* To understand relationships between distance, traffic, and time
* To apply data science concepts in a real-life scenario

---

## 🛠️ Technologies Used

* Python
* Pandas
* Scikit-learn

---

## 📊 Dataset

The dataset is created in CSV format (`travel_data.csv`) and contains the following columns:

* Distance (in km)
* Time_of_Day (0 = Morning, 1 = Afternoon, 2 = Evening, 3 = Night)
* Traffic_Level (1 = Low, 2 = Medium, 3 = High)
* Travel_Time (in minutes)

---

## ⚙️ How It Works

1. Load dataset using Pandas
2. Preprocess data (clean column names)
3. Split data into training and testing sets
4. Train Linear Regression model
5. Predict travel time for new inputs

---

## ▶️ How to Run

1. Make sure Python is installed
2. Install required libraries:

   ```
   pip install pandas scikit-learn
   ```
3. Run the program:

   ```
   python travel_predictor.py
   ```

---
## Output

### Travel Predictor
![Output 1](image.png)

---
## 📌 Example Input

* Distance: 8 km
* Time of Day: Evening (2)
* Traffic: High (3)

## 📌 Example Output

Estimated Travel Time: ~33 minutes

---

## 📈 Results

The model successfully predicts travel time based on input parameters. Although the dataset is small, it demonstrates the working of machine learning models effectively.

---

## 📚 Conclusion

This project shows how machine learning can be applied to solve real-world problems like travel time estimation. It also helps in understanding key data science concepts.

---

## 👩‍💻 Author

Laxmi Sanas 
