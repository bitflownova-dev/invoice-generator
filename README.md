# Bitflow Nova Invoice Generator

A simple, self-hosted invoice generator for Bitflow Nova.

## Features
- **Web-based Interface**: Clean, printable invoice template.
- **Auto-Calculation**: Automatically calculates totals and GST.
- **PDF Generation**: Saves invoices as PDF files.
- **Record Keeping**: Logs all invoices to a CSV file.

## Setup & Usage

1. **Install Python**: Ensure you have Python installed on your system.
2. **Run the Server**:
   ```bash
   python server.py
   ```
3. **Open in Browser**:
   Go to [http://localhost:8000](http://localhost:8000)

## File Structure
- `index.html`: The main invoice template.
- `server.py`: The Python backend for saving files.
- `assets/`: Contains the logo and QR code.
- `invoices/`: Generated PDF invoices will be saved here (ignored by git).
- `invoices.csv`: Record of all generated invoices (ignored by git).
