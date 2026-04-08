# AI Data Analyzer

This project is an AI-powered data processing tool that reads a CSV file, analyzes the data using a language model, and classifies each record automatically.

## 🚀 Features

- Reads structured data from CSV
- Processes multiple records at once
- Uses AI to classify data
- Outputs structured results
- Handles API limits with retry logic

## 🧠 How it works

1. The system reads a CSV file containing names and ages
2. It sends the data to a language model
3. The model classifies each person (child, adult, elderly)
4. The results are returned in a structured format

## 📂 Example Input

name,age  
Fascioli,43  
Rodrigo,30  
Clarice,1  

## 📤 Example Output

Fascioli - adult  
Rodrigo - adult  
Clarice - child  

## 🛠 Tech Stack

- Python
- Google Gemini API
- CSV processing

## 🎯 Purpose

This project demonstrates how to build an AI-powered data pipeline for automated classification tasks.

Developed as part of an AI transition journey.