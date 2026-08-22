import pandas as pd

# Load the Excel dataset
df = pd.read_excel(r"G:\SEM 4\BITI3123 FUZZY LOGIC\Project\StudentAcademicLifestyleandPerformanceSurveyV2.xlsx")
df.columns = df.columns.str.strip()  # Strip spaces

# Create a copy for cleaning
df_cleaned = df.copy()

# === COLUMN-WISE MAPPINGS ===

# Level of study (not needed in final features, but cleaned anyway)
level_map = {
    "School": "Very Low",
    "Diploma": "Low",
    "Bachelor's Degree": "Medium",
    "Master's Degree": "High",
    "PhD": "Very High"
}
df_cleaned['What is your current level of study ?'] = df_cleaned['What is your current level of study ?'].map(level_map)

# Study hours
study_map = {
    "Less than 1 hour": "Very Low",
    "1 - 2 hours": "Low",
    "3 - 4 hours": "Medium",
    "5 - 6 hours": "High",
    "More than 6 hours": "Very High"
}
df_cleaned['How many hours do you study per day?'] = df_cleaned['How many hours do you study per day?'].map(study_map)

# Sleep hours
sleep_map = {
    "Less than 1 hour": "Very High",
    "1 - 2 hours": "High",
    "3 - 4 hours": "Medium",
    "5 - 6 hours": "Low",
    "More than 6 hours": "Very Low"
}
df_cleaned['How many hours do you sleep on average per night?'] = df_cleaned['How many hours do you sleep on average per night?'].map(sleep_map)

# Physical exercise
exercise_map = {
    "Never": "Very High",
    "Daily": "Very Low",
    "5 - 6 times": "Low",
    "3 - 4 times": "Medium",
    "1 - 2 times": "High"
}
df_cleaned['How often do you engage in physical exercise per week?'] = df_cleaned['How often do you engage in physical exercise per week?'].map(exercise_map)

# Social interactions
social_map = {
    "None": "Very High",
    "More than 4 Hour": "Very Low",
    "3 - 4 Hour": "Low",
    "1 - 2 Hour": "Medium",
    "Less than 1 Hour": "High"
}
df_cleaned['On average, how many hours per day do you spend on social interactions (online or in person) ?'] = df_cleaned[
    'On average, how many hours per day do you spend on social interactions (online or in person) ?'].map(social_map)

# Academic workload
scale_map = {
    "1": "Very Low",
    "2": "Low",
    "3": "Medium",
    "4": "High",
    "5": "Very High"
}
df_cleaned['How would you rate your academic workload ?'] = df_cleaned['How would you rate your academic workload ?'].astype(str).map(scale_map)

# Feeling overwhelmed
overwhelmed_map = {
    "Never": "Very Low",
    "Rarely": "Low",
    "Sometimes": "Medium",
    "Often": "High",
    "Always": "Very High"
}
df_cleaned['How frequently do you feel overwhelmed by your responsibilities ?'] = df_cleaned[
    'How frequently do you feel overwhelmed by your responsibilities ?'].map(overwhelmed_map)

# Anxiety
anxiety_map = overwhelmed_map
df_cleaned['How often do you feel anxious or worried about school or life in general?'] = df_cleaned[
    'How often do you feel anxious or worried about school or life in general?'].map(anxiety_map)

# Time management (inverted scale)
timemgmt_map = {
    "1": "Very High",
    "2": "High",
    "3": "Medium",
    "4": "Low",
    "5": "Very Low"
}
df_cleaned['How would you describe your ability to manage time effectively ?'] = df_cleaned[
    'How would you describe your ability to manage time effectively ?'].astype(str).map(timemgmt_map)

# Taking breaks
breaks_map = timemgmt_map
df_cleaned['How often do you take breaks to relax or do something you enjoy ?'] = df_cleaned[
    'How often do you take breaks to relax or do something you enjoy ?'].astype(str).map(breaks_map)

# Overall stress level
stress_map = {
    "1": "Very Low",
    "2": "Low",
    "3": "Medium",
    "4": "High",
    "5": "Very High"
}
df_cleaned['In the past week, how would you describe your overall stress level ?'] = df_cleaned[
    'In the past week, how would you describe your overall stress level ?'].astype(str).map(stress_map)

# === Rename Columns to Final Feature Set ===
df_cleaned.rename(columns={
    'What is your current level of study ?' : 'Education Level',
    'How many hours do you study per day?': 'Study',
    'How many hours do you sleep on average per night?': 'Sleep',
    'How often do you engage in physical exercise per week?': 'Exercise',
    'On average, how many hours per day do you spend on social interactions (online or in person) ?': 'Social',
    'How would you rate your academic workload ?': 'Workload',
    'How frequently do you feel overwhelmed by your responsibilities ?': 'Overwhelmed',
    'How often do you feel anxious or worried about school or life in general?': 'Anxiety',
    'How would you describe your ability to manage time effectively ?': 'Time Management',
    'How often do you take breaks to relax or do something you enjoy ?': 'Breaks',
    'In the past week, how would you describe your overall stress level ?': 'Stress'
}, inplace=True)

# === Save cleaned file ===
output_path = "G:/SEM 4/BITI3123 FUZZY LOGIC/Project/cleaned_dataset.xlsx"
df_cleaned.to_excel(output_path, index=False)
print("✅ Cleaned dataset saved at:", output_path)
