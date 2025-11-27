---

# Snake Water Gun Game — Streamlit App

This is a simple interactive **Snake–Water–Gun** game built using **Streamlit**.
Users can log in with a username, play the game, track wins/losses, and log out.

---

## Features

* Username login (auto-converts to uppercase)
* Sidebar navigation
* Interactive buttons for Snake, Water, and Gun
* Random computer moves
* Win/Loss counter stored with Streamlit session state
* Simple and clean UI layout

---

## Project Structure

```
/your-project-folder
│
├── Game_main.py          # Main Streamlit application
├── snake.jpg             # Snake image
├── water.jpg             # Water image
├── gun.jpg               # Gun image
└── rattlesnake.png       # App icon
```

---

## Requirements

Use the following `requirements.txt`:

```
streamlit
```

No other packages are required.

---

## How to Run Locally

1. Install Streamlit:

```
pip install streamlit
```

2. Run the app:

```
streamlit run Game_main.py
```

3. Open the displayed URL in your browser.

---

## Deployment (Streamlit Cloud)

1. Upload your project to GitHub.
2. Make sure the following files are included:

   * `Game_main.py`
   * `requirements.txt`
   * All image files (`snake.jpg`, `water.jpg`, `gun.jpg`, `rattlesnake.png`)
3. Deploy the repository on **streamlit.io**.
4. Ensure your `requirements.txt` contains only:

```
streamlit
```

---

## Notes

* Do not include `python` or image names in the `requirements.txt`.
* All image files must be placed in the same directory as the Python script.


