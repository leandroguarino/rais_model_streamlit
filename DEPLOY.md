# Deploy Instructions for Streamlit Community Cloud

## 1. Prepare Repository

1. Create a new repository on GitHub
2. Upload all files from streamlit_app/ folder
3. Make sure the repository is public

## 2. Deploy on Streamlit Community Cloud

1. Go to https://share.streamlit.io/
2. Sign in with your GitHub account
3. Click "New app"
4. Fill in the details:
   - Repository: your-username/your-repo-name
   - Branch: main (or master)
   - Main file path: app.py
5. Click "Deploy!"

## 3. Files Required in Repository

Your repository should contain:
```
├── app.py
├── requirements.txt
├── decision_tree_model.joblib
├── data/
│   └── rais_2018.csv
└── README.md
```

## 4. Important Notes

- The repository MUST be public for free tier
- All dependencies must be listed in requirements.txt
- Large files (>100MB) need Git LFS or should be hosted elsewhere
- First deployment may take 5-10 minutes

## 5. Alternative Free Hosting Options

### Heroku (Free tier discontinued)
### Railway
1. Connect GitHub repository
2. Add buildpack: heroku/python
3. Set command: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`

### Render
1. Connect GitHub repository
2. Set build command: `pip install -r requirements.txt`
3. Set start command: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`

### Hugging Face Spaces
1. Create new Space on https://huggingface.co/spaces
2. Choose Streamlit SDK
3. Upload files or connect GitHub

## 6. Troubleshooting

- If data files are too large, consider using cloud storage (AWS S3, Google Drive, etc.)
- Make sure all file paths are relative
- Check that all dependencies have compatible versions
