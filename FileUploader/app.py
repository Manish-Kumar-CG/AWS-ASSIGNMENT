import streamlit as st
import boto3
from botocore.exceptions import NoCredentialsError, ClientError

st.title("File Uploader")

# Inputs
bucket_name = st.text_input("Enter Bucket Name")
FileName = st.text_input("Enter File Name (with extension)")
uploaded_file = st.file_uploader("Choose a file to upload")

if st.button("Upload"):
    if not bucket_name or not FileName or not uploaded_file:
        st.error("Please provide all inputs: bucket name, file path, and file.")
    else:
        try:
            # Initialize S3 client
            s3 = boto3.client('s3')

            # Upload file
            s3.upload_fileobj(uploaded_file, bucket_name, FileName)
            st.success(f"File uploaded successfully to {bucket_name}/{FileName}")

            # Public URL
            public_url = f"https://{bucket_name}.s3.eu-north-1.amazonaws.com/{FileName}"
            st.write("Public URL:", public_url)

            # List objects in bucket
            response = s3.list_objects_v2(Bucket=bucket_name)
            if 'Contents' in response:
                st.write("Objects in bucket:")
                for obj in response['Contents']:
                    st.write(obj['Key'])
            else:
                st.write("No objects found in the bucket.")

        except NoCredentialsError:
            st.error("AWS credentials not found. Please configure them.")
        except ClientError as e:
            st.error(f"Client error: {e}")
        except Exception as e:
            st.error(f"An unexpected error occurred: {e}")