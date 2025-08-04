import os as system
import music_tag as tags
from dotenv import load_dotenv;
# import shutil 
# import pandas as pd

# work_folder = system.getenv('FOLDER')
load_dotenv()
work_folder = system.environ['FOLDER'] #

# class Dir:
#     def __init__(self, name : str, folder : str, path : str) -> None:
#         self._name = name
#         self._folder = folder
#         self._path = path

# def setDirs(route : str):
#     dirs = []
#     for entry in system.scandir(route):
#         if entry.is_dir(follow_symlinks=False):
#             setDirs(route = entry.path)
#             my_dir = Dir(name = f"{entry.name.lower().replace(" ", "_").replace(",", "")}_dir", folder = entry.name, path = entry.path)
#             dirs.append(my_dir)
#     return dirs

# def listFiles(path : str):
#     files = []
#     for entry in system.scandir(path):
#         if entry.is_file(follow_symlinks=False):
#             files.append(entry)
#     return files

# vari = setDirs(work_folder)
# for item in vari:
#     print(item._folder)
# music = listMusic(vari[1]._path)
# print(music)

# def setColumns(directory : str, column : str = "Name", folder: str = "not route"):
#     dp = pd.DataFrame(directory, columns=[column])
#     dp["Folder"] = folder
#     dp.set_index(column, inplace=True)
#     return dp

# def rename_music_from_excel(origin_path : str):
#     dp = pd.read_excel("assets/fixed.xlsx")

#     for index in dp.index:
#         if str(dp["DELETE"][index]).strip().upper() == "NO":
#             if dp["GOOD"][index] == "NO":
#                 path = f"{origin_path}\\{dp["Folder"][index]}"
#                 old = f'{path}\\{dp["Name"][index]}'
#                 new = f'{path}\\{dp["FIXED"][index]}'
#                 print(dp["Name"][index])
#                 system.replace(old, new)

#         elif str(dp["DELETE"][index]).strip().upper() == "YES":
#             deleted_dir = f"{origin_path}\\Deleted"
#             if not system.path.exists(deleted_dir):
#                 system.mkdir(deleted_dir)
#             path_file = f'{origin_path}\\{dp["Folder"][index]}\\{dp["Name"][index]}'
#             new_location = f'{origin_path}\\Deleted\\{dp["Name"][index]}'
#             shutil.move(path_file, new_location)
    
#     print("Completed")

# rename_music_from_excel(origin_path = r"C:\Users\Harol\Downloads\MUSICA RENOMBRAR")

# dp_english = setColumns(directory = english_dir, folder = "English")
# dp_spanish = setColumns(directory = spanish_dir, folder = "Spanish")
# dp_spanish_christian = setColumns(directory = spanishChristian_dir, folder = "Spanish/Christian")
# dp_spanish_other = setColumns(directory = spanishOther_dir, folder = "Spanish/Other")
# dp_japanase_korean = setColumns(directory = japanese_korean_dir, folder = "Japanese, Korean")
# dp_french_portuguese = setColumns(directory = french_portuguese_dir, folder = "French, Portuguese")
# dp_relax = setColumns(directory = relax_dir, folder = "Relax")



# print(dp_english.head())
# music_dataframe = pd.concat([dp_english, dp_spanish, dp_spanish_christian, dp_spanish_other, dp_french_portuguese, dp_relax, dp_japanase_korean], axis=0)

# print(music_dataframe.head(-5))
# print(music_dataframe.count())

# current_path = system.getcwd()
# files = system.listdir(f"{current_path}/")

# if not system.path.exists("assets/"):
#     system.mkdir("assets")

# music_dataframe.to_excel('assets/music_excel.xlsx')

def change_music_tags(path : str):
    def split_music(music : str):
        if " - " in music:
            music_divided = music.split(" - ")
            if len(music_divided) == 2:
                music_divided[0] = music_divided[0].strip()
                reverse_extension_author = music_divided[1][::-1]
                split_extension_author = reverse_extension_author.split(".", 1)
                music_divided[1] = split_extension_author[1][::-1].strip()
                return {
                    "music_name":  music_divided[0],
                    "music_author": music_divided[1]
                }
            else:
                return f"This has more than one (-): {music}"
        else:
            return f"The music {music} does not have (-) in it"

    for entry in system.scandir(path):
        if entry.is_file(follow_symlinks=False):
            try:
                music = tags.load_file(entry.path)
                try:
                    data = split_music(entry.name)
                    if type(data) == dict:
                        music["tracktitle"] = data["music_name"]
                        music["artist"] = data["music_author"]
                        music.remove_tag("albumartist")
                        music.remove_tag("album")
                        try:
                            music.save()
                        except:
                            print("Error trying to save the music file")
                        print(f"Music: {music["title"]}, Artist: {music["artist"]}")
                    else:
                        print(data)
                except Exception as error:
                    print(error)
            except Exception as error:
                print(f"Ocurrio un error con musica {entry.name}")
                print(error)
        elif entry.is_dir(follow_symlinks=False):
            print(f"Entering to folder {entry.path}")
            change_music_tags(entry.path)

if work_folder != None:
    change_music_tags(work_folder)
    print("Exited")

else: 
    print(f"Music Folder Not found: {work_folder}")