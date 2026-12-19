def main():

    print("===== Personal Asset Library =====\n")

    assets = []

    while True:
        print("1. Add a new Asset")
        print("2. View Assets")
        print("3. Exit\n")

        choice = input("Select an option:\n")

        if choice == "1":
            new_asset = add_asset()
            assets.append(new_asset)
        elif choice == "2":
            display_assets(assets)
            print("")
        elif choice == "3":
            print("Exiting Application")
            break
        else:
            print("You Pressed The Wrong Buttons!!!!!")
    
def display_assets(assets):
    for asset in assets:
        print(f"Name: {asset['name']}")
        print(f"Asset Category: {asset['asset_type']}")
        print(f"File Format: {asset['file_type']}")

def add_asset():
    #All valid categories.
    asset_categories = [
    "3D Model",
    "Texture",
    "Material",
    "Animation",
    "Audio",
    "Other"
    ]
    name = input("Enter the asset's name:\n") 
    #Code for inputting the asset type.
    for index, category in enumerate(asset_categories, start=1):
        print(f"{index}. {category}")
    while True:
        choice = input("Select an asset category:\n")
        if not choice.isdigit():
            print("Invalid selection. Please enter a number.")
            continue
        if int(choice) < 1 or int(choice) > len(asset_categories):
            print("Number out of range of selection try again.")
            continue
        
        asset_type = asset_categories[int(choice) - 1]
        break
    #Code for inputting the file type.
    asset_filetype ={
        "3D Model": [".fbx",".obj",".glb"],
        "Texture": [".png",".jpg",".tga"],
        "Material": [".mat"],
        "Animation": [".fbx"],
        "Audio": [".wav",".mp3",".ogg"],
        "Other": [".txt",".json",".zip"]
    }
    valid_file = asset_filetype[asset_type]
    for index, filetype in enumerate(valid_file, start=1):
        print(f"{index}. {filetype}")
    while True:
        choice = input("Select a file type:\n")
        if not choice.isdigit():
            print("Invalid selection. Please enter a number.")
            continue
        if int(choice) < 1 or int(choice) > len(valid_file):
            print("Number out of range of selection try again.")
            continue

        file_type = valid_file[int(choice) - 1]
        break
    new_asset ={
        "name": name,
        "asset_type": asset_type,
        "file_type": file_type
    }
    return new_asset

main()