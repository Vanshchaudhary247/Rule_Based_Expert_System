# Rule-Based Expert System

A Python-based Rule-Based Expert System that uses **Forward Chaining** to infer conclusions from user-provided symptoms. The system applies IF-THEN rules, supports multi-step inference, and displays the complete reasoning path.

## Features

* Rule Engine using IF-THEN rules
* Facts Base (User Symptoms)
* Forward Chaining Inference
* Multi-Step Reasoning
* Reasoning Path Logging
* Simple Command Line Interface

## Project Structure

```text
Rule_Based_Expert_System
│
├── logger.py
├── main.py
├── rule_engine.py
└── rules.py
```

## How It Works

The user enters symptoms as facts.

Example:

```text
fever,cough,headache
```

The system applies predefined rules:

```text
IF fever AND cough
THEN flu

IF flu
THEN viral_infection

IF viral_infection AND headache
THEN severe_viral_infection
```

Using forward chaining, the system derives new conclusions until no more rules can be applied.

## Sample Output

```text
Final Conclusions:

- fever
- cough
- headache
- flu
- viral_infection
- severe_viral_infection

Reasoning Path:

['fever', 'cough'] => flu
['flu'] => viral_infection
['viral_infection', 'headache'] => severe_viral_infection
```

## Technologies Used

* Python
* Object-Oriented Programming (OOP)
* Rule-Based Systems
* Forward Chaining

## Concepts Demonstrated

* Knowledge Base
* Facts Base
* Inference Engine
* Forward Chaining
* Multi-Step Inference
* Logging

## Run the Project

```bash
python main.py

