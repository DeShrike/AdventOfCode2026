from aoc import Aoc
from typing import List
import itertools
import math
import re
import sys

# Day 7
# https://adventofcode.com/2026

class Location():
   def __init__(self, line: str) -> None:
      self.name = None
      self.other = None
      self.left = None
      self.right = None
      self.x = None
      self.y = None
      self.dx = None
      self.dy = None
      rx = re.compile("^(?P<name>[A-Z]*) is at (?P<xx>[0-9]*),(?P<yy>[0-9]*)$")
      match = rx.search(line)
      if match:
         self.name = match["name"]
         self.x = int(match["xx"])
         self.y = int(match["yy"])
         return

      rx = re.compile("^(?P<name>[A-Z]*) is (?P<xx>[\+\-0-9]*),(?P<yy>[\+\-0-9]*) from (?P<other>[A-Z]*)$")
      match = rx.search(line)
      if match:
         self.name = match["name"]
         self.dx = int(match["xx"])
         self.dy = int(match["yy"])
         self.other = match["other"]
         return

      rx = re.compile("^(?P<name>[A-Z]*) is between (?P<left>[A-Z]*) and (?P<right>[A-Z]*)$")
      match = rx.search(line)
      if match:
         self.name = match["name"]
         self.left = match["left"]
         self.right = match["right"]
         return

   def __str__(self) -> str:
      if self.other is not None:
         return f"{self.name} = ({self.x}, {self.y}) | {self.dx}, {self.dy} from {self.other}"

      if self.left is not None:
         return f"{self.name} = ({self.x}, {self.y}) | between {self.left} and {self.right}"

      return f"{self.name} = ({self.x}, {self.y})"


class Day7Solution(Aoc):

   def Run(self):
      self.StartDay(7, "AOC")
      self.ReadInput()
      self.PartA()
      self.PartB()

   def Test(self):
      self.StartDay(7)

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
      A is at 10606,13707
      B is +17,-161 from A
      C is -91,+60 from D
      E is at 10379,13888
      G is +0,-0 from H
      SHOVEL is between F and C
      F is at 9960,13817
      D is between E and B
      """
      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return "10185,13797"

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
      data = []
      for line in self.inputdata:
         data.append(line)

      return data

   def Find(self, locations: List[Location], name: str) -> Location:
      for l in locations:
         if l.name == name:
            return l
      return None

   def FindS(self, locations: List[Location], name: str) -> Location:
      for l in locations:
         if l.name == name and l.x is not None:
            return l
      return None

   def Solve(self, locations: List[Location]) -> None:

      def solve1():
         for l in locations:
            if l.x is not None:
               continue
            if l.other is not None:
               other = self.Find(locations, l.other)
               if other is None:
                  #print(l)
                  l.x = 0
                  l.y = 0
                  continue
               if other.x is not None:
                  # solving
                  #print(f"A Solving {l.name}")
                  #print(other)
                  l.x = other.x + l.dx
                  l.y = other.y + l.dy
                  return
            elif l.left is not None:
               left = self.Find(locations, l.left)
               right = self.Find(locations, l.right)
               if left is None or right is None:
                  l.x = 0
                  l.y = 0
                  continue
               if left.x is not None and right.x is not None:
                  # solving
                  #print(f"B Solving {l.name}")

                  x1, x2 = left.x, right.x
                  if x1 > x2:
                     x1, x2 = x2, x1
                  l.x = x1 + (x2 - x1) // 2

                  y1, y2 = left.y, right.y
                  if y1 > y2:
                     y1, y2 = y2, y1
                  l.y = y1 + (y2 - y1) // 2

                  return

      while any(l.x is None for l in locations):
         todo = [l for l in locations if l.x is None]
         #print(len(todo), todo[0].name)
         solve1()
         if len(todo) == 522:
            break

   def PartA(self):
      self.StartPartA()

      data = self.ParseInput()

      locations = [Location(line) for line in data]
      self.Solve(locations)
   
      l = self.Find(locations, "SHOVEL")
      answer = f"{l.x},{l.y}"

      self.ShowAnswer(answer)

   def PartB(self):
      self.StartPartB()

      data = self.ParseInput()
      answer = None

      #locations = [Location(line) for line in data]

      """
      locations = []
      for line in data:
         l = Location(line)
         ll = self.Find(locations, l.name)
         if ll is not None:
            if l.x is not None:
               ll.x = l.x
               ll.y = l.y
            elif ll.x is not None:
               l.x = ll.x
               l.y = ll.y
            print(f"Dubbel: {ll.name}")
            print(l)
            print(ll)
            print(" ")
         locations.append(l)
      aa = input()
      """


      print(f"Count {len(locations)}")
      nieuwe = []
      for l in locations:
         if l.other is None:
            continue
         o = self.Find(locations, l.other)
         if o is None:
            #print(f"need {l.other}")
            oo = Location("")
            oo.dx = -l.dx
            oo.dy = -l.dy
            oo.name = l.other
            oo.other = l.name
            nieuwe.append(oo)
            #print(l)
            #print(oo)
            #aa = input()

      print(f"Created {len(nieuwe)} new ones")
      locations += nieuwe
      print(f"Count {len(locations)}")
      aa = input()


      self.Solve(locations)




      def show(name: str) -> None:
         for l in locations:
            if l.name == name:
               print(l)

      print("---------------")
      show("GN")
      show("GRM")
      show("CGCSW")
      show("RBRW")
      show("RBRC")
      show("HRH")
      show("VGFVJ")
      show("DFKC")


   
      l = self.Find(locations, "X")
      print(l)
      answer = f"{l.x},{l.y}"



      self.ShowAnswer(answer)


if __name__ == "__main__":
   solution = Day7Solution()
   if len(sys.argv) >= 2 and sys.argv[1] == "test":
      solution.Test()
   else:
      solution.Run()

# Template Version 1.5




"""
GN is between GRM and CGCSW
GN is between RBRW and GRM

RBRC is +235,-153 from VGFVJ
HRH is +235,-153 from VGFVJ
"""
