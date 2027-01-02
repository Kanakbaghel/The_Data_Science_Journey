# The Data Science Journey

My structured learning repo for data science: notes, notebooks, scripts and datasets, organised module by module.

## Modules

| # | Module | What’s inside |
|---|--------|---------------|
| 01 | [Math & Statistics](learning-modules/01.%20Math_and_Statistics) | Descriptive and inferential statistics, hypothesis testing |
| 02 | [Python](learning-modules/02.%20Python) | Basics, NumPy, packages, Titanic analysis |
| 03 | [R](learning-modules/03.%20RStudio) | Data cleaning, analysis, visuals |
| 04 | [SQL](learning-modules/04.%20SQL) | Basics, joins, constraints, functions |
| 05 | [Power BI](learning-modules/05.%20PowerBI) | Datasets and an inventory dashboard |
| 06 | [Machine Learning](learning-modules/06.%20Machine%20Learning) | Preprocessing, regression, classification, evaluation, ensembles, unsupervised learning |
| 07 | [Deep Learning](learning-modules/07.%20Deep%20Learning) | ANN, CNN, RNN/LSTM, Transformers |
| 08 | [GenAI](learning-modules/08.%20GenAI) | Prompting, embeddings, RAG, agents, domain projects |
| 09 | [MLOps](learning-modules/09.%20MLOps) | Training, API, tests, Docker, CI |

Also here: [cheat sheets](CheatSheets) and [curated learning links](RESOURCES.md).

## Running the notebooks

```bash
git clone https://github.com/Kanakbaghel/The_Data_Science_Journey.git
cd The_Data_Science_Journey
pip install jupyter pandas numpy matplotlib seaborn scikit-learn scipy statsmodels openpyxl plotly mlxtend
pip install tensorflow   # Deep Learning (Python 3.10 to 3.13)
pip install google-genai langchain langchain-google-genai faiss-cpu   # GenAI
jupyter notebook
```

Some datasets appear in more than one module on purpose, so that each module works on its own.

## More

[Contributing](Contributing.md) · [License](LICENSE)
