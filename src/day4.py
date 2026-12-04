from aoc import Aoc
import itertools
import math
import re
import sys

# Day 4
# https://adventofcode.com/2026

class Day4Solution(Aoc):

   def Run(self):
      self.StartDay(4, "Perilous Pier")
      self.ReadInput()
      self.PartA()
      self.PartB()

   def Test(self):
      self.StartDay(4)

      goal = self.TestDataA()
      self.PartA()
      self.Assert(self.GetAnswerA(), goal)

      goal = self.TestDataB()
      self.PartB()
      self.Assert(self.GetAnswerB(), goal)

   def TestDataA(self):
      self.inputdata.clear()
      testdata = \
      """
      rgbrgbrgbr
      ?rv
      o??v???y
      ??bg?v??
      ??b?????
      ???
      """
      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return 16

   def TestDataB(self):
      self.inputdata.clear()
      testdata = \
      """
      rro??
      ?g
      ?g???
      ??r?????
      ??g?
      ??
      yy?v?o
      ???v
      b?g??
      ?y??v?or
      ????r?o
      ??
      ?????
      ?r??v?r
      """
      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return 16

   def ParseInput(self):
      data = []
      for line in self.inputdata:
         data.append(line)

      return data

   def DoesMatch(self, barcode: str, instructions: str) -> bool:
      pi = 0
      #print(f" DoesMathc ? {barcode}  {instructions} ")
      for ch in barcode:
         if ch == "?" or ch == instructions[pi]:
            pi = (pi + 1) % len(instructions)
         else:
            return False
      return True

   def print(self, code: str) -> int:
      colors = "roygbv" + code.replace("?", "") 
      for l in range(8):
         for p in itertools.permutations(colors, l + 1):
            if self.DoesMatch(code, "".join(p)):
               return l + 1
      print(code)
      return 100

   def PartA(self):
      self.StartPartA()

      data = self.ParseInput()
      answer = 0

      for line in data:
         count = self.print(line)
         #print(f"{line} -> {count}")
         if count == 100:
            print("too short")
            aa = input()
         answer += count

      # Attempt 1: 7936 = Correct

      self.ShowAnswer(answer)

   def CheckLength(self, barcode: str, l: int) -> bool:
      r = barcode[0:l]
      r = r.replace("?", ".")
      while len(barcode) % l != 0:
         barcode += "?"

      pos = 0
      b = list(barcode)
      for i in range(len(b)):
         if b[i] == "?" and r[pos] != ".":
            b[i] = r[pos]
         pos = (pos + 1) % len(r)
      bbarcode = "".join(b)

      reg = f"^({r})*$"
      #print(l, reg)
      #print(bbarcode)
      #aaa = input()
      rx = re.compile(reg)
      match = rx.match(bbarcode)
      if match:
         return True 
      return False

   def PartB(self):
      self.StartPartB()

      data = self.ParseInput()
      answer = None

      barcode = "".join(data)
      for l in range(3, len(barcode)):
         if self.CheckLength(barcode, l):
            answer = l
            break

      self.ShowAnswer(answer)


if __name__ == "__main__":
   solution = Day4Solution()
   if len(sys.argv) >= 2 and sys.argv[1] == "test":
      solution.Test()
   else:
      solution.Run()

# Template Version 1.5

