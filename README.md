# 💰 Gold Price Prediction using Machine Learning

## 📌 Overview

This project predicts gold prices using a **Random Forest Regressor** model based on financial indicators such as stock indices, commodity prices, and currency exchange rates.

It includes:

* Data preprocessing
* Model training
* Model saving (`.pkl`)
* Interactive web app using Streamlit

---

## 🚀 Features

* 📊 Data analysis & visualization
* 🤖 Machine Learning model (Random Forest Regressor)
* 💾 Model persistence using Joblib
* 🌐 User-friendly web interface with Streamlit

---

## 🧠 Model Used

* **Random Forest Regressor**

  * Handles non-linear relationships well
  * Robust to overfitting
  * Works great with tabular financial data

---

## 📂 Dataset

The dataset contains features like:

* SPX (S&P 500 Index)
* USO (Oil Price)
* SLV (Silver Price)
* EUR/USD (Currency Rate)
* GLD (Gold Price - Target)

---

## 🛠️ Tech Stack

* Python 🐍
* Pandas & NumPy
* Scikit-learn
* Matplotlib & Seaborn
* Streamlit

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/gold-price-prediction.git
cd gold-price-prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Then open the local URL shown in terminal.

---

## 💡 Usage

1. Enter input values (SPX, USO, SLV, EUR/USD)
2. Click on **Predict**
3. Get the predicted gold price instantly

---

## 📁 Project Structure

```
project/
│
├── app.py                # Streamlit UI
├── gold_model.pkl             # Trained ML model
├── gld_price_data.csv    # Dataset
├── notebook.ipynb        # Model training
```

## 📈 Future Improvements

* Add more financial indicators
* Improve model accuracy with hyperparameter tuning
* Deploy using Docker / Cloud
* Add real-time data fetching

---

## 🙌 Acknowledgements

Dataset and financial indicators inspired by real-world market data.

---

⭐ If you like this project, consider giving it a star!
