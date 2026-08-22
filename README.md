# 🧠 Student Stress Level Detection (Fuzzy Logic System)

A **Mamdani fuzzy inference system** that estimates a student's stress level from lifestyle and academic factors — study hours, sleep, exercise, social interaction, workload, and more — collected via a real survey and delivered through an interactive desktop GUI.


---

## 📖 Overview

Student stress is shaped by many interacting, often vaguely-described factors ("I sometimes feel overwhelmed", "I sleep 5–6 hours"). Rather than forcing these into rigid numeric thresholds, this project models them as **fuzzy linguistic variables** (Very Low → Very High) and combines them through expert-defined fuzzy rules to produce a graded stress score — closer to how a human would reason about the problem.

The system was built from a real student survey, cleaned and encoded into fuzzy-friendly categories, then used to design membership functions and an inference rule base, which power an interactive Tkinter GUI for self-assessment.

---

## 🔄 Pipeline

```
Survey Data (Google Forms export)
        ↓
Data Cleaning & Fuzzy Encoding (dataSet_Cleaning.py)
        ↓
Membership Function Design & Visualization (visualizing_membershipFunction_V2.py)
        ↓
Fuzzy Rule Base (Rules.txt)
        ↓
Mamdani Inference Engine + GUI (GUI_stressDetection.py)
```

---

## 📊 Data

- **Source:** `StudentAcademicLifestyleandPerformanceSurvey_Original_.xlsx` — raw survey export
- **Cleaned/encoded output:** `cleaned_dataset.xlsx`
- **Question set:** `Questions.txt` documents each survey item and its mapped fuzzy category

### Survey questions → fuzzy variables

| Survey Question | Fuzzy Variable |
|---|---|
| Current level of study | Education Level |
| Hours studied per day | Study |
| Hours slept per night | Sleep |
| Frequency of physical exercise | Exercise |
| Hours of social interaction per day | Social |
| Rated academic workload (1–5) | Workload |
| Frequency of feeling overwhelmed | Overwhelmed |
| Frequency of anxiety/worry | Anxiety |
| Ability to manage time (1–5) | Time Management |
| Frequency of taking breaks | Breaks |
| Self-rated overall stress (1–5) | Stress *(target)* |

Each raw response (e.g. `"1 - 2 hours"`, `"Often"`, a 1–5 scale) is mapped to one of five ordinal fuzzy categories: **Very Low, Low, Medium, High, Very High** — with some variables (e.g. Sleep, Exercise, Time Management) using an **inverted** mapping, since more sleep/exercise/time-management ability corresponds to *lower* stress.

---

## 🧩 Fuzzy System Design

### Linguistic variables

**Inputs (9):** Study, Sleep, Exercise, Social, Workload, Overwhelmed, Anxiety, Time Management, Breaks
**Output (1):** Stress

All variables share the universe of discourse `[0, 5]` and five linguistic terms: `Very Low`, `Low`, `Medium`, `High`, `Very High`.

### Membership functions

`visualizing_membershipFunction_V2.py` defines and plots the membership functions used to explore shape choices per variable, mixing:

- **Triangular** (`trimf`) — Study, Social, Overwhelmed, Time Management, Breaks, Stress
- **Trapezoidal** (`trapmf`) — Education Level, Sleep, Workload
- **Gaussian** (`gaussmf`) — Exercise, Anxiety

The production GUI (`GUI_stressDetection.py`) uses `skfuzzy`'s `automf(5, ...)` to auto-generate a standard 5-level triangular partition for each input, and custom triangular sets for the Stress consequent.

### Rule base

`Rules.txt` defines 25 expert rules across five stress tiers (5 rules each), for example:

```
IF sleep IS very_high AND study IS very_high THEN stress IS very_high
IF overwhelmed IS very_high AND anxiety IS very_high THEN stress IS very_high
IF exercise IS very_low AND social IS very_low THEN stress IS very_high
...
IF exercise IS very_high AND social IS very_high THEN stress IS very_low
```

Each tier (Highest/High/Moderate/Low/Lowest) covers five different factor combinations — sleep/study, exercise/social, workload/overwhelmed, anxiety/time-management, and breaks/workload — so multiple independent lifestyle patterns can each trigger the same stress conclusion.

### Inference

- **Type:** Mamdani fuzzy inference (via `scikit-fuzzy`'s `ControlSystem`)
- **Defuzzification:** Centroid (library default), producing a crisp Stress score in `[0, 5]`
- **Output mapping:**

| Score range | Stress Level |
|---|---|
| ≤ 1.0 | Very Low |
| ≤ 2.0 | Low |
| ≤ 3.0 | Medium |
| ≤ 4.0 | High |
| > 4.0 | Very High |

---

## 🖥️ GUI Application

`GUI_stressDetection.py` is a Tkinter desktop app that lets a student self-assess:

1. **Scrollable input form** — 9 radio-button groups (one per lifestyle factor), each showing human-readable options (e.g. "5–6 hours") mapped internally to fuzzy terms
2. **Detect Stress Level** button — runs the Mamdani inference engine on the selected inputs
3. **Color-coded result** — stress level and numeric score, colored green (Very Low) through red (Very High)
4. **Personalized recommendations** — tier-specific self-care suggestions
5. **Campus resource listing** — counseling center, support services, crisis hotline, wellness workshops
6. **Reset** button to clear the form

---

## 🚀 Getting Started

### Prerequisites

```bash
pip install pandas openpyxl numpy scikit-fuzzy matplotlib
```

> `scikit-fuzzy` requires `networkx` — install it too if you hit an import error: `pip install networkx`

### 1. Clean the raw survey data (optional — cleaned file already provided)

```bash
python dataSet_Cleaning.py
```


### 2. Visualize the membership functions

```bash
python visualizing_membershipFunction_V2.py
```

### 3. Run the stress detection GUI

```bash
python GUI_stressDetection.py
```

Select an option for each of the 9 lifestyle factors, click **Detect Stress Level**, and view your fuzzy-inferred stress result with recommendations.

---

## 📁 Project Structure

```
.
├── GUI_stressDetection.py                                    # Main Tkinter app + Mamdani inference engine
├── dataSet_Cleaning.py                                       # Raw survey → fuzzy-encoded dataset
├── visualizing_membershipFunction_V2.py                      # Membership function design & plots
├── Rules.txt                                                 # Fuzzy rule base (25 rules, 5 tiers)
├── Questions.txt                                              # Survey question → fuzzy mapping reference
├── StudentAcademicLifestyleandPerformanceSurvey_Original_.xlsx  # Raw survey export
├── StudentAcademicLifestyleandPerformanceSurveyV2.xlsx        # Survey data (v2)
└── cleaned_dataset.xlsx                                       # Cleaned, fuzzy-encoded dataset
```

---

## 🛠️ Tech Stack

- **Python**
- **scikit-fuzzy (`skfuzzy`)** — fuzzy sets, membership functions, Mamdani control system
- **pandas / openpyxl** — survey data loading and cleaning
- **matplotlib** — membership function visualization
- **Tkinter** — desktop GUI

---

