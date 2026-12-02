from aoc import Aoc
import itertools
import math
import re
import sys

# Day 2
# https://adventofcode.com/2026

class Day2Solution(Aoc):

   def Run(self):
      self.StartDay(2, "Fulminating Farmland")
      self.ReadInput()
      self.PartA()
      self.PartB()

   def Test(self):
      self.StartDay(2)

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
      vvvvvv
      """
      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return 35

   def TestDataB(self):
      self.inputdata.clear()
      testdata = \
      """
      roygbvroygbvroygbv
      """
      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return 103

   def ParseInput(self):
      # rx = re.compile("^(?P<from>[A-Z0-9]{3}) = \((?P<left>[A-Z0-9]{3}), (?P<right>[A-Z0-9]{3})\)$")
      # match = rx.search(line)
      # pos = match["from"]

      data = []
      for line in self.inputdata:
         data.append(line)

      return data

   def run(self, program: str, pattern: str) -> int:
      steps = 0
      pos = 0
      for step in program:
         steps += 1
         pos = (pos + 1) % len(pattern)
         while pattern[pos] != step:
            steps += 1
            pos = (pos + 1) % len(pattern)
      return steps

   def PartA(self):
      self.StartPartA()

      data = self.ParseInput()
      program = data[0]
      pattern = "roygbv"
      answer = self.run(program, pattern)

      self.ShowAnswer(answer)

   def PartB(self):
      self.StartPartB()

      data = self.ParseInput()
      program = data[0]
      pattern = "roygbv"

      # Rearrange
      counts = [program.count(c) for c in pattern]
      newprog = ""
      pos = 0
      while sum(counts) > 0:

         for b in range(len(pattern)):
            np = (pos - b) % len(pattern)
            if counts[np] > 0:
               counts[np] -= 1
               newprog += pattern[np]
               pos = np
               break

      print(newprog)

      # Run
      answer = self.run(newprog, pattern)

      self.ShowAnswer(answer)


if __name__ == "__main__":
   solution = Day2Solution()
   if len(sys.argv) >= 2 and sys.argv[1] == "test":
      solution.Test()
   else:
      solution.Run()

# Template Version 1.5

