# 🛒 Supermarket Sales Category Prediction

A **Machine Learning-based Supermarket Sales Prediction System** that analyzes supermarket transaction data and classifies sales into **Low, Medium, and High** categories. The project implements an end-to-end machine learning workflow including **data preprocessing, feature engineering, model training, evaluation, and Streamlit deployment**.

---

## 📌 Project Overview

The objective of this project is to build a classification model that can predict the sales category of a supermarket transaction based on customer, product, and transaction-related attributes.

The project demonstrates how machine learning can be applied to retail data to identify sales patterns and support data-driven decision-making.

### Key Objectives

* Analyze supermarket transaction data
* Perform data cleaning and preprocessing
* Conduct exploratory data analysis
* Create sales categories using transaction totals
* Transform categorical and numerical features
* Train a Random Forest classification model
* Evaluate model performance
* Save the trained model using Joblib
* Deploy the model through an interactive Streamlit application

---

## 🛠️ Technologies Used

* **Python**
* **Pandas** – Data manipulation and analysis
* **NumPy** – Numerical operations
* **Scikit-learn** – Machine learning and preprocessing
* **Matplotlib** – Data visualization
* **Seaborn** – Statistical visualization
* **Random Forest Classifier** – Classification algorithm
* **Joblib** – Model serialization
* **Streamlit** – Model deployment
* **Jupyter Notebook** – Development and experimentation

---

## 🤖 Machine Learning Workflow

```text
Supermarket Sales Dataset
          ↓
Data Cleaning
          ↓
Exploratory Data Analysis
          ↓
Sales Category Creation
          ↓
Feature Selection
          ↓
Train-Test Split
          ↓
Data Preprocessing
          ↓
One-Hot Encoding + Scaling
          ↓
Random Forest Classifier
          ↓
Model Evaluation
          ↓
Save Model with Joblib
          ↓
Streamlit Application
          ↓
Sales Category Prediction
```

---

## 📊 Dataset

The project uses supermarket transaction data containing information related to:

* Branch
* City
* Customer Type
* Gender
* Product Line
* Unit Price
* Quantity
* Rating
* Total Sales

The dataset contains both **categorical and numerical features**, making it suitable for demonstrating a complete preprocessing and machine learning pipeline.

---

## 🎯 Target Variable

A new target variable called **`Sales_Category`** is created from the transaction's `Total` value.

The sales transactions are divided into three categories using quantile-based categorization:

```text
Low
Medium
High
```

This transforms the problem into a **multi-class classification task**.

---

## 🔧 Data Preprocessing

The project uses a structured Scikit-learn preprocessing pipeline.

### Categorical Features

Categorical variables are processed using:

* Missing-value imputation
* **One-Hot Encoding**
* `handle_unknown="ignore"`

### Numerical Features

Numerical variables are processed using:

* Missing-value imputation
* **StandardScaler**

### Pipeline

A **ColumnTransformer** combines the numerical and categorical preprocessing steps into a single workflow.

This ensures that the same transformations are consistently applied during both training and prediction.

---

## 🧠 Machine Learning Model

### Random Forest Classifier

The primary model used in this project is **Random Forest Classifier**.

The model is configured with:

```text
n_estimators = 100
class_weight = balanced
random_state = 42
```

Random Forest was selected because it can effectively handle classification problems involving multiple features and nonlinear relationships.

---

## 📈 Model Performance

The trained Random Forest model achieved approximately:

### **89.5% Test Accuracy**

Performance was evaluated using:

* Accuracy
* Precision
* Recall
* F1-Score
* Classification Report
* Confusion Matrix

Approximate class-wise performance:

| Sales Category       | Precision | Recall | F1-Score |
| -------------------- | --------: | -----: | -------: |
| High                 |      0.93 |   0.94 |     0.93 |
| Low                  |      0.95 |   0.87 |     0.91 |
| Medium               |      0.82 |   0.88 |     0.85 |
| **Overall Accuracy** |           |        | **0.90** |

---

## 🌐 Streamlit Application

The trained model is deployed through an interactive **Streamlit web application**.

Users can provide transaction information such as:

* Branch
* City
* Customer Type
* Gender
* Product Line
* Unit Price
* Quantity
* Rating

The application processes the input through the trained preprocessing pipeline and predicts whether the transaction belongs to the **Low, Medium, or High** sales category.

### Application Flow

```text
User Input
    ↓
Input Processing
    ↓
Feature Transformation
    ↓
Trained Random Forest Model
    ↓
Prediction
    ↓
Low / Medium / High
```

---

## 📁 Project Structure

```text
Supermarket-Sales-Prediction/
│
├── supermarket_sales_sample500.csv
├── supermarket_sales -.csv
│
├── pipelinemodel.ipynb
│
├── modelapps.py
│
├── sales_pipeline_model.pkl
├── rfc_pipeline.joblib
├── label_encoders.pkl
│
├── requirements.txt
│
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/supermarket-sales-prediction.git
```

### 2. Navigate to the Project

```bash
cd supermarket-sales-prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Start the Streamlit application using:

```bash
streamlit run modelapps.py
```

The application will open in your browser.

---

## 🧪 Example Input

Example transaction:

```text
Branch: A
City: Yangon
Customer Type: Member
Gender: Female
Product Line: Food and beverages
Unit Price: 70
Quantity: 5
Rating: 8.5
```

The trained model processes these features and returns a predicted sales category:

```text
Prediction: High
```

---

## 📈 Evaluation

The model performance is analyzed using a **confusion matrix** and classification metrics.

These evaluation techniques help determine how well the model distinguishes between:

```text
Low Sales
Medium Sales
High Sales
```

---

## 🚀 Future Improvements

* Compare Random Forest with XGBoost, Logistic Regression, and other classifiers
* Perform hyperparameter optimization
* Add cross-validation
* Build interactive sales dashboards
* Add feature importance analysis
* Include real-time sales data
* Deploy the application to a cloud platform
* Add automated model retraining

---

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

* Python for Data Science
* Pandas and NumPy
* Data cleaning and preprocessing
* Exploratory Data Analysis
* Feature engineering
* Categorical encoding
* Feature scaling
* Random Forest classification
* Model evaluation
* Scikit-learn Pipelines
* Model serialization using Joblib
* Streamlit deployment

---

## 👩‍💻 Author

**Swanjal Rawat**

**B.Tech Computer Science & Engineering**
**Data Science | Machine Learning | Generative AI**

