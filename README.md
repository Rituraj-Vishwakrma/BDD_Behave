# 🚀 BDD Automation Framework using Behave + Playwright

## 📌 Project Overview

This project is a Behavior Driven Development (BDD) automation framework built using **Python**, **Behave**, and **Playwright**.

It demonstrates end-to-end web test automation using:

* Gherkin (Feature files)
* Step Definitions
* Page Object Model (POM)
* Playwright for browser automation

---

## 🧰 Tech Stack

* Python
* Behave (BDD framework)
* Playwright (UI automation)

---

## 📁 Project Structure

```
project/
│
├── features/
│   ├── login.feature        # Gherkin test scenarios
│   ├── steps/
│   │   ├── login_steps.py   # Step definitions
│   ├── environment.py       # Hooks (setup/teardown)
│
├── pages/
│   ├── login_page.py        # Page Object Model
│
├── utils/
│   ├── config.py            # Configuration (optional)
│
├── requirements.txt         # Dependencies
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```
git clone <your-repo-url>
cd <project-folder>
```

### 2️⃣ Install Dependencies

```
python -m pip install -r requirements.txt
```

### 3️⃣ Install Playwright Browsers

```
playwright install
```

---

## ▶️ How to Run Tests

```
behave
```

---

## 🧪 Sample Scenario

```
Feature: Login functionality

  Scenario: Valid Login
    Given user is on login page
    When user enters username "student" and password "Password123"
    Then user should see dashboard
```

---

## ✅ Key Features

* BDD approach using Gherkin syntax
* Clean architecture with Page Object Model
* Reusable and scalable framework
* Easy integration with CI/CD tools

---

## 🔥 Future Enhancements

* Allure reporting integration
* Parallel execution
* Environment-based configuration
* CI/CD pipeline (Jenkins)

---

## 👨‍💻 Author

Rituraj Vishwakarma

---
