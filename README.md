# 🌸 Iris Flower Classification

An end-to-end Machine Learning project that predicts Iris flower species using flower measurements. Built with Python, Scikit-learn and Streamlit, and deployed on Streamlit Community Cloud.

**Live Demo:** [Try the Iris Flower Classifier](https://iris-flower-classifier-wd4aacdkwmruana7shk5kx.streamlit.app)

**GitHub Repository:** [View Source Code](https://github.com/naveenprabhus-dev/iris-flower-classifier)

---

## 📌 Project Overview

This project demonstrates the complete Machine Learning lifecycle, from data preparation and exploratory analysis to model training, feature engineering, evaluation and deployment.

The application accepts four flower measurements and predicts one of three Iris species:

- Iris Setosa
- Iris Versicolor
- Iris Virginica

The project uses the Iris dataset, containing 150 observations, four numerical features and three target classes.

## ✨ Features

- Interactive Streamlit application.
- Four numerical inputs for flower measurements.
- Custom feature engineering.
- Machine Learning pipeline using Scikit-learn.
- K-Nearest Neighbors classification.
- Hyperparameter tuning using GridSearchCV.
- Model serialization and loading using Joblib.
- Cloud deployment through Streamlit Community Cloud.

## 🧰 Technologies Used

| Category | Technology |
|---|---|
| Programming | Python |
| Data manipulation | NumPy, Pandas |
| Machine Learning | Scikit-learn |
| Model serialization | Joblib |
| Web application | Streamlit |
| Version control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

## 📊 Dataset

The project uses the built-in Iris dataset from Scikit-learn.

**Dataset characteristics:**

- Total observations: 150
- Input features: 4
- Target classes: 3

| Feature | Description |
|---|---|
| Sepal Length | Length of the sepal in cm |
| Sepal Width | Width of the sepal in cm |
| Petal Length | Length of the petal in cm |
| Petal Width | Width of the petal in cm |

## ⚙️ Machine Learning Workflow

The project follows an end-to-end Machine Learning workflow:

1. Dataset loading and exploration.
2. Data preparation and preprocessing.
3. Exploratory Data Analysis.
4. Model training and comparison.
5. Hyperparameter tuning using GridSearchCV.
6. Custom feature engineering.
7. Pipeline construction.
8. Model evaluation.
9. Model serialization using Joblib.
10. Streamlit application development and deployment.

## 🧪 Feature Engineering

Two additional features were created to provide the model with more information:

**Sepal Area**

`Sepal Area = Sepal Length × Sepal Width`

**Petal Area**

`Petal Area = Petal Length × Petal Width`

These features are incorporated into the final Scikit-learn pipeline.

## 🤖 Model Development and Evaluation

Three classification algorithms were evaluated:

| Model | Test Accuracy |
|---|---:|
| K-Nearest Neighbors (Original) | 100% |
| Support Vector Machine | 96.67% |
| Logistic Regression | 93.33% |
| Tuned K-Nearest Neighbors | 96.67% |

### Hyperparameter Tuning

GridSearchCV was used to tune the KNN classifier.

**Selected parameters:**

- `n_neighbors = 3`
- `p = 1`
- `weights = uniform`

Best cross-validation accuracy: **96.67%**

Final tuned pipeline test accuracy: **96.67%**

The original KNN model achieved 100% test accuracy, while the tuned version achieved 96.67% on the same reported test evaluation. Hyperparameter tuning therefore did not improve the test accuracy.

### Final Machine Learning Pipeline

The final pipeline consists of:

`Feature Engineering → StandardScaler → Tuned KNN Classifier`

The complete pipeline was serialized into a Joblib file for reuse during application deployment.

## 🖥️ Streamlit Application

The deployed application allows users to:

1. Enter sepal length and width.
2. Enter petal length and width.
3. Click the prediction button.
4. View the predicted Iris species.

**Live Application:** [Open the deployed application](YOUR_STREAMLIT_APP_URL)

## 📁 Project Structure

```text
iris-flower-classifier/
│
├── app.py
├── model_utils.py
├── iris_flower_pipeline.joblib
├── requirements.txt
├── .gitignore
└── README.md
```

| File | Purpose |
|---|---|
| `app.py` | Streamlit application |
| `model_utils.py` | Custom feature engineering function |
| `iris_flower_pipeline.joblib` | Serialized trained ML pipeline |
| `requirements.txt` | Project dependencies |
| `.gitignore` | Files excluded from version control |
| `README.md` | Project documentation |

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd iris-flower-classifier
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will be available at:

`http://localhost:8501`

## ☁️ Deployment

The application is deployed using Streamlit Community Cloud.

Deployment workflow:

1. Push the project files to GitHub.
2. Connect the GitHub repository to Streamlit Community Cloud.
3. Select `app.py` as the application entry point.
4. Deploy the application.
5. Access the application through its public URL.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Building an end-to-end Machine Learning pipeline.
- Comparing classification algorithms.
- Feature engineering and data preprocessing.
- Hyperparameter optimization.
- Model evaluation using classification metrics.
- Saving and reusing trained ML models.
- Developing interactive ML applications.
- Deploying Machine Learning applications to the cloud.

## 🔮 Future Improvements

- Add interactive data visualizations.
- Display model confidence scores where appropriate.
- Include a confusion matrix and classification report.
- Improve application interface and user experience.
- Add automated testing for the prediction pipeline.

---

**Built with Python, Scikit-learn and Streamlit.**
