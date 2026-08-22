import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# Define universe range
x_range = np.arange(0, 5.1, 0.1)

# Create fuzzy variables
education = ctrl.Antecedent(x_range, 'Education Level')
study = ctrl.Antecedent(x_range, 'Study')
sleep = ctrl.Antecedent(x_range, 'Sleep')
exercise = ctrl.Antecedent(x_range, 'Exercise')
social = ctrl.Antecedent(x_range, 'Social')
workload = ctrl.Antecedent(x_range, 'Workload')
overwhelmed = ctrl.Antecedent(x_range, 'Overwhelmed')
anxiety = ctrl.Antecedent(x_range, 'Anxiety')
timemgmt = ctrl.Antecedent(x_range, 'Time Management')
breaks = ctrl.Antecedent(x_range, 'Breaks')
stress = ctrl.Consequent(x_range, 'Stress')

# Define membership functions
def define_mfs(var, method='triangular'):
    if method == 'triangular':
        var['Low'] = fuzz.trimf(x_range, [0, 0, 2])
        var['Medium'] = fuzz.trimf(x_range, [1, 2.5, 4])
        var['High'] = fuzz.trimf(x_range, [2, 4, 4])
    elif method == 'trapezoidal':
        var['Low'] = fuzz.trapmf(x_range, [0, 0, 1, 2])
        var['Medium'] = fuzz.trapmf(x_range, [1, 2, 3, 4])
        var['High'] = fuzz.trapmf(x_range, [3, 4, 5, 5])
    elif method == 'gaussian':
        var['Low'] = fuzz.gaussmf(x_range, 0.5, 0.8)
        var['Medium'] = fuzz.gaussmf(x_range, 2.5, 0.8)
        var['High'] = fuzz.gaussmf(x_range, 4.0, 0.8)

# Assign types of MFs to variables
define_mfs(education, 'trapezoidal')
define_mfs(study, 'triangular')
define_mfs(sleep, 'trapezoidal')
define_mfs(exercise, 'gaussian')
define_mfs(social, 'triangular')
define_mfs(workload, 'trapezoidal')
define_mfs(overwhelmed, 'triangular')
define_mfs(anxiety, 'gaussian')
define_mfs(timemgmt, 'triangular')
define_mfs(breaks, 'triangular')
define_mfs(stress, 'triangular')

# Plotting all MFs
plt.figure(figsize=(18, 14))
variables = [
    ('Education Level', education),
    ('Study', study),
    ('Sleep', sleep),
    ('Exercise', exercise),
    ('Social', social),
    ('Workload', workload),
    ('Overwhelmed', overwhelmed),
    ('Anxiety', anxiety),
    ('Time Management', timemgmt),
    ('Breaks', breaks),
    ('Stress', stress)
]

for idx, (title, var) in enumerate(variables, 1):
    plt.subplot(4, 3, idx)
    for label in var.terms:
        plt.plot(x_range, var[label].mf, label=label)
    plt.title(title)
    plt.xlabel('Fuzzy Value')
    plt.ylabel('Membership')
    plt.legend()
    plt.grid(True)

plt.tight_layout()
plt.suptitle("Membership Functions for Student Stress System", fontsize=20, y=1.03)
plt.show()
