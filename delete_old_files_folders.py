import os
import time

DAYS = 5
FOLDERS = [
    "/path/to/folder/test_data",
]
TOTAL_DELETED_SIZE = 0
TOTAL_DELETED_FILE = 0
TOTAL_DELETED_DIRS = 0

nowTime = time.time()             #Get current time in seconds
ageTime = nowTime - 60*60*24*DAYS #Get file age in seconds

def delete_old_files(folder):
    global TOTAL_DELETED_SIZE
    global TOTAL_DELETED_FILE
    for path, dirs, files in os.walk(folder):
        for file in files:
            fileName = os.path.join(path, file)      #Get full file name with path
            fileTime = os.path.getmtime(fileName)    #Get file age in seconds
            if fileTime < ageTime:
                fileSize = os.path.getsize(fileName) # Get file size
                TOTAL_DELETED_SIZE += fileSize
                TOTAL_DELETED_FILE += 1
                print("Deleting file: " + str(fileName))
                os.remove(fileName)

def delete_empty_dirs(folder):
    global TOTAL_DELETED_DIRS
    empty_dirs_in_this_run = 0
    for path, dirs, files in os.walk(folder):
        if (not dirs) and (not files):
            TOTAL_DELETED_DIRS += 1
            empty_dirs_in_this_run += 1
            print("Deleting directory: " + str(path))
            os.rmdir(path)
    if empty_dirs_in_this_run > 0:
            delete_empty_dirs(folder)

#====================Main====================
start_time = time.asctime()

for folder in FOLDERS:
    print(folder)
    delete_old_files(folder)
    delete_empty_dirs(folder)

finish_time = time.asctime()    

print("<------------------------------------------>")
print("Start time:                " + str(start_time))
print("Total deleted size:        " + str(TOTAL_DELETED_SIZE/1024/1024) + " MB")
print("Total deleted files:       " + str(TOTAL_DELETED_FILE))
print("Total deleted directories: " + str(TOTAL_DELETED_DIRS))
print("Finish time:               " + str(finish_time))
print("<------------------EOF--------------------->")