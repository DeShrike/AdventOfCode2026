from aoc import Aoc
import itertools
import math
import re
import sys

# Day 8
# https://adventofcode.com/2026

class Day8Solution(Aoc):

   def Run(self):
      self.StartDay(8, "Word Pass")
      self.ReadInput()
      self.PartA()
      self.PartB()

   def Test(self):
      self.StartDay(8)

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
      Seed: abcde
      Password start: 60
      Password length: 8
      """
      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return "dceacbed"

   def TestDataB(self):
      self.inputdata.clear()
      # self.TestDataA()    # If test data is same as test data for part A
      testdata = \
      """
      1000
      2000
      3000
      """
      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return None

   def ParseInput(self):
      # rx = re.compile("^(?P<from>[A-Z0-9]{3}) = \((?P<left>[A-Z0-9]{3}), (?P<right>[A-Z0-9]{3})\)$")
      # match = rx.search(line)
      # pos = match["from"]

      data = []
      for line in self.inputdata:
         data.append(line)

      return data

   def Parse(self, data):
      rx = re.compile("^Seed: (?P<seed>[a-z]*)$")
      match = rx.search(data[0])
      seed = match["seed"]
      rx = re.compile("^Password start: (?P<start>[0-9]*)$")
      match = rx.search(data[1])
      start = int(match["start"])
      rx = re.compile("^Password length: (?P<length>[0-9]*)$")
      match = rx.search(data[2])
      length = int(match["length"])
      return seed, start, length

   def PartA(self):
      self.StartPartA()

      data = self.ParseInput()
      seed, start, length = self.Parse(data)
      print(seed, start, length)
      answer = None

      step = 0
      while len(seed) < start + length:
         step += 1
         part = "".join(list(reversed(seed[step - 1:step - 1 + step])))
         #print(part)
         seed += part
         #print(f"Step {step}\n{seed}")
         #a = input()

      answer = seed[start - 1:start + length - 1]
      self.ShowAnswer(answer)

   def PartB(self):
      self.StartPartB()

      data = self.ParseInput()
      answer = None

      # Add solution here

      self.ShowAnswer(answer)


if __name__ == "__main__":
   solution = Day8Solution()
   if len(sys.argv) >= 2 and sys.argv[1] == "test":
      solution.Test()
   else:
      solution.Run()

# Template Version 1.5

