# Automated Document Processing System

A Python-based automation system designed to handle enterprise-style document workflows. It reads, classifies, summarizes, and reports on documents from multiple formats including PDF, DOCX, Excel, and Text.

## 🚀 Features

- **Multi-Format Support**: Reads `.pdf`, `.docx`, `.xlsx`, and `.txt` files.
- **Auto-Categorization**: Classifies documents into **HR**, **Finance**, **Operations**, or **Legal** using keyword rules.
- **Metadata Extraction**: Extracts dates, monetary amounts, and keywords.
- **Summary Generation**: Generates concise text summaries.
- **PDF Reporting**: Produces professional PDF reports for each processed document.
- **Logging**: Centralized logging for auditing and debugging.

## 📂 Folder Structure

```
project/
│── input_documents/      # Place your input files here
│── output/
│   ├── summaries/        # Generated text summaries
│   ├── categories/       # Detected categories
│   ├── reports/          # Final PDF reports
│── logs/                 # Process logs (process.log)
│── utils/                # Utility modules (Readers, Classifiers, etc.)
│── main.py               # Main application entry point
│── verification_setup.py # Script to generate dummy test data
│── requirements.txt      # Project dependencies
```

## 🛠️ Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository_url>
    cd <repository_name>
    ```

2.  **Install Dependencies**:
    The project relies on several Python libraries. Install them using pip:
    ```bash
    pip install -r requirements.txt
    ```
    *Key libraries: `pdfplumber`, `python-docx`, `openpyxl`, `reportlab`.*

## ▶️ Usage

1.  **Prepare Input**:
    Place your documents (PDF, Word, Excel, Text) inside the `input_documents/` folder.

    > **Tip**: You can run `python verification_setup.py` to automatically generate some dummy test files.

2.  **Run the System**:
    Execute the main script:
    ```bash
    python main.py
    ```

3.  **Check Output**:
    -   **Summaries**: `output/summaries/`
    -   **Reports**: `output/reports/`
    -   **Logs**: `logs/process.log`

## 🧩 Modules

-   **`main.py`**: Orchestrates the entire pipeline.
-   **`utils/file_reader.py`**: Handles reading of different file formats.
-   **`utils/classifier.py`**: Implements rule-based categorization logic.
-   **`utils/report_generator.py`**: Uses `reportlab` to generate PDF reports.
-   **`utils/logger.py`**: Configures the logging system.

## 📝 License
This project is for educational and simulation purposes.
