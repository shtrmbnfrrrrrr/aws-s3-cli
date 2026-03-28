# S3 Bucket CLI Tool

A command-line interface for managing AWS S3 buckets and objects using boto3.

---

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install boto3 python-dotenv
```

Create a `.env` file with your AWS credentials:

```
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
AWS_REGION=us-east-1
```

---

## Usage

### Buckets

```bash
# List all buckets
python3 main.py -lb

# Create a bucket
python3 main.py -bn my-bucket -cb -region us-east-1

# Create multiple buckets
python3 main.py -bn my-bucket -cb -region us-east-1 -nb 5

# Delete a bucket
python3 main.py -bn my-bucket -db

# Check if bucket exists
python3 main.py -bn my-bucket -be

# Read bucket policy
python3 main.py -bn my-bucket -rp

# Assign read policy
python3 main.py -bn my-bucket -arp

# Assign multiple policy
python3 main.py -bn my-bucket -amp

# Set bucket encryption
python3 main.py -bn my-bucket -ben

# Read bucket encryption
python3 main.py -bn my-bucket -rben

# Check versioning status
python3 main.py -bn my-bucket -bv
```

### Objects

```bash
# List objects in a bucket
python3 main.py -bn my-bucket -lo

# Upload a small file
python3 main.py -bn my-bucket -uf -fp ./photo.jpg

# Upload a small file with mimetype validation
python3 main.py -bn my-bucket -uf -fp ./photo.jpg -mv

# Upload a large file (multipart)
python3 main.py -bn my-bucket -ulf -fp ./video.mp4

# Download from URL and upload to bucket
python3 main.py -bn my-bucket -ol https://example.com/image.jpg -du

# Delete an object
python3 main.py -bn my-bucket -dob -key "filename.jpg"

# Organize objects into folders by extension
python3 main.py -bn my-bucket -org
```

### Versioning

```bash
# Check versioning status
python3 main.py -bn my-bucket -bv

# List versions of a file
python3 main.py -bn my-bucket -fv -key "filename.jpg"

# Restore previous version
python3 main.py -bn my-bucket -rv -key "filename.jpg"
```

### Lifecycle

```bash
# Set lifecycle policy (auto-delete objects after 120 days)
python3 main.py -bn my-bucket -lcp
```

---

## Project Structure

```
├── main.py              # CLI entrypoint
├── auth.py              # AWS client initialization
├── bucket/
│   ├── crud.py          # Bucket create, read, delete
│   ├── encryption.py    # Bucket encryption
│   ├── lifecycle.py     # Lifecycle policies
│   ├── policy.py        # Bucket policies
│   └── versioning.py    # Bucket versioning
├── object/
│   ├── crud.py          # Object upload, download, delete
│   └── organize.py      # Organize objects by extension
├── .env                 # AWS credentials (do not commit)
└── pyproject.toml       # Dependencies
```
