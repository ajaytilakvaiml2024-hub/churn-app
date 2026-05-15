# 📊 Customer Churn Risk Analytics Dashboard

An AI-powered machine learning dashboard that predicts customer churn risk and provides actionable insights for customer retention strategies.

---

## 🚀 Project Overview

Customer churn is one of the biggest challenges faced by subscription-based businesses such as telecom, banking, SaaS, and e-commerce companies. This project helps organizations identify customers who are likely to leave the service and take preventive actions before churn occurs.

This system uses:
- Machine Learning for churn prediction
- Data analytics for insights
- Interactive dashboard visualization
- Risk scoring and recommendations

---

# 🎯 Features

✅ Customer churn prediction using Machine Learning  
✅ Churn probability score (%)  
✅ Low / Medium / High risk classification  
✅ Interactive Streamlit dashboard  
✅ Feature importance visualization  
✅ Customer retention recommendations  
✅ Real-time prediction support  
✅ Easy deployment and scalability  

---

# 🧠 Machine Learning Workflow

```text
Customer Data
      ↓
Data Preprocessing
      ↓
Feature Engineering
      ↓
Model Training
      ↓
Churn Prediction
      ↓
Risk Analytics Dashboard
      ↓
Business Decision Making
```

---

# 🛠️ Tech Stack

## 👨‍💻 Programming Language
- Python

## 📚 Libraries & Frameworks
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib

## 🤖 Machine Learning
- Random Forest Classifier

## 📊 Visualization
- Streamlit Charts

## 🗄️ Database
- CSV Dataset (can be upgraded to MySQL/PostgreSQL)

---

# 📂 Project Structure

```bash
customer_churn_project/
│
├── app.py                  # Streamlit dashboard
├── churn_model.py          # ML model training
├── churn_data.csv          # Dataset
├── churn_model.pkl         # Saved model
├── scaler.pkl              # Feature scaler
├── encoders.pkl            # Label encoders
├── requirements.txt        # Dependencies
└── README.md               # Project documentation
```

---

# 📁 Dataset Information

The dataset contains customer-related information such as:

| Feature | Description |
|---|---|
| Gender | Male/Female |
| SeniorCitizen | Senior citizen status |
| Partner | Whether customer has partner |
| Dependents | Dependents status |
| Tenure | Number of months using service |
| MonthlyCharges | Monthly bill amount |
| TotalCharges | Total amount paid |
| Contract | Subscription contract type |
| PaymentMethod | Payment mode |
| Churn | Target variable |

---

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/customer-churn-dashboard.git
cd customer-churn-dashboard
```

---

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Train the Machine Learning Model

```bash
python churn_model.py
```

This generates:
- `churn_model.pkl`
- `scaler.pkl`
- `encoders.pkl`

---

## 4️⃣ Run Streamlit Dashboard

```bash
streamlit run app.py
```

---

# 📊 Dashboard Functionalities

## 🔹 Churn Prediction
Predicts whether a customer is likely to churn.

## 🔹 Risk Score
Displays churn probability percentage.

## 🔹 Risk Classification
- 🟢 Low Risk
- 🟠 Medium Risk
- 🔴 High Risk

## 🔹 Feature Importance
Visualizes the most influential features affecting churn.

## 🔹 Retention Recommendations
Provides business suggestions to reduce churn.

---

# 📈 Machine Learning Model

## Model Used
- Random Forest Classifier

## Evaluation Metrics
- Accuracy
- Precision
- Recall
- F1 Score

---

# 🔐 Security & Privacy

- Data preprocessing and anonymization supported
- Secure model serialization using Joblib
- Scalable architecture for enterprise deployment

---

# 🚀 Future Enhancements

- Deep Learning (LSTM) integration
- Real-time customer monitoring
- Cloud deployment (AWS/Azure/GCP)
- Power BI integration
- Automated email retention campaigns
- Explainable AI (XAI) support

---

# 🏢 Industry Applications

## 📱 Telecom
Prevent SIM porting and subscription cancellation.

## 🏦 Banking
Identify customers likely to close accounts.

## 💻 SaaS Platforms
Reduce subscription churn.

## 🛒 E-commerce
Improve customer retention and engagement.

---

# 🎓 Learning Outcomes

By building this project, you will learn:
- Machine Learning model development
- Data preprocessing techniques
- Predictive analytics
- Dashboard development using Streamlit
- Business intelligence concepts
- Customer behavior analysis

---

# 👨‍💻 Author

**Ajay Tilak V**

---

# 📜 License

This project is licensed under the MIT License.

---

# ⭐ Contribution

Contributions, suggestions, and improvements are welcome!

```bash
Fork the repository
Create a new branch
Commit your changes
Push to your branch
Create a Pull Request
```

---

# 📬 Contact

For queries or collaboration:

📧 Email: ajaytilak0207@gmail.com
🔗 GitHub: https://github.com/ajaytilakvaiml2024-hub/churn-app
