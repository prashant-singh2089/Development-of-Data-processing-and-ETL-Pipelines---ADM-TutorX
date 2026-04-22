# EdTech Data Cleaning Portal

A modern, beautiful web application for uploading raw educational data, performing automated data cleaning, and providing analyst-ready datasets.

## ✨ Features

- **🎨 Modern UI/UX**: Beautiful gradient designs, smooth animations, and responsive layout
- **📊 Multiple Data Types**: Support for student information, attendance records, academic performance, homework submissions, and teacher-parent communications
- **🔧 Automated Cleaning**:
  - Date parsing and standardization
  - Duplicate record removal
  - Missing value handling
  - Column name standardization
- **🎯 EdTech Focus**: Specifically designed for educational data types
- **📱 Responsive Design**: Works perfectly on desktop, tablet, and mobile devices
- **🎪 Interactive Elements**: Drag-and-drop file upload, animated feedback, and smooth transitions

## 🚀 Quick Start

### Option 1: Using the run script
```bash
python run_web.py
```

### Option 2: Direct execution
```bash
cd web
python app.py
```

Then open `http://127.0.0.1:5000/` in your browser.

## 🎨 Design Highlights

### **Visual Design**
- **Gradient Backgrounds**: Beautiful color gradients throughout the interface
- **Glass Morphism**: Modern glass-like effects with backdrop blur
- **Smooth Animations**: CSS animations for page transitions and interactions
- **Font Awesome Icons**: Professional icons for better visual communication
- **Inter Font**: Modern, clean typography

### **User Experience**
- **Drag & Drop**: Intuitive file upload with drag-and-drop support
- **Real-time Feedback**: Dynamic form updates and loading states
- **Progress Indicators**: Visual feedback during data processing
- **Responsive Cards**: Hover effects and smooth transitions
- **Color-coded Data Types**: Each data type has its own color theme

### **Interactive Features**
- **File Preview**: Shows selected file name and size
- **Data Type Descriptions**: Dynamic descriptions based on selection
- **Animated Success Page**: Celebration-style completion page
- **Download Buttons**: Styled download links with hover effects

## 📋 Supported Data Types

| Data Type | Icon | Description |
|-----------|------|-------------|
| **Student Information** | 👨‍🎓 | Demographics, IDs, dates of birth |
| **Attendance Records** | 📅 | Daily attendance with dates |
| **Academic Performance** | 📈 | Grades, scores, completion percentages |
| **Homework Submissions** | 📚 | Assignments with due dates |
| **Teacher-Parent Communication** | 💬 | Communication logs |

## 🔧 Data Cleaning Process

The application applies the following cleaning steps:

1. **📅 Date Standardization**: Converts date columns to proper date format
2. **🗑️ Duplicate Removal**: Eliminates duplicate records
3. **🔧 Missing Value Handling**: Fills missing values with appropriate defaults
4. **🏷️ Column Renaming**: Standardizes column names (e.g., "Homework_Completion_%" → "Homework_Completion_Pct")

## 🛠️ Technical Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Bootstrap 5, Custom CSS with CSS Variables
- **Icons**: Font Awesome 6
- **Fonts**: Google Fonts (Inter)
- **Animations**: CSS Animations and Transitions

## 📱 Browser Support

- Chrome 80+
- Firefox 75+
- Safari 13+
- Edge 80+

## 🔒 Security Notes

This is a development version. In production, implement:
- File type validation and size limits
- Secure file storage and cleanup
- User authentication and authorization
- HTTPS encryption
- Rate limiting and CSRF protection

## 🤝 Contributing

Feel free to enhance the UI/UX further by:
- Adding more animations
- Implementing dark mode
- Adding data visualization previews
- Creating custom themes
- Adding more interactive elements
2. **Duplicate Removal**: Eliminates duplicate records
3. **Missing Value Handling**: Fills missing values with appropriate defaults
4. **Column Renaming**: Standardizes column names (e.g., "Homework_Completion_%" → "Homework_Completion_Pct")

## Security Note

This is a development version. In production, implement proper security measures including:
- File type validation
- File size limits
- Secure file storage
- Authentication
- HTTPS