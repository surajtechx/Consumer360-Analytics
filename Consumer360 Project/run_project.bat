@echo off
echo Starting Consumer360 Data Pipeline...

echo Step 1: Cleaning Data...
python week1_data_cleaning.py

echo Step 2: Running RFM Analysis...
python week2_rfm_analysis.py

echo Step 3: Running Market Basket Analysis...
python week2_market_basket.py

echo Pipeline Completed Successfully! All CSV files updated.
pause