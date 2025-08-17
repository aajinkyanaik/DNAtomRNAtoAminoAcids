import sys
from itertools import product
from colorama import init
import colorama
from time import sleep
#The goal of this piece of code is to help transcript and translate DNA to mRNA to AA.

init(autoreset=True)
print("This is made by Aajinkya Naik. Project started on 5/4/2022. Code moved to Github 8/4/2025 and converted global variables to OOP. I might add more features to this in the future, this was really fun to make 4 years ago!\nThank you.\n\n\n")

class helper:
  @staticmethod
  def ListtoStr(list):
    return ''.join(list)
  
  ThreeLettersToFull = {"ALA":'Alanine\n',
  "ARG":'Arginine\n',
  "ASN":'Asparagine\n',
  "ASP":'Aspartic Acid\n',
  "CYS":'Cysteine\n',
  "GLN":'Glutamine\n',
  "GLU":'Glutamic Acid\n',
  "GLY":'Glycine\n',
  "HIS":'Histidine\n',
  "LLE":'Isoleucine\n',
  "LEU":'Leucine\n',
  "LYS":'Lysine\n',
  "MET":'Methionine\n',
  "PHE":'Phenylalanine\n',
  "PRO":'Proline\n',
  "SER":'Serine\n',
  "THR":'Threonine\n',
  "TRP":'Tryptophan\n',
  "TYR":'Tyrosine\n',
  "VAL":'Valine\n',
  "STP":'Stop\n'}

class DNAtoAA:
  def __init__(self):
    self.codon = input("Enter DNA sequence. (You may also type 'exit' to exit).\n\nNote: The DNA must have 'TAC', which is the start protein. Everything before 'TAC' will be ignored.\n"+colorama.Fore.BLUE).upper()

  def _condonSetter(self):
    self.codon = input(colorama.Fore.RESET+"Enter DNA sequence. Type 'exit' to exit\n"+colorama.Fore.BLUE).upper()

  def DNA_Check(self):
    """checks and makes sure that the DNA sequence is valid"""
    if self.codon.lower() == 'exit':
      exit()
    if self.codon.lower() == '':
      print("The DNA sequence can't be nothing!", file=sys.stderr)
      self._condonSetter()
      self.DNA_Check()
    a = 0
    while a != len(self.codon):
      if a == len(self.codon)-1:
        print("The DNA sequence doesn't seem to have a start. (Must have 'TAC', which is the start protein)", file=sys.stderr)
        self._condonSetter()
        self.DNA_Check()
        break
      if self.codon.lower()[a:a+3] != 'tac':
        a=a+1
      elif self.codon.lower()[a:a+3] == 'tac':
        self.codon = self.codon.lower()[a:]
        break
    if set(self.codon.casefold()) - set("ATGC".casefold()):
      print("The DNA sequence can only contain the letters, 'A T G C'.",file=sys.stderr)
      self._condonSetter()
      self.DNA_Check()
    elif len(self.codon)%3 != 0:
      print(f"'{self.CodonSplitter()}' can't be split into codon(s).",file=sys.stderr)
      self._condonSetter()
      self.DNA_Check()
  
  def CodonSplitter(self, codon:str|None=None):
    """splits sequence into codon(s)"""
    if codon is None:
      codon = self.codon
    a = 0
    self.List_codon = []
    while a <= len(self.codon)/3:
      if a == len(self.codon)/3:
        break
      self.List_codon.append(self.codon[a*3:(a+1)*3])
      a += 1
    return self.List_codon


if __name__ == "__main__":
  DNAtomRAAinstance = DNAtoAA()
  while True: #infinite loop allows it to repeat after each sequence.  
    DNAtomRAAinstance.DNA_Check()
    List_codon = DNAtomRAAinstance.CodonSplitter()
    sleep(1.5)
    print(colorama.Fore.RESET+"\n\nThese are the codon(s) for the DNA:\n"+colorama.Fore.BLUE+f"{List_codon}")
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
      for b in range(3):
        List_letter = List_codon[a][b]
        c = 0
        while True:
          if List_letter.upper() == DNA[c]:
            List_letter = RNA[c]
            List_mRNA.append(List_letter)
            break
          c=c+1
    mRNA = helper.ListtoStr(List_mRNA)
    Codon_mRNA = DNAtomRAAinstance.CodonSplitter(mRNA)
    sleep(.5)
    print(f"\n\nmRNA:\n"+colorama.Fore.BLUE+f"{mRNA}"+colorama.Fore.RESET)
    sleep(.5)
    print("\nCodon(s) for mRNA:\n"+colorama.Fore.BLUE+f"{Codon_mRNA}\n\n")
    ##AA code:
    Possible_Codons = ""
    for i in product('GUAC',repeat=3):
      Possible_Codons=Possible_Codons+helper.ListtoStr(list(i))
    Possible_Codons = tuple(sorted(DNAtomRAAinstance.CodonSplitter(Possible_Codons)))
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
    AA_3Code = DNAtomRAAinstance.CodonSplitter(helper.ListtoStr(List_AA))
    a = 0
    while True:
      if a == len(List_AA):
        break
      List_AA[a] = helper.ThreeLettersToFull.get(List_AA[a])
      a=a+1
    AA = helper.ListtoStr(List_AA)
    sleep(.5)
    print("The Amino Acids (in order of occurence):\n"+colorama.Fore.BLUE+f"{AA}"+colorama.Fore.RESET)
    sleep(.5)
    print("\nThree letter code for each Amino Acids:\n"+colorama.Fore.BLUE+f"{AA_3Code}"+colorama.Fore.RESET+"\n\nNOTE: STP in the three letter code is 'stop'\n\n")
    DNAtomRAAinstance._condonSetter()