import http.server
import socketserver
import json
import csv
import os
import base64
from datetime import datetime

PORT = 8000
FILE_PATH = "invoices.csv"
INVOICE_DIR = "invoices"

class InvoiceHandler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/save-invoice':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            
            file_exists = os.path.isfile(FILE_PATH)
            
            try:
                # Save to CSV
                with open(FILE_PATH, 'a', newline='', encoding='utf-8') as csvfile:
                    fieldnames = ['Invoice Number', 'Date', 'Client Name', 'Total Amount', 'Timestamp']
                    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                    
                    if not file_exists:
                        writer.writeheader()
                    
                    writer.writerow({
                        'Invoice Number': data.get('invoiceNumber', ''),
                        'Date': data.get('date', ''),
                        'Client Name': data.get('clientName', ''),
                        'Total Amount': data.get('totalAmount', ''),
                        'Timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    })

                # Save PDF if provided
                if 'pdfData' in data:
                    if not os.path.exists(INVOICE_DIR):
                        os.makedirs(INVOICE_DIR)
                    
                    invoice_num = data.get('invoiceNumber', 'Unknown')
                    # Sanitize client name for filename
                    client_name = "".join([c for c in data.get('clientName', 'Client') if c.isalpha() or c.isdigit() or c==' ']).strip()
                    filename = f"{invoice_num}_{client_name}.pdf"
                    file_path = os.path.join(INVOICE_DIR, filename)
                    
                    pdf_content = base64.b64decode(data['pdfData'])
                    with open(file_path, 'wb') as pdf_file:
                        pdf_file.write(pdf_content)
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'status': 'success', 'message': 'Invoice and PDF saved successfully'}).encode('utf-8'))
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'status': 'error', 'message': str(e)}).encode('utf-8'))
        else:
            self.send_error(404, "File not found")

print(f"Starting server at http://localhost:{PORT}")
with socketserver.TCPServer(("", PORT), InvoiceHandler) as httpd:
    print(f"Serving at http://localhost:{PORT}")
    httpd.serve_forever()
