
# 🎓 StudySmart AI
### AI-Powered Smart Student Daily Assistant

**Plan Early • Study Smarter • Track Your Progress**

StudySmart AI is a student-friendly academic planning application built using Python, Streamlit, SQLite, and Machine Learning.

It helps students manage assignments, organize study schedules, track academic progress, and prepare for deadlines.

The application also includes AI-based task priority prediction, College Connect, and early calendar reminders.

---

## 📌 Project Overview

**Project Name:** StudySmart AI  
**Course:** Bachelor of Computer Applications (Artificial Intelligence)  
**Project Type:** AI-Based Student Productivity System  
**Platform:** Web Application  
**Development Language:** Python  
**Machine Learning Algorithm:** Decision Tree Classifier  

### Our Goal

To help students manage their academic responsibilities in a simple, organized, and effective way.

Instead of checking multiple applications and remembering every deadline manually, students can manage their daily study activities from one dashboard.

---

## 🎯 Problem Statement

Students often face difficulties such as:

- Managing multiple assignments and deadlines.
- Deciding which assignment to complete first.
- Creating a proper daily study schedule.
- Forgetting important academic tasks.
- Completing assignments at the last moment.
- Tracking completed and pending work.
- Managing information from different college platforms.

Traditional to-do lists store tasks but do not provide intelligent priority predictions.

### Our Solution

StudySmart AI combines task management, Machine Learning, study planning, and calendar reminders into one application.

The system helps students understand which tasks need attention, how to use available study time, and when to start preparing before a deadline.

---

## ✨ Key Features

### 🏠 1. Smart Dashboard

The dashboard provides an overview of student activities.

**Features:**
- Total number of tasks
- Completed tasks
- Pending tasks
- Upcoming assignments
- AI-based study recommendations
- Overall progress

Students can understand their daily workload without checking multiple pages.

### 📋 2. Task Management System

Students can manage academic tasks easily.

**Available Operations:**
- Add new assignments
- Edit existing tasks
- Delete unnecessary tasks
- Mark tasks as completed
- View pending assignments
- Set deadlines and required study time

All task details are saved in a local SQLite database.

### 🤖 3. AI Priority Predictor

StudySmart AI uses a Decision Tree Machine Learning model to predict assignment priority.

**Input Features:**
- Days remaining until deadline
- Assignment difficulty
- Assignment importance
- Estimated completion time

**Predicted Output:**
- 🔴 High Priority
- 🟡 Medium Priority
- 🟢 Low Priority

This feature helps students decide which assignment should receive attention first.

### 📅 4. Smart Study Planner

The Smart Study Planner creates a suggested study schedule based on available time.

**How It Works:**
1. Student enters available study time.
2. The system reads pending tasks.
3. AI predicts task priorities.
4. Tasks are arranged by priority and deadline.
5. The planner selects tasks that fit into the available time.
6. Remaining tasks are suggested for later.

### 🚨 5. AI Backlog Rescue

Backlog Rescue helps students manage unfinished work.

**Features:**
- Identifies pending tasks
- Highlights overdue assignments
- Uses AI predictions to rank tasks
- Suggests a new study plan
- Shows tasks that cannot fit into the selected time

This reduces confusion when students have multiple incomplete assignments.

### 📊 6. Progress Tracker

Students can monitor their academic progress using visual charts.

**Features:**
- Task completion percentage
- Completed vs Pending chart
- Subject-wise task analysis
- Interactive graphs
- Progress indicators

The charts update according to saved task information.

### 🎓 7. College Connect

College Connect provides quick access to academic platforms.

**Supported Options:**
- CAMU website shortcut
- Microsoft Outlook shortcut
- CSV assignment upload
- CSV data validation
- Duplicate task checking
- Import assignments into SQLite

Imported assignments become available in the Task Manager, AI Assistant, and Study Planner.

**Note:** CAMU and Outlook currently work as website shortcuts. Automatic account synchronization is not implemented.

### ⏰ 8. Smart Early Reminders

This feature allows students to prepare for assignments before their actual deadlines.

**Example:**

Assignment: Python Project  
Actual Deadline: 20 December 2026  
Early Completion Target: 7 days before  
Suggested Completion Date: 13 December 2026  

The system creates a calendar-compatible `.ics` file containing:

- Early completion reminder
- Actual assignment deadline

Students can import the file into Outlook or another compatible calendar application.

Calendar notifications depend on the selected calendar application's settings.

---

## 🧠 Machine Learning Model

### Algorithm Used

**Decision Tree Classifier**

A Decision Tree is a Machine Learning algorithm that predicts an output by learning decision patterns from training data.

### Training Dataset

Our training script generates 600 synthetic student task examples.

Each record contains:

| Feature | Description |
|---------|-------------|
| days_left | Days remaining until deadline |
| difficulty | Easy, Medium, or Hard |
| importance | Low, Medium, or High |
| duration | Estimated task time in minutes |
| priority | High, Medium, or Low |

### Model Training Process

1. Generate sample student task data.
2. Assign priority labels using defined scoring rules.
3. Divide the dataset into training and testing sets.
4. Train the Decision Tree Classifier.
5. Predict priorities on test data.
6. Evaluate the results.
7. Save the trained model.

**Training Data:** 80%  
**Testing Data:** 20%

### Model Evaluation

The model is evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score

