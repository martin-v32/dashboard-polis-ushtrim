# SETUP GUIDE - Adult Income Analytics Dashboard

## ✅ Project Setup Complete!

Your complete Python dashboard project has been created with all necessary components.

---

## 📁 Project Structure

```
Martin - Kron - Rikardo/
├── app.py                           # 🎯 Main Streamlit Dashboard
├── requirements.txt                 # 📦 Python Dependencies
├── run_dashboard.sh                 # 🚀 Quick Start Script
├── README.md                        # 📖 Full Documentation
├── .gitignore                       # 🔒 Git Configuration
│
├── data/
│   └── adult.csv                   # 📊 Dataset (100+ rows with demographics & income)
│
└── notebooks/
    └── interactive_plots.ipynb     # 📈 Jupyter Notebook with Plotly visualizations
```

---

## 🚀 Quick Start

### Option 1: Using the Quick Start Script (Recommended)

```bash
cd /Users/martinvasilovski/Desktop/"Martin - Kron - Rikardo"
chmod +x run_dashboard.sh
./run_dashboard.sh
```

### Option 2: Manual Setup

1. **Navigate to project:**

```bash
cd /Users/martinvasilovski/Desktop/"Martin - Kron - Rikardo"
```

2. **Install dependencies:**

```bash
pip install -r requirements.txt
```

3. **Run dashboard:**

```bash
streamlit run app.py
```

---

## 📊 Dashboard Features

### 1. **Interactive Filters** (Sidebar)

- Filter by Sex (Male/Female)
- Filter by Education Level
- Filter by Income Level (<=50K, >50K)
- Live record counter

### 2. **Key Metrics** (Top Cards)

- 👥 Total People
- 📅 Average Age
- 💰 High Income Percentage
- ⏰ Average Hours per Week

### 3. **Five Analysis Tabs**

#### Tab 1: 📈 Age Distribution

- Age histogram by income level
- Box plots comparing age by sex and income

#### Tab 2: 🎓 Education

- Education level distribution
- Income potential by education

#### Tab 3: 💼 Occupation

- Top 10 most common occupations
- Top occupations by income potential

#### Tab 4: 🏢 Workclass

- Employment type pie chart
- Total vs. high-income comparison

#### Tab 5: 👨‍👩‍👧 Relationships

- Family relationship distribution
- Marital status impact on income

### 4. **Data Section**

- Data preview table (first 20 rows)
- Statistical summaries (age, hours, capital gain)

---

## 📓 Jupyter Notebook

Complete exploratory data analysis with Plotly:

1. **Open the notebook:**

```bash
jupyter notebook notebooks/interactive_plots.ipynb
```

2. **Available sections:**
   - Data loading and exploration
   - Age distribution analysis
   - Education level analysis
   - Occupation analysis
   - Workclass analysis
   - Family relationship analysis
   - Hours per week analysis
   - Gender analysis
   - Race/ethnicity analysis
   - Summary statistics

---

## 🎨 Visualization Types

- **Histograms**: Distribution analysis (age, hours)
- **Box Plots**: Statistical distribution by groups
- **Bar Charts**: Categorical comparisons
- **Pie Charts**: Proportional breakdown
- **Scatter Plots**: Relationship between variables

---

## 💻 System Requirements

- **Python**: 3.8 or higher
- **RAM**: 4GB minimum
- **Storage**: 100MB for installation
- **OS**: macOS (already configured)

---

## 📦 Installed Packages

| Package      | Version | Purpose                     |
| ------------ | ------- | --------------------------- |
| streamlit    | 1.42.1  | Web framework for dashboard |
| pandas       | 2.2.3   | Data manipulation           |
| plotly       | 5.24.0  | Interactive visualizations  |
| numpy        | 1.26.4  | Numerical computing         |
| scikit-learn | 1.5.2   | Machine learning utilities  |

---

## 🎯 Usage Instructions

### Launching the Dashboard

```bash
streamlit run app.py
```

- Opens automatically at http://localhost:8501
- Press Ctrl+C in terminal to stop

### Using Filters

1. Open the sidebar (click ☰ if not visible)
2. Select desired values from each dropdown
3. Dashboard updates automatically
4. View updated record count at bottom

### Interacting with Charts

- **Hover**: See detailed values
- **Zoom**: Drag to select area
- **Pan**: Click and drag to move
- **Download**: Camera icon to save chart
- **Toggle**: Click legend items to show/hide data

---

## 📊 Dataset Info

**Adult Income Dataset** contains 100+ demographic records:

**Columns:**

- age: Age in years
- workclass: Employment type
- fnlwgt: Sampling weight
- education: Education level
- education.num: Numeric representation
- marital.status: Marital status
- occupation: Job type
- relationship: Family relationship
- race: Race/ethnicity
- sex: Gender
- capital.gain: Capital gains
- capital.loss: Capital losses
- hours.per.week: Weekly work hours
- native.country: Country of origin
- income: Income level (target variable)

---

## 🔧 Troubleshooting

### Dashboard won't open

```bash
# Try running with explicit port
streamlit run app.py --server.port 8501
```

### Import errors

```bash
# Reinstall all dependencies
pip install --upgrade -r requirements.txt
```

### Data not loading

```bash
# Verify data file exists
ls -la data/adult.csv
```

### Jupyter notebook issues

```bash
# Reinstall jupyter
pip install --upgrade jupyter
```

---

## 📚 Additional Resources

- **Streamlit Docs**: https://docs.streamlit.io
- **Plotly Docs**: https://plotly.com/python
- **Pandas Docs**: https://pandas.pydata.org
- **Python Tutorial**: https://python.org/docs

---

## 💡 Tips & Best Practices

1. **Performance**: Use filters to focus on subsets
2. **Export**: Save important visualizations using chart download buttons
3. **Analysis**: Use notebook for deeper statistical analysis
4. **Sharing**: Dashboard can be deployed to Streamlit Cloud for sharing

---

## 🎓 Learning Path

1. **Start**: Launch and explore dashboard
2. **Experiment**: Try different filter combinations
3. **Discover**: Check Jupyter notebook for detailed analysis
4. **Modify**: Edit app.py to customize visualizations
5. **Share**: Deploy to Streamlit Cloud

---

## 📞 Support

If you encounter issues:

1. Check README.md for detailed documentation
2. Review app.py comments for code explanation
3. Check terminal output for error messages
4. Verify data file exists: `data/adult.csv`

---

## ✨ Next Steps

1. ✅ Run `streamlit run app.py`
2. ✅ Explore the dashboard
3. ✅ Open the Jupyter notebook
4. ✅ Customize visualizations as needed
5. ✅ Share your insights!

---

**Project ready to use! Happy analyzing! 🎉**

---

_Created: April 2026_
_Dashboard Framework: Streamlit + Plotly_
