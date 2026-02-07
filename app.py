import streamlit as st
import hashlib
import time
import json
import os

def generate_hash(file_bytes) :
    sha=hashlib.sha256()
    sha.update(file_bytes)
    return sha.hexdigest()

def load_records():
    if not os.path.exists("records.json"):
        return []
    with open("records.json","r") as file:
        data=json.load(file)
        return data.get("records",[])

def save_records(records):
    with open("records.json","w") as file:
        json.dump({"records":records},file,indent=4)

    
st.title("File Integrity Verification System")

st.header("Register File")
st.info("Register a file once to store it's integrity hash")
#Upload a file and click on the button 'Register this file' to store its identity in the local database json
uploaded_file=st.file_uploader("Upload the file here : ",key="uploader_a")
if uploaded_file is not None :
    file_bytes=uploaded_file.read()
    filehash=generate_hash(file_bytes)
    timestamp=time.time()
    records=load_records()
    st.write("sha256 hash : ",filehash,"Timestamp : ",timestamp)
    if st.button("Register this file"):
        stored_records=load_records()
        hashes=[r["hash"] for r in stored_records]
        if filehash not in hashes:
            record={
                "hash":filehash,
                "timestamp":timestamp,
                "filename":uploaded_file.name
            }
            stored_records.append(record)
            save_records(stored_records)
            st.success("Registered successfully")
        else:
            st.error("Already existing data..!!")


st.header("Verify File Integrity")
st.info("Upload a file to check if it matches a previously registered hash")
#Upload a file to check whether it is already existing in the local database or not meaning matching or not
uploaded=st.file_uploader("Upload the file here : ",key="uploader_b")
if uploaded is not None:
    file_bytes=uploaded.read()
    file_hash=generate_hash(file_bytes)
    records=load_records()
    stored_hashes=[r["hash"] for r in records]
    if file_hash in stored_hashes:
        st.success("Match : File integrity verified")
    else:
        st.error("NO MATCH : File integrity not verified")

st.header("Limitations")
st.info("This system assumes honest first registration")