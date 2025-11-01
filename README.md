# Netflix Movies & TV Shows Analysis

A small Flask web app that analyzes a Netflix titles dataset and visualizes trends, country breakdowns, and rating distributions.

This repository contains a simple interactive dashboard built with Flask, pandas, Matplotlib and Seaborn. The app renders charts server-side and embeds them in templates. Screenshots of the main pages are included below.

## Project structure

- `main.py` - Flask application and data processing
- `data/netflix_titles.csv` - dataset used for analysis
- `templates/` - HTML templates for pages (home, trends, country, ratings)
- `static/` - static files
  - `static/images/` - screenshots used in this README
  - `static/css/styles.css` - stylesheet

## Screenshots

Home page

![Home page](static/images/Home.png)

Trends page

![Trends page](static/images/Trends.png)

Country breakdown page

![Country page](static/images/Country.png)

> Note: Images are stored in `static/images`. If images don't render on GitHub, confirm they are committed to the repository.

## Getting started

Requirements

- Python 3.8+ recommended
- The app uses: Flask, pandas, matplotlib, seaborn

Install dependencies (example):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install flask pandas matplotlib seaborn
```

Run the app

```powershell
python main.py
```

Then open http://127.0.0.1:5000/ in your browser.

## Notes

- `main.py` saves plots to base64 and embeds them in the templates. The dataset `data/netflix_titles.csv` must be present in the `data/` folder.
- If you want to add or update screenshots, place them into `static/images` and update this README accordingly.

## License

This project is provided as-is for demonstration purposes.

---

If you'd like, I can also:
- Add a `requirements.txt` file
- Automatically generate smaller thumbnail images and reference them in the README
- Commit the files and open a PR (if you're using a git repo)

Tell me which of these extras you'd like.