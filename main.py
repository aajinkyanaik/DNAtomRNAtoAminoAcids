import sys
from itertools import product
from colorama import init, Fore
from time import sleep
#The goal of this piece of code is to help transcript and translate DNA to mRNA to AA.
init(autoreset=True)
print("This is made by Aajinkya Naik. Project started on 5/4/2022. \nThank you.\n\n\n")
###FUNCTIONS:
ListStr = lambda list: ''.join(list)
##codon code:
def Codon():
  global codon
  a = 0
  List_codon = []
  while a <= len(codon)/3:
    if a == len(codon)/3:
      break
    List_codon.append(codon[a*3:(a+1)*3])
    a += 1
  return List_codon
def DNA_Check(): #checks and makes sure that the DNA sequence is valid
  global codon
  if codon.lower() == 'exit':
    exit()
  if codon.lower() == '':
    print("The DNA sequence can't be nothing!",file=sys.stderr)
    codon = input(Fore.RESET+"Enter DNA sequence. Type 'exit' to exit\n"+Fore.BLUE).upper()
    DNA_Check()
  a = 0
  while a != len(codon):
    if a == len(codon)-1:
      print("The DNA sequence doesn't seem to have a start. (Must have 'TAC', which is the start protein)",file=sys.stderr)
      codon = input(Fore.RESET+"Enter DNA sequence. Type 'exit' to exit\n"+Fore.BLUE).upper()
      DNA_Check()
      break
    if codon.lower()[a:a+3] != 'tac':
      a=a+1
    elif codon.lower()[a:a+3] == 'tac':
      codon = codon.lower()[a:]
      break
  if set(codon.casefold()) - set("ATGC".casefold()):
    print("The DNA sequence can only contain the letters, 'A T G C'.",file=sys.stderr)
    codon = input(Fore.RESET+"Enter DNA sequence. Type 'exit' to exit\n"+Fore.BLUE).upper()
    DNA_Check()
  elif len(codon)%3 != 0:
    print(f"'{Codon()}' can't be split into codon(s).",file=sys.stderr)
    codon = input(Fore.RESET+"Enter DNA sequence. Type 'exit' to exit\n"+Fore.BLUE).upper()
    DNA_Check()
