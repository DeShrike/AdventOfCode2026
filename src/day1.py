from aoc import Aoc
import itertools
import math
import re
import sys

# Day 1
# https://adventofcode.com/2026

class Day1Solution(Aoc):

   def Run(self):
      self.StartDay(1, "Dusty Shed")
      self.ReadInput()
      self.PartA()
      self.PartB()

   def Test(self):
      self.StartDay(1)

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
      57
      57
      55
      57
      76
      78
      57
      45
      43
      78
      43
      76
      43
      78
      57
      45
      57
      76
      43
      43
      76
      """
      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return 186276

   def TestDataB(self):
      self.inputdata.clear()
      self.TestDataA()    # If test data is same as test data for part A
      return 193050

   def ParseInput(self):
      data = []
      for line in self.inputdata:
         data.append(line)

      return data

   def PartA(self):
      self.StartPartA()

      data = self.ParseInput()
      numbers = [int(line) for line in data]
      unique = { x: len(list(n for n in numbers if n == x)) for x in numbers }
      l = list(unique.items())
      s = sorted(l, key=lambda x:x[1], reverse=True)
      answer = s[0][0] * s[1][0] * s[2][0]

      self.ShowAnswer(answer)

   def PartB(self):
      self.StartPartB()

      data = self.ParseInput()
      numbers = [int(line) for line in data]
      unique = { x: len(list(n for n in numbers if n == x)) for x in numbers }
      l = list(unique.items())
      s = sorted(l, key=lambda x:x[1], reverse=False)
      answer = s[0][0] * s[1][0] * s[2][0]

      self.ShowAnswer(answer)


if __name__ == "__main__":
   solution = Day1Solution()
   if len(sys.argv) >= 2 and sys.argv[1] == "test":
      solution.Test()
   else:
      solution.Run()

# Template Version 1.5

