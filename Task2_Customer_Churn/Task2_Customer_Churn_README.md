# Task 2 – Customer Churn Analysis

## Objective
Analyze customer data to identify patterns behind subscription cancellations.

The analysis focuses on customer activity, engagement, satisfaction, usage behavior, subscription characteristics, and other factors that may influence customer churn.

## Dataset
A synthetic customer subscription dataset was created for this project because no source Excel dataset was provided with the task.

The dataset contains **1,000 customer records** and includes customer demographics, subscription details, usage behavior, engagement, satisfaction, support activity, payment method, and churn status.

> **Note:** This is a synthetic dataset created for educational and internship project purposes. It is not an official VirtualWorks customer dataset.

## Dataset Features
- Customer ID
- Age
- Gender
- Tenure
- Subscription Plan
- Contract Type
- Monthly Charges
- Login Frequency
- Usage Hours
- Engagement Score
- Support Tickets
- Satisfaction Score
- Payment Method
- Churn Status

## Analysis Process
1. Calculate the overall customer churn rate.
2. Analyze churn by subscription plan.
3. Analyze churn by contract type.
4. Examine the relationship between customer engagement and churn.
5. Examine satisfaction and churn.
6. Analyze customer tenure and churn.
7. Analyze usage and login behavior.
8. Examine support-ticket patterns among churned customers.
9. Identify other behavioral and subscription factors associated with churn.

## Churn Analysis
The target variable is:
- `Churn = Yes` → Customer cancelled the subscription.
- `Churn = No` → Customer remained subscribed.

The project uses exploratory data analysis and visualizations to identify churn patterns and support retention recommendations.

## Recommendations
Potential retention strategies based on the identified patterns may include:
- Improving customer engagement.
- Identifying low-activity customers early.
- Improving customer satisfaction.
- Providing targeted retention offers.
- Monitoring customers with repeated support issues.
- Encouraging longer-term subscription plans.

## Files
- `customer_churn_dataset.xlsx` – Customer churn dataset.
- `churn_analysis.ipynb` – Churn analysis, visualizations, and modelling.
- `README.md` – Project documentation.

## Result
The project aims to identify key behavioral and subscription-related factors associated with customer churn and provide data-driven recommendations to improve customer retention.
