# 💻 Laptop Price Estimator
### 🚀 Machine Learning Project 

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat&logo=python) 
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=flat&logo=streamlit) 
![Sklearn](https://img.shields.io/badge/Sklearn-Machine%20Learning-orange?style=flat&logo=scikit-learn)

## 📌 Project Overview
The **Laptop Price Estimator** is a Machine Learning web application designed to predict the market value of laptops based on technical specifications. In a market where hardware configurations vary significantly, this tool helps users estimate fair pricing for buying or selling devices.

## 🛠️ Tech Stack
* **Frontend:** Streamlit (Web UI)
* **Backend:** Python
* **Machine Learning:** Random Forest Regressor (Scikit-Learn)
* **Data Processing:** Pandas, NumPy
* **Visualization:** Matplotlib / Seaborn

## ⚙️ Key Features
* **💰 Price Prediction:** Estimates price based on Brand, RAM, CPU, Storage (SSD/HDD), and GPU.
* **📊 Data Insights:** Visualizes average pricing trends across different brands.
* **🖥️ User-Friendly UI:** Simple dropdown interface for selecting specifications.

## 🚀 How to Run Locally

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/Roaminng/Laptop-Price-Estimator.git](https://github.com/Roaminng/Laptop-Price-Estimator.git)
    cd Laptop-Price-Estimator
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the App**
    ```bash
    streamlit run app.py
    ```

## 📊 Dataset Details
The model is trained on a dataset containing specifications of various laptop brands including HP, Dell, Apple, Asus, and Lenovo.
* **Target Variable:** Price (Log-transformed for higher accuracy)
* **Input Features:** Brand, Processor Type, RAM (GB), Storage, GPU Brand, Operating System.

## 👨‍💻 Author
**Minhaj Choudhury**
* **GitHub:** [Roaminng](https://github.com/Roaminng)

---
*Built with ❤️ using Python & Streamlit*
