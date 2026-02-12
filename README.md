\# Event-Driven Serverless Image Processing Platform



\## 📌 Overview



A production-ready serverless application built using AWS Lambda (container image), Amazon S3 event triggers, and CloudWatch logging.



When a file is uploaded to an S3 bucket, a container-based Lambda function automatically processes and copies it to a destination bucket.



---



\## 🏗 Architecture



S3 Upload → Lambda (Docker container) → S3 Output → CloudWatch Logs



---



\## 🚀 Key Features



\- Docker-based Lambda deployment via Amazon ECR

\- Event-driven architecture using S3 triggers

\- IAM role-based secure permissions

\- Automated file processing

\- CloudWatch logging for observability

\- URL-safe object key handling



---



\## 🛠 Technologies Used



\- AWS Lambda (Container Image)

\- Amazon S3

\- Amazon ECR

\- IAM

\- CloudWatch Logs

\- Docker

\- Python (boto3)



---



\## 🔧 How It Works



1\. User uploads file to S3 upload bucket

2\. S3 triggers Lambda function

3\. Lambda container processes file

4\. File copied to processed bucket

5\. Logs recorded in CloudWatch



---



\## 📚 Lessons Learned



\- Docker image manifest compatibility with Lambda

\- OCI vs Docker v2 schema differences

\- S3 event URL encoding handling

\- Git Bash path conversion issues

\- Production-level debugging techniques



---



\## 👨‍💻 Author



Shakil Hossain



