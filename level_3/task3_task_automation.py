import os
folders = ["Documents","Images","videos","projects"]
for folder in folders :
    os.makedirs(folder, exist_ok=True)
    print(f"{folder} folder created successfully!")
    print("\nTask Automation completed!")