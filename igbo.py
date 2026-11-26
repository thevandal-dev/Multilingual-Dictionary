#project:Multilingual-dictionary
# Contributor: Divine wisdom celestine
# Matric number:BHU/26/04/09/0029
# Language:Igbo
igbo_dictionary={"good morning": "ụtụtụ ọma","thank you":"Daalu", "water":"Mmri","food":"Nri","house":"ụlọ","child":"Nwa","book":"akwụkwọ","come":"Bia","go":"Gaa","welcome":"Nnọọ"}
print("Welcome to the english-igbo dictionary")
word=input("enter an english word:")
if word=="good morning":
 print("igbo translation: ụtụtụ ọma")
elif word=="thank you":
  print("igbo translation: Daalu")
elif word=="water":
  print("igbo translation: Mmri")
elif word=="food":
  print("igbo translation: Nri")
elif word=="house":
  print("igbo translation: ụlọ")
elif word=="child":
  print("igbo translation: nwa")
elif word=="book":
  print("igbo translation: akwụkwọ")
elif word=="come":
  print("igbo translation: Bia")
elif word=="go":
  print("igbo translation: Gaa")
elif word=="welcome":
  print("igbo translation: Nnọọ")
else:
  print("word not found in dictionary")
