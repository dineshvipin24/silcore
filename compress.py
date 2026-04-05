import zipfile
import os

def zipdir(path, ziph):
    # ziph is zipfile handle
    for root, dirs, files in os.walk(path):
        # Skip unnecessary large folders
        if '__pycache__' in root or '.venv' in root or '.git' in root or 'node_modules' in root:
            continue
            
        for file in files:
            file_path = os.path.join(root, file)
            # Skip the zip file itself and the script
            if file == 'TINY_ML_Submission.zip' or file == 'compress.py':
                continue
                
            # Add to zip with relative path
            ziph.write(file_path, os.path.relpath(file_path, path))

if __name__ == '__main__':
    print("Compressing folder...")
    with zipfile.ZipFile('TINY_ML_Submission.zip', 'w', zipfile.ZIP_DEFLATED) as zipf:
        zipdir('.', zipf)
    
    size_mb = os.path.getsize('TINY_ML_Submission.zip') / (1024 * 1024)
    print(f"Successfully created TINY_ML_Submission.zip ({size_mb:.2f} MB)")
