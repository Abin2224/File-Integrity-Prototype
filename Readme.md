This project is a prototype exploring file integrity verification using cryptographic hashing. It does not claim to prove authenticity, originality, or deepfake resistance.

What it demonstrates : Integrity of the file.

What integrity means here : 
    -Whether the uploaded file already exists in the local database or not.
    -This system assumes honest first registration

What this system does not do :
    -Prove the originality of the file
    -Resistance against deepfake

Why integrity alone is not sufficient :
    -There are many loopholes. The integrity here is very easy to break/overcome

Lessons learned :

    The main and fundamental question that i had when working on this was..
    For this project to check the integrity of the uploaded file, the database(here the local json) must have hash data initially.
    If someone want to prove the integrity of the file to another person, he can just save the hash to json and then re-upload the file infront of the person whom he/she wants to prove the integrity.. 
    BUT..
    This project does not prove the originality or truthfulness of a file.
    It just gives the idea that this file hash was saved previously





Why this problem is hard

Future directions (bullets only)