from aoc import Aoc
import itertools
import math
import re
import sys

# Day 3
# https://adventofcode.com/2026

class Day3Solution(Aoc):

   def Run(self):
      self.StartDay(3, "Foggy Forest")
      self.ReadInput()
      self.PartA()
      self.PartB()

   def Test(self):
      self.StartDay(3)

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
      .##..
      .##.#
      .....
      #.##.
      ..##.
      """

      testdata = \
      """
      #####
      #####
      #####
      #####
      #####
      """

      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return 30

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

   def PartA(self):
      self.StartPartA()

      data = self.ParseInput()

      width = len(data[0])
      height = len(data)
      print(f"{width} x {height}")
      answer = 0

      for y in range(height):
         for x in range(width):
            if data[y][x] == "#":
               for s in range(1, width):
                  if x + s < width and data[y][x + s] == "#":
                     if y + s < height and data[y + s][x + s] == "#" and data[y + s][x] == "#":
                        answer += 1


      self.ShowAnswer(answer)

   def PartB(self):
      self.StartPartB()

      data = self.ParseInput()
      answer = None

      # Add solution here

      self.ShowAnswer(answer)


if __name__ == "__main__":
   solution = Day3Solution()
   if len(sys.argv) >= 2 and sys.argv[1] == "test":
      solution.Test()
   else:
      solution.Run()

# Template Version 1.5

