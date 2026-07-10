# 📊 EDA + Insight Report on Udemy Course Data

An end-to-end **Exploratory Data Analysis (EDA)** project built using **Python, Pandas, Matplotlib, and Seaborn** to uncover actionable insights from the Udemy Courses dataset.

The project analyzes course performance, learner engagement, pricing strategy, publishing trends, and subject popularity, then presents data-driven recommendations that could help a product team improve user engagement and business growth.

---

# 🚀 Project Overview

Understanding user behavior and course performance is essential for any online learning platform. This project explores the Udemy Courses dataset to identify trends, generate meaningful visualizations, and provide business recommendations based on the findings.

The analysis includes:

* Data cleaning and preprocessing
* Exploratory Data Analysis (EDA)
* Statistical summaries
* Visualization of key business metrics
* Product-focused insights and recommendations

---

# 📂 Project Structure

```
EDA-Insight-Report/
│
├── data/
│   └── udemy_courses.csv
│
├── output/
│   ├── subscribers_by_subject.png
│   ├── price_vs_subscribers.png
│   ├── completion_proxy_by_level.png
│   ├── courses_over_time.png
│   └── free_vs_paid.png
│
├── eda_analysis.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 🛠️ Tech Stack

* Python
* Pandas
* Matplotlib
* Seaborn

---

# 📁 Dataset

This repository already includes the dataset.

```
data/
└── udemy_courses.csv
```

No additional downloads are required.

The dataset contains information such as:

* Course Title
* Subject
* Price
* Number of Subscribers
* Number of Reviews
* Number of Lectures
* Course Level
* Course Duration
* Published Date
* Free/Paid Status

---

# ⚙️ Project Setup

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/eda-insight-report.git

cd eda-insight-report
```

---

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Run the Analysis

```bash
python eda_analysis.py
```

---

# 📤 Output

Running the script generates five visualizations inside the **output/** folder.

### 📈 1. Subscribers by Subject

Shows which course categories attract the highest number of learners.

```
subscribers_by_subject.png
```

---

### 💰 2. Price vs Subscribers

Analyzes whether course pricing affects popularity.

```
price_vs_subscribers.png
```

---

### ⭐ 3. Completion Proxy by Level

Uses the ratio of reviews to subscribers as a proxy for learner engagement and satisfaction across course levels.

```
completion_proxy_by_level.png
```

---

### 📅 4. Courses Published Over Time

Displays publishing trends by year to identify periods of rapid platform growth.

```
courses_over_time.png
```

---

### 🆓 5. Free vs Paid Courses

Compares subscriber counts between free and paid courses.

```
free_vs_paid.png
```

---

# 📊 Statistical Analysis

The script also prints important statistics to the terminal, including:

* Average course price
* Median course price
* Subscriber counts by subject
* Correlation matrix
* General descriptive statistics

These metrics help support the visual findings and provide additional business context.

---

# 💡 Business Questions Answered

This project helps answer several real-world business questions:

* Which course subjects attract the most learners?
* Does course price influence popularity?
* Which course levels show higher learner engagement?
* How has course publishing evolved over time?
* Do free courses generate significantly more subscribers than paid courses?

---

# 📈 Key Insights

* Identify the most popular course categories based on subscriber count.
* Understand the relationship between pricing and learner enrollment.
* Compare learner engagement across different course levels.
* Analyze publishing trends to understand platform growth.
* Evaluate the impact of free versus paid courses on audience acquisition.

---

# 🎯 Business Recommendations

Based on the insights generated, a product team could:

* Invest more in high-performing subject categories with consistently strong learner demand.
* Use free courses as an acquisition strategy and recommend premium courses after completion.
* Optimize pricing for courses with high engagement but low enrollment.
* Encourage instructor publishing in growing subject areas.
* Improve learner engagement by enhancing course quality and encouraging reviews.

---

# 🧠 Skills Demonstrated

* Exploratory Data Analysis (EDA)
* Data Cleaning
* Data Visualization
* Business Analytics
* Statistical Analysis
* Python Programming
* Pandas
* Matplotlib
* Seaborn
* Insight Generation
* Product Thinking
* Data Storytelling

---

# 📌 Future Improvements

* Build an interactive Streamlit dashboard.
* Add advanced statistical testing.
* Create interactive Plotly visualizations.
* Develop predictive models for course popularity.
* Automate report generation with scheduled workflows.

---

# 👨‍💻 Author

**Vidyanshu Kushawaha**

If you found this project useful, consider giving the repository a ⭐ and feel free to connect for feedback or collaboration.
