#Zines of IU (ZIU)
#author: Logan Grisby
#project: (zine) library catalogue
# This basic library catalogue allows users to view zines, add zines, and to search for zines

import webbrowser
import os
import csv



#1) CREATING ZINE CATALOGUE

#a dictionary of zines
zine1 = {
  "title": "unhoused",
  "author": "Unknown",
  "year": 2024,
  "genre": "nonfiction - social issues",
  "about": "'Unhoused' is about providing information about homelessness by providing statistics, demystifying myths about homelessness, and providing resources for those experiencing homelessness.",
  "pdfs": "pdfs/unhoused.pdf"
}

zine2 = {
  "title": "Cops Aren't Your Friends",
  "author": "Unknown",
  "year": 2024,
  "genre": "political nonfiction",
  "about": "'Cops Aren't Your Friends' is about providing information about police brutality, statistical information of the demographics that are incarcarated or killed, and resources and further readings related to this topic.",
  "pdfs": "pdfs/CopsArentYourFriends.pdf"
}

zine3 = {
  "title": "Predatory Journals",
  "author": "Benjamin Tovar",
  "year": 2024,
  "genre": "nonfiction - writing and publishing",
  "about": "'Predatory Journals' are about deceptive academic publications that exploit authors by charging high frees. The zine goes into detail of the signs that writers should be suspicious of, signs of a good journal, and were to publish.",
  "pdfs": "pdfs/Predatory journals.pdf"
}

zine4 = {
  "title": "Museums Don't Poison the Water Supply",
  "author": "Unknown",
  "year": 2026,
  "genre": "political nonfiction",
  "about": "'Museums Don't Poision the Water Supply' is a zine about Indianapolis's budgeting priorities. The zine provides information about the types of positions that are eradicated, political officials behind the budgeting process, and information about AI companies and data centers in this region.",
  "pdfs": "pdfs/Museums don't poison the water supply.pdf"
}



#2) ORGANIZE ZINES

#store all zine records inside a list or dictionary
ziu_catalogue = {
  "First Zine": zine1,
  "Second Zine": zine2,
  "Third Zine": zine3,
  "Fourth Zine": zine4
}



#3) ORGANIZE ZINE METADATA

def clean_title(title="Unknown Title"):
  return title.strip().title()

#4) CATAGORIZE ZINES BY YEAR

def year_category(year):
  if int(year) == 2026:
    return "Most Recent"
  else:
    return "Archived Zine"



#5) PROCESS BOOK RECORDS

processed_zines = []

for zines in ziu_catalogue.values():

  #Clean metadata
  title = clean_title(zines['title'])
  author = zines["author"].strip().title()
  category = year_category(zines["year"])

  #Display metadata
  print(f"Title: {title}")
  print(f"Author: {author}")
  print(f"Year: {zines['year']}")
  print(f"Genre: {zines['genre']}")
  print(f"About: {zines['about']}")
  print()

  line = f"{title} by {author}."
  processed_zines.append(line)

print("Available zines in IU's catalogue:")
for line in processed_zines:
  print("-",line)

print()


#6) VIEW ZINES
with open("ZIU record.txt", "w") as file:
  for line in processed_zines:
    file.write(line + "\n")

#csv
with open("ziu_catalogue.csv", "w", newline="", encoding="utf-8") as file:
  fieldnames = ["title", "author", "year", "genre", "about", "pdfs"]

  writer = csv.DictWriter(file, fieldnames=fieldnames)

  writer.writeheader()

  for zines in ziu_catalogue.values():
    writer.writerow(zines)


#7) OPEN A ZINE
zine_choice = input("Enter the title of the zine you want to open: ")

for zines in ziu_catalogue.values():
  if zine_choice.lower() == zines["title"].lower():
    print(zines["pdfs"])
    print(os.path.exists(zines["pdfs"]))

    pdf_path = os.path.abspath(zines["pdfs"])
    print(pdf_path)

    print(f"Opening {zines['title']}...")
    webbrowser.open("file:///" + pdf_path.replace("\\", "/"))
    break
else:
  print("Zine not found.")