**Important:** The dataset is synthetic and the priority labels are rule-based. Results on this dataset do not establish accuracy on real student decisions.

### AI vs Normal Python Logic

Machine Learning is used for task priority prediction.

Other features, including database management, calendar generation, study scheduling, and CSV import, use regular Python programming.

---

## 🔄 System Workflow

```text
Student Opens StudySmart AI
             |
             v
       Adds Assignment
             |
             v
     SQLite Stores Data
             |
             v
   AI Predicts Task Priority
             |
             v
    Smart Study Planner
             |
       +-----+------+
       |            |
       v            v
 Backlog Rescue  Early Reminders
       |            |
       +-----+------+
             |
             v
      Progress Tracker
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Main programming language |
| Streamlit | Interactive web dashboard |
| SQLite | Local database |
| Scikit-learn | Machine Learning |
| Pandas | Data processing |
| Plotly | Interactive charts |
| Joblib | Saving the trained model |
| HTML & CSS | Dashboard styling |
| Git | Version control |
| GitHub | Source code management |

---

## 📁 Project Structure

```text
Smart_Student_Assistant/
|
|-- app.py
|-- database.py
|-- train_model.py
|-- ai_model.py
|-- study_planner.py
|-- college_connect.py
|-- calendar_reminders.py
|-- style.css
|-- student_tasks.csv
|-- priority_model.pkl
|-- requirements.txt
|-- .gitignore
|-- README.md
```

### File Descriptions

**app.py**  
Main Streamlit application, dashboard, and navigation.

**database.py**  
Handles database operations such as adding, updating, reading, and deleting tasks.

**train_model.py**  
Generates synthetic training data and trains the Decision Tree model.

**ai_model.py**  
Loads the trained model and predicts task priorities.

**study_planner.py**  
Creates study schedules and handles backlog management.

**college_connect.py**  
Provides college platform shortcuts and CSV assignment import.

**calendar_reminders.py**  
Calculates early completion targets and generates calendar reminder files.

**style.css**  
Contains custom dashboard styling.

**student_tasks.csv**  
Contains the synthetic Machine Learning training dataset.

**priority_model.pkl**  
Stores the trained Decision Tree model.

**requirements.txt**  
Lists the required Python libraries.

---

## 🚀 Installation and Setup

### Step 1: Install Python

Make sure Python is installed on your computer.

Check the installed version:

```bash
python --version
```

### Step 2: Open Project

Open the Smart_Student_Assistant folder in Visual Studio Code.

### Step 3: Create Virtual Environment

```powershell
python -m venv .venv
```

### Step 4: Install Dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Step 5: Train AI Model

```powershell
.\.venv\Scripts\python.exe train_model.py
```

### Step 6: Run Application

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

### Step 7: Open Dashboard

Open the following address in your browser:

http://localhost:8501

The StudySmart AI dashboard will appear.

---

## 🧪 Project Demonstration

### Demo 1: Task Management

Add a new assignment with subject, difficulty, importance, deadline, and estimated time.

Check that the task appears on the dashboard.

### Demo 2: AI Priority Prediction

Open AI Assistant and view the predicted task priority.

### Demo 3: Smart Study Planner

Select available study time and generate a suggested schedule.

### Demo 4: Backlog Rescue

View pending tasks and generate a new plan for unfinished work.

### Demo 5: Progress Tracker

Complete a task and observe the updated completion percentage and charts.

### Demo 6: College Connect

Open CAMU or Outlook and import a sample CSV containing assignments.

### Demo 7: Calendar Reminders

Select an assignment, choose an early completion target, and generate a calendar reminder file.

---

## 📸 Project Screenshots

Screenshots of the working application can be included here.

Recommended screenshots:

1. Main Dashboard
2. Task Management Page
3. AI Priority Predictor
4. Smart Study Planner
5. Backlog Rescue
6. Progress Tracker
7. College Connect
8. Early Reminders

---

## 🔒 Data Privacy

StudySmart AI uses local SQLite storage for assignment data.

The current version does not automatically read personal college accounts.

Students should not upload passwords, private student records, or confidential information to a public GitHub repository.

The local database and virtual environment should be excluded from Git using `.gitignore`.

---

## ⚠️ Project Limitations

- AI training uses synthetic data.
- Predictions may not match every student's personal priorities.
- CAMU and Outlook automatic synchronization is not available.
- Calendar reminders require manual import.
- Study sessions are planned using complete tasks rather than smaller task portions.
- The application currently runs as a local web app.

---

## 🔮 Future Scope

StudySmart AI can be improved with:

- Secure Outlook calendar synchronization
- College-approved CAMU API integration
- Mobile application support
- Automatic deadline notifications
- Personalized study recommendations
- AI-based preparation timelines
- Student feedback-based priority improvements
- Cloud database integration

---

## 👥 Development Team

**Project:** AI-Powered Smart Student Daily Assistant

**Course:** Bachelor of Computer Applications (Artificial Intelligence)

**Team Size:** 2 Members

**Development:** Python, Streamlit, SQLite, and Machine Learning

---

## ✅ Conclusion

StudySmart AI provides a simple and practical solution for managing student academic activities.

The application combines task management, Machine Learning, study planning, progress tracking, and calendar reminders.

It helps students organize their work, prepare before deadlines, and make better use of their available study time.

---

### 🎓 StudySmart AI

**Plan Early • Study Smarter • Stay Organized**
