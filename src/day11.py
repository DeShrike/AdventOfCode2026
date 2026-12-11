from aoc import Aoc
import itertools
import math
import re
import sys

# Day 11
# https://adventofcode.com/2026

class Day11Solution(Aoc):

   def Run(self):
      self.StartDay(11, "Sprawling Warehouse")
      self.ReadInput()
      self.PartA()
      self.PartB()

   def Test(self):
      self.StartDay(11)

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
      acc = acc + 48 if acc < 460
      acc = 1538 - acc
      acc = 2109 - acc if acc > 1055
      acc = acc + 513
      acc = acc + -8 if acc > 1554
      acc = 3937 - acc
      acc = 4773 - acc if acc > 2385
      acc = acc + 1 if acc > 2380
      acc = 4765 - acc if acc < 2382
      acc = acc + -1 if acc < 2384
      acc = 4769 - acc if acc < 2385
      acc = acc + -359
      """
      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return 3545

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
      rx1 = re.compile("^acc = acc \+ (?P<num>[\-0-9]*)$")
      rx2 = re.compile("^acc = (?P<num>[\-0-9]*) \- acc$")
      rx3 = re.compile("^acc = acc \+ (?P<num>[\-0-9]*) if acc < (?P<cond>[\-0-9]*)$")
      rx4 = re.compile("^acc = acc \+ (?P<num>[\-0-9]*) if acc > (?P<cond>[\-0-9]*)$")
      rx5 = re.compile("^acc = (?P<num>[\-0-9]*) \- acc if acc < (?P<cond>[\-0-9]*)$")
      rx6 = re.compile("^acc = (?P<num>[\-0-9]*) \- acc if acc > (?P<cond>[\-0-9]*)$")
      # match = rx.search(line)
      # pos = match["from"]

      data = []
      for line in self.inputdata:
         match = rx1.search(line)
         if match:
            data.append(('+', int(match["num"]), None, None))
            continue
         match = rx2.search(line)
         if match:
            data.append(('-', int(match["num"]), None, None))
            continue
         match = rx3.search(line)
         if match:
            data.append(('+', int(match["num"]), int(match["cond"]), '<'))
            continue
         match = rx4.search(line)
         if match:
            data.append(('+', int(match["num"]), int(match["cond"]), '>'))
            continue
         match = rx5.search(line)
         if match:
            data.append(('-', int(match["num"]), int(match["cond"]), '<'))
            continue
         match = rx6.search(line)
         if match:
            data.append(('-', int(match["num"]), int(match["cond"]), '>'))
            continue


      return data

   def Execute(self, value: int, ins) -> int:
      if ins[0] == "+":
         if ins[3] is None:
            return value + ins[1]
         elif ins[3] == ">":
            return value + ins[1] if value > ins[2] else value
         elif ins[3] == "<":
            return value + ins[1] if value < ins[2] else value
      else:
         if ins[3] is None:
            return ins[1] - value
         elif ins[3] == ">":
            return ins[1] - value if value > ins[2] else value
         elif ins[3] == "<":
            return ins[1] - value if value < ins[2] else value

   def PartA(self):
      self.StartPartA()

      data = self.ParseInput()
      answer = 2026
      for i in data:
         print(i)
         answer = self.Execute(answer, i)

      self.ShowAnswer(answer)

   def PartB(self):
      self.StartPartB()

      data = self.ParseInput()
      answer = None

      # Add solution here

      self.ShowAnswer(answer)


if __name__ == "__main__":
   solution = Day11Solution()
   if len(sys.argv) >= 2 and sys.argv[1] == "test":
      solution.Test()
   else:
      solution.Run()

# Template Version 1.5

