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

      testdata = \
      """
      #.###
      .##.#
      ##.##
      .#.#.
      .##.#
      """

      testdatax = \
      """
      ....................
      ....................
      ....................
      ..............#.....
      ..........#.........
      ....................
      ....................
      ...............#....
      ...........#........
      ....................
      ....................
      ....................
      ....................
      ....................
      ....................
      ....................
      ....................
      ....................
      ....................
      ....................
      """

      testdata = \
      """
      ..#....
      ....#..
      .#....#
      ...#...
      #....#.
      ..#....
      ....#..
      """


      testdata = \
      """
      ..#....
      ....#..
      .#....#
      ...#...
      #....#.
      ..#....
      ....#..
      """

      testdata = \
      """
      ...#...
      .......
      .......
      #.....#
      .......
      .......
      ...#...
      """

      testdata = \
      """
      #..#..#
      .......
      .......
      #..#..#
      .......
      .......
      #..#..#
      """

      testdata = \
      """
      #######
      #######
      #######
      #######
      #######
      #######
      #######
      """

      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return 196

   def ParseInput(self):
      data = []
      for line in self.inputdata:
         data.append(line)

      return data

   def isSquareA(self, data, x: int, y: int, s: int) -> bool:
      width = len(data[0])
      height = len(data)
      if x + s >= width:
         return False
      if y + s >= height:
         return False
      if data[y][x + s] != "#":
         return False
      if data[y + s][x + s] != "#":
         return False
      if data[y + s][x] != "#":
         return False
      return True

   def isSquareB(self, data, x: int, y: int, s1: int, s2: int) -> bool:
      width = len(data[0])
      height = len(data)

      ox = x
      oy = y

      x = x + s1
      y = y + s2
      if x >= width or y >= height or x < 0 or y < 0:
         return False
      if data[y][x] != "#":
         return False

      #print(f"{ox}, {oy}   {s1}  {s2}")
      #print(f" -> {x}, {y}   {s1}  {s2}")

      y = y + s1
      x = x - s2
      #print(f"   -> {x}, {y}   {s1}  {s2}")
      if x >= width or y >= height or x < 0 or y < 0:
         #print("C")
         return False
      if data[y][x] != "#":
         #print("D")
         return False
      x = x - s1
      y = y - s2
      if x >= width or y >= height or x < 0 or y < 0:
         #print("E")
         return False
      if data[y][x] != "#":
         #print("F")
         return False

      return True

   def PartA(self):
      self.StartPartA()

      data = self.ParseInput()

      width = len(data[0])
      height = len(data)
      #print(f"{width} x {height}")
      answer = 0

      for y in range(height):
         for x in range(width):
            if data[y][x] == "#":
               for s in range(1, width):
                  if self.isSquareA(data, x, y, s):
                     answer += 1

      self.ShowAnswer(answer)

   def PartB(self):
      self.StartPartB()

      data = self.ParseInput()

      width = len(data[0])
      height = len(data)
      #print(f"{width} x {height}")
      answer = 0

      for y in range(height):
         for x in range(width):
            if data[y][x] == "#":
               for s1 in range(width):
                  for s2 in range(width):
                     if self.isSquareB(data, x, y, s1 + 1, s2):
                        answer += 1

      # Attempt 1: 11362 is too high
      # Attempt 2: 1107 is too low
      # Attempt 3: 1115 is correct

      self.ShowAnswer(answer)


if __name__ == "__main__":
   solution = Day3Solution()
   if len(sys.argv) >= 2 and sys.argv[1] == "test":
      solution.Test()
   else:
      solution.Run()

# Template Version 1.5

