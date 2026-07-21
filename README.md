# 🩺 BMI Calculator

A desktop-based **BMI (Body Mass Index) Calculator** built using **Python**, **Tkinter**, **SQLite**, and **Matplotlib**. This application calculates BMI, classifies health status, stores records in a database, and displays BMI trends using a graph.

---

## 🚀 Features

- ✅ User-friendly GUI using Tkinter
- ✅ Calculate BMI instantly
- ✅ BMI health classification
- ✅ Input validation
- ✅ Color-coded result display
- ✅ Save multiple user records
- ✅ SQLite database integration
- ✅ BMI history tracking
- ✅ BMI trend graph with Matplotlib

---

## 🛠️ Technologies Used

- Python
- Tkinter
- SQLite3
- Matplotlib

---

## 📂 Project Structure

```
BMI_Calculator/
│
├── main.py
├── bmi.py
├── database.py
├── graph.py
├── requirements.txt
├── bmi_records.db
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/yourusername/BMI-Calculator.git
```

### Open the project

```bash
cd BMI-Calculator
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python main.py
```

---

## 📖 BMI Formula

```
BMI = Weight (kg) / Height² (m²)
```

---

## 📊 BMI Categories

| BMI Range | Category |
|------------|----------|
| Below 18.5 | Underweight |
| 18.5 – 24.9 | Normal |
| 25 – 29.9 | Overweight |
| 30 and Above | Obese |

---

## 🖥️ Demo

### Home Screen

> Add a screenshot here.

```
screenshots/home.png
```

---

### BMI Result

> Add a screenshot here.

```
screenshots/result.png
```

---

### BMI Trend Graph

> Add a screenshot here.

```
screenshots/graph.png
```

---

## 💻 Sample Input

```
Name : Soumya
Weight : 70
Height : 1.75
```

### Output

```
BMI : 22.86

Category : Normal
```

---

## 💾 Database

Every calculation is automatically stored in an SQLite database.

Stored Information:

- Name
- Weight
- Height
- BMI
- Category
- Date & Time

---

## 📈 Graph

The application displays a BMI trend graph for each user using Matplotlib.

---

## 🔮 Future Improvements

- Export to CSV
- PDF Report
- Dark Mode
- Login System
- Diet Suggestions
- Exercise Recommendations
- Cloud Database Support

---

## 👨‍💻 Author

**Soumya**

Electronics and Communication Engineering (ECE) Student

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.