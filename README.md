# 🚀 Day 2 Assignment
## Routing with LangGraph (Tier-Based Support Flow)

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
Designed a **minimal but production-minded LangGraph workflow** that:
- Tracks conversation state in a typed `SupportState`
- Routes users to different paths based on **user tier** (`vip` vs `standard`)
- Makes the routing logic **explicit, testable, and auditable**
