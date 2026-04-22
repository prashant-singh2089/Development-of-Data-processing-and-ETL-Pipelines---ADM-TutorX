from flask import Flask, request, render_template, send_file, flash, redirect, url_for
import pandas as pd
import os
import tempfile
import uuid

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this in production
app.config['API_KEY'] = os.environ.get('API_KEY', 'your_api_key_here')  # Configure your API key here

UPLOAD_FOLDER = tempfile.gettempdir()
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Data type configurations
DATA_TYPES = {
    'students': {
        'name': 'Student Information',
        'date_cols': ['Date_of_Birth'],
        'required_cols': ['Student_ID', 'Full_Name'],
        'description': 'Upload student demographic data including names, IDs, dates of birth, etc.'
    },
    'attendance': {
        'name': 'Attendance Records',
        'date_cols': ['Date'],
        'required_cols': ['Student_ID', 'Date', 'Status'],
        'description': 'Upload student attendance data with dates and attendance status.'
    },
    'performance': {
        'name': 'Academic Performance',
        'date_cols': [],
        'required_cols': ['Student_ID', 'Subject', 'Exam_Score'],
        'description': 'Upload student grades, scores, and academic performance metrics.'
    },
    'homework': {
        'name': 'Homework Submissions',
        'date_cols': ['Due_Date'],
        'required_cols': ['Student_ID', 'Assignment_ID', 'Due_Date'],
        'description': 'Upload homework assignment data including due dates and completion status.'
    },
    'communication': {
        'name': 'Teacher-Parent Communication',
        'date_cols': ['Date'],
        'required_cols': ['Student_ID', 'Date', 'Type'],
        'description': 'Upload records of communications between teachers and parents.'
    }
}

def validate_columns(df, data_type):
    config = DATA_TYPES[data_type]
    required = config.get('required_cols', [])
    missing = [col for col in required if col not in df.columns]
    return missing


def clean_data(df, data_type):
    """Clean the data based on data type configuration."""
    config = DATA_TYPES[data_type]
    
    # Handle Date Columns
    for date_col in config['date_cols']:
        if date_col in df.columns:
            df[date_col] = pd.to_datetime(df[date_col], errors='coerce').dt.date
    
    # Special handling for Performance table
    if data_type == 'performance' and 'Homework_Completion_%' in df.columns:
        df.rename(columns={'Homework_Completion_%': 'Homework_Completion_Pct'}, inplace=True)
    
    # General cleaning
    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # Normalize text columns and handle missing values
    for col in df.columns:
        if df[col].dtype == 'object':
            # Strip whitespace and normalize empty values
            df[col] = df[col].astype(str).str.strip()
            df[col].replace({'nan': '', 'None': '', 'NONE': '', 'null': '', 'NULL': ''}, inplace=True)

            if any(keyword in col.lower() for keyword in ['phone', 'contact', 'mobile', 'tel']):
                # Use a consistent placeholder for missing phone/contact values
                df[col] = df[col].replace({'': 'Unknown'})
            else:
                df[col].fillna('', inplace=True)
        elif df[col].dtype in ['int64', 'float64']:
            df[col].fillna(0, inplace=True)

    return df

@app.route('/')
def home():
    return render_template('index.html', data_types=DATA_TYPES)

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        flash('No file part')
        return redirect(url_for('home'))
    
    file = request.files['file']
    data_type = request.form.get('data_type')
    
    if file.filename == '':
        flash('No selected file')
        return redirect(url_for('home'))
    
    if data_type not in DATA_TYPES:
        flash('Invalid data type')
        return redirect(url_for('home'))
    
    if file and file.filename.endswith('.csv'):
        # Generate unique filename
        unique_id = str(uuid.uuid4())
        filename = f"{data_type}_{unique_id}.csv"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        # Save uploaded file
        file.save(filepath)
        
        try:
            # Read and validate uploaded data
            df = pd.read_csv(filepath)
            missing_cols = validate_columns(df, data_type)
            if missing_cols:
                flash(
                    f"Uploaded CSV is missing required columns for {DATA_TYPES[data_type]['name']}: {', '.join(missing_cols)}"
                )
                return redirect(url_for('home'))

            cleaned_df = clean_data(df, data_type)
            
            # Save cleaned data
            cleaned_filename = f"cleaned_{filename}"
            cleaned_filepath = os.path.join(app.config['UPLOAD_FOLDER'], cleaned_filename)
            cleaned_df.to_csv(cleaned_filepath, index=False)
            
            # Store in session for download
            flash(f'Data cleaned successfully! {len(cleaned_df)} rows processed.')
            return render_template('result.html', 
                                 original_filename=file.filename,
                                 cleaned_filename=cleaned_filename,
                                 data_type=data_type,
                                 row_count=len(cleaned_df),
                                 data_types=DATA_TYPES)
        
        except Exception as e:
            flash(f'Error processing file: {str(e)}')
            return redirect(url_for('home'))
    
    flash('Invalid file type. Please upload a CSV file.')
    return redirect(url_for('home'))

@app.route('/download/<filename>')
def download_file(filename):
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    if os.path.exists(filepath):
        return send_file(filepath, as_attachment=True, download_name=filename)
    else:
        flash('File not found')
        return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)