###END OF FUNCTIONS
while True: #infinite loop allows it to repeat after each sequence.
  codon = input("Enter DNA sequence. (You may also type 'exit' to exit).\n\nNote: The DNA must have 'TAC', which is the start protein. Everything before 'TAC' will be ignored.\n"+Fore.BLUE).upper()
  DNA_Check()
  List_codon = Codon()
  sleep(1.5)
  print(Fore.RESET+"\n\nThese are the codon(s) for the DNA:\n"+Fore.BLUE+f"{List_codon}")
  ##mRNA code:
  """
DNA to mRNA:
A turns into U
T turns into A
G turns into C
C turns into G
"""
  List_mRNA = []
  DNA = tuple("ATGC")
  RNA = tuple("UACG")
  for a in range(len(List_codon)):
    for b in range(len(List_codon[a])):
      List_letter = List_codon[a][b]
      c = 0
      while True:
        if List_letter.upper() == DNA[c]:
          List_letter = RNA[c]
          List_mRNA.append(List_letter)
          break
        c=c+1
  mRNA = ListStr(List_mRNA)
  codon = mRNA
  Codon_mRNA = Codon()
  sleep(.5)
  print(f"\n\nmRNA:\n"+Fore.BLUE+f"{mRNA}"+Fore.RESET)
  sleep(.5)
  print("\nCodon(s) for mRNA:\n"+Fore.BLUE+f"{Codon_mRNA}\n\n")
  ##AA code:
  Possible_Codons = ""
  for i in product('GUAC',repeat=3):
    Possible_Codons=Possible_Codons+ListStr(list(i))
  codon = Possible_Codons
  Possible_Codons = tuple(sorted(Codon()))
  Possible_AA = tuple(['LYS', 'ASN', 'LYS', 'ASN', 'THR', 'THR', 'THR', 'THR', 'ARG', 'SER', 'ARG', 'SER', 'LLE', 'LLE', 'MET', 'LLE', 'GLN', 'HIS', 'GLN', 'HIS', 'PRO', 'PRO', 'PRO', 'PRO', 'ARG', 'ARG', 'ARG', 'ARG', 'LEU', 'LEU', 'LEU', 'LEU', 'GLU', 'ASP', 'GLU', 'ASP', 'ALA', 'ALA', 'ALA', 'ALA', 'GLY', 'GLY', 'GLY', 'GLY', 'VAL', 'VAL', 'VAL', 'VAL', 'STP', 'TYR', 'STP', 'TYR', 'SER', 'SER', 'CYS', 'SER', 'STP', 'CYS', 'TRP', 'CYS', 'LEU', 'PHE', 'LEU', 'PHE']) #STP is stop
  indexes = { v:i for i,v in enumerate(Possible_Codons) }
  Codon_Numbers = []
  for value in filter(indexes.get,Codon_mRNA):
    Codon_Numbers.append(indexes[value])
  a = 0
  AA = []
  while True:
    if a >= len(Codon_Numbers):
      break
    AA.append(Possible_AA[Codon_Numbers[a]])
    a=a+1
  List_AA = AA
  codon = ListStr(List_AA)
  AA_3Code = Codon()
  a = 0
  while True:
    if a == len(List_AA):
      break
    if List_AA[a] == "ALA":
      List_AA[a] = 'Alanine\n'
    elif List_AA[a] == "ARG":
      List_AA[a] = 'Arginine\n'
    elif List_AA[a] == "ASN":
      List_AA[a] = 'Asparagine\n'
    elif List_AA[a] == "ASP":
      List_AA[a] = 'Aspartic Acid\n'
    elif List_AA[a] == "CYS":
      List_AA[a] = 'Cysteine\n'
    elif List_AA[a] == "GLN":
      List_AA[a] = 'Glutamine\n'
    elif List_AA[a] == "GLU":
      List_AA[a] = 'Glutamic Acid\n'
    elif List_AA[a] == "GLY":
      List_AA[a] = 'Glycine\n'
    elif List_AA[a] == "HIS":
      List_AA[a] = 'Histidine\n'
    elif List_AA[a] == "LLE":
      List_AA[a] = 'Isoleucine\n'
    elif List_AA[a] == "LEU":
      List_AA[a] = 'Leucine\n'
    elif List_AA[a] == "LYS":
      List_AA[a] = 'Lysine\n'
    elif List_AA[a] == "MET":
      List_AA[a] = 'Methionine\n'
    elif List_AA[a] == "PHE":
      List_AA[a] = 'Phenylalanine\n'
    elif List_AA[a] == "PRO":
      List_AA[a] = 'Proline\n'
    elif List_AA[a] == "SER":
      List_AA[a] = 'Serine\n'
    elif List_AA[a] == "THR":
      List_AA[a] = 'Threonine\n'
    elif List_AA[a] == "TRP":
      List_AA[a] = 'Tryptophan\n'
    elif List_AA[a] == "TYR":
      List_AA[a] = 'Tyrosine\n'
    elif List_AA[a] == "VAL":
      List_AA[a] = 'Valine\n'
    elif List_AA[a] == "STP":
      List_AA[a] = 'Stop\n'
    a=a+1
  AA = ListStr(List_AA)
  sleep(.5)
  print("The Amino Acids (in order of occurence):\n"+Fore.BLUE+f"{AA}"+Fore.RESET)
  sleep(.5)
  print("\nThree letter code for each Amino Acids:\n"+Fore.BLUE+f"{AA_3Code}"+Fore.RESET+"\n\nNOTE: STP in the three letter code is 'stop'\n\n")