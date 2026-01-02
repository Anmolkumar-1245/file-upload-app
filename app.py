from flask import Flask, render_template, request
import boto3

app = Flask(__name__)

S3_BUCKET = "file-upload-bucket-ak"
AWS_REGION = "ap-south-1"   # 👈 VERY IMPORTANT (change if your bucket region is different)

s3 = boto3.client("s3", region_name=AWS_REGION)

@app.route('/')
def index():
    return render_template('upload.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files.get('file')

    if not file:
        return "No file selected"

    try:
        s3.upload_fileobj(file, S3_BUCKET, file.filename)
        return "File uploaded successfully to S3!"
    except Exception as e:
        return f"S3 upload failed: {str(e)}"

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=80, debug=True)
