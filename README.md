# Smart Home Simulator

A smart home prototype: a web dashboard (Arabic interface), energy consumption calculation and analysis, and an image model that recognizes residents and visitors.

**Live demo:** https://rawdaelshafiey.github.io/smart_home_simulator/

## Repository contents

| Path | Purpose |
|---|---|
| `index.html`, `smart_home.css` | Dashboard |
| `images/` | Room images |
| `New folder/Python Script File .py` | Energy calculator |
| `New folder/Google Colab Notebook.ipynb` | Consumption analysis |
| `New folder/Book 2(Sheet1).csv` | Data for the analysis |
| `New folder/smart_home_energy.csv` | Extra sample data |
| `New folder (2)/` | Recognition model (`keras_model.h5`, `labels.txt`) and its notebook |

## Requirements

- A modern web browser
- Python 3 (for the calculator)
- A Google account (for Google Colab)

## Installation

```bash
git clone https://github.com/RawdaElshafiey/smart_home_simulator.git
cd smart_home_simulator
```

Or choose **Code** > **Download ZIP** and extract it.

## Usage

### 1. Dashboard
Open `index.html` in your browser, or start a local server and visit http://localhost:8000

```bash
python -m http.server 8000
```

### 2. Energy calculator

```bash
python "New folder/Python Script File .py"
```

Enter each device's name, power in watts and daily usage hours. Type `done` (or `تم`) to finish. The prompts are in Arabic.

### 3. Consumption analysis
1. Open `Google Colab Notebook.ipynb` in [Google Colab](https://colab.research.google.com).
2. Upload `Book 2(Sheet1).csv` using the Files icon.
3. Select **Runtime** > **Run all**.

### 4. Visitor recognition
1. Open `Google Colab_teachable-machine.ipynb` in Colab.
2. Upload `keras_model.h5` and `labels.txt`.
3. Select **Run all**, then upload a person's photo when the upload button appears.
