# 📊 Interactive Sales Dashboard + AI Q&A

A professional, interactive data visualization and analysis dashboard built with Python and Streamlit. This application allows users to upload their sales data (CSV), view dynamic charts, filter metrics, and directly ask questions about their data using an integrated AI (Mistral-8x7b via OpenRouter).

## ✨ Features
- **CSV Data Upload:** Quickly drag and drop your sales dataset.
- **Dynamic Filtering:** Filter data dynamically by Year and Quarter to view specific metrics.
- **Interactive Visualizations:** Powered by Plotly Express, visualize "Revenue by Month" and "Top 5 Products".
- **AI-Powered Q&A:** An embedded AI assistant that understands your uploaded dataset and can answer plain-text questions about your data (e.g., "What is the highest selling product?").
- **Error Handling & Validation:** Built-in checks to ensure data integrity and proper formatting.

## 🛠️ Tech Stack
- **Frontend/UI:** [Streamlit](https://streamlit.io/)
- **Data Manipulation:** [Pandas](https://pandas.pydata.org/)
- **Data Visualization:** [Plotly Express](https://plotly.com/python/plotly-express/)
- **AI Integration:** [OpenRouter API](https://openrouter.ai/) (Mistral Mixtral-8x7b)

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. Install dependencies
It is recommended to use a virtual environment.
```bash
pip install -r requirements.txt
```

### 3. Setup Environment Variables
You will need an OpenRouter API key to use the AI Q&A feature. 
1. Copy the `.env.example` file and rename it to `.env`:
   ```bash
   cp .env.example .env
   ```
2. Open the `.env` file and replace `your_api_key_here` with your actual OpenRouter API key.

### 4. Run the Application
Start the Streamlit server:
```bash
streamlit run app.py
```
The application will automatically open in your default web browser.

## 📁 Required CSV Format
To ensure the dashboard and AI work correctly, your uploaded CSV should contain the following columns:
- `Date` (e.g., YYYY-MM-DD format)
- `Product` (Name or identifier of the product)
- `Revenue` (Numeric value representing the sales/revenue)

*(Note: Additional columns are fine and can be read by the AI, but the dashboard visuals strictly rely on the above three.)*

## 🤝 Contributing
Contributions are always welcome! Feel free to open an issue or submit a pull request if you want to help improve this project.

## 📝 License
This project is licensed under the MIT License.
