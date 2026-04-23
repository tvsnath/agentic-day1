# Agentic Day 1 - Context Failure vs Context Fix

## Setup
# Goto Folder which you have script

```
conda create --prefix ./env python=3.12 -y  
conda activate ./env

or

conda create -n agentic-day1 python=3.12 -y
conda activate agentic-day1

pip install -r requirements.txt

## Run
python app.py```

## What this demonstrates
- Stateless behavior of LLMs
- Context loss in naive invocation
- Fix using structured message historyc