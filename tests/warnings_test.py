from miscellaneous import paths
import os

assets = [
    1,
    2,
    3,
    4,
]
    
# file_count = len([name for name in os.listdir(paths.ASSETS_DIR) if os.path.isfile(os.path.join(paths.ASSETS_DIR, name))])
# print(file_count)
file_count = len(os.listdir(paths.IMAGES_DIR))
if file_count > len(assets):
    print("ERROR")