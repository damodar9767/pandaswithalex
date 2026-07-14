import os , shutil

path= r'C:/Users/Tadas/Downloads/archive1/'

folders = ['Images','Text Files','CSV Files']

for folder in folders:
    if folder not in os.listdir(path):
        os.mkdir(path + folder)

files = os.listdir(path)

for file in files:
    if '.csv' in file and not os.path.exists(path + 'CSV Files/' + file):
        shutil.move(path + file,path + 'CSV Files/' + file)
    elif '.jpg' in file and not os.path.exists(path + 'Images/' + file):
        shutil.move(path + file,path + 'Images/' + file)
    elif '.txt' in file and not os.path.exists(path + 'Text Files/' + file):
        shutil.move(path + file,path + 'Text Files/' + file)
    else:
        print("some files were not moved ")