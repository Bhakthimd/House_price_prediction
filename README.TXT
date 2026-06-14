HOUSE RENT PREDICTION SYSTEM

Description:
This project predicts house rental prices for a particular area using machine learning.
It uses property features such as location, number of rooms, bathrooms, parking spaces,
furnishing status, and floor level to estimate rent.

Technologies Used:
- Python
- Machine Learning
- Random Forest Regressor
- CatBoost Regressor
- Flask
- HTML, CSS, JavaScript

Project Structure:
- app.py : Flask backend
- train_model.py : Model training
- model.pkl : Trained model
- templates/index.html : Frontend UI
- static/script.js : Frontend logic

How to Run:
1. Install required libraries
2. Run train_model.py to train the model
3. Run app.py to start the Flask server
4. Open browser and visit http://127.0.0.1:5000/

Model Evaluation:
Models were evaluated using RMSE and k-fold cross-validation.
CatBoost Regressor achieved better accuracy.

Conclusion:
The system provides accurate and real-time house rent predictions
and can be used as a decision-support tool in real estate.

Author:
Bhakthi MD
