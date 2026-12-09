from aoc import Aoc
import itertools
import math
import re
import sys

# Day 9
# https://adventofcode.com/2026

class Day9Solution(Aoc):

   def Run(self):
      self.StartDay(9, "Peaceful Parlor")
      self.ReadInput()
      self.PartA()
      self.PartB()

   def Test(self):
      self.StartDay(9)

      #goal = self.TestDataA1()
      #goal = self.TestDataA2()
      goal = self.TestDataA3()
      self.PartA()
      self.Assert(self.GetAnswerA(), goal)

      goal = self.TestDataB1()
      #goal = self.TestDataB2()
      self.PartB()
      self.Assert(self.GetAnswerB(), goal)

   def TestDataA1(self):
      self.inputdata.clear()
      testdata = \
      """
      F-7
      |#|
      L-J
      """
      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return 50104

   def TestDataA2(self):
      self.inputdata.clear()
      testdata = \
      """
      ...#..
      ......
      F...F.
      L..7..
      ......
      ...#..
      """
      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return 290521


   def TestDataA3(self):
      self.inputdata.clear()
      testdata = \
      """
      ..........
      .|.F..|...
      ..|....-..
      ...L.F-..J
      L...#...-.
      .....-...|
      ..7#L..|..
      |.........
      ..||..-.-.
      ..........
      """
      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return 1853455

   def TestDataB1(self):
      self.inputdata.clear()
      self.TestDataA2()
      return 662985

   def TestDataB2(self):
      self.inputdata.clear()
      self.TestDataA3()
      return 2663193

   def ParseInput(self):
      data = []
      for line in self.inputdata:
         data.append(line)

      self.Traces = {
         "|": 2,
         "-": 3,
         "F": 5,
         "7": 7,
         "L": 11,
         "J": 13,
         ".": 0,
         "#": 0,
      }

      return data

   def CalcTime(self, grid) -> int:
      printtime = 0
      for y, row in enumerate(grid):
         for x, trace in enumerate(row):
            printtime += self.Traces[trace] * (1 + y + (1000 * x))
      return printtime

   def TrySolve(self, x: int, y: int, grid) -> bool:
      width = len(grid[0])
      height = len(grid)
      if x == 0 and y == 0:
         grid[y][x] = "F"
         return True
      if x == 0 and y == height - 1:
         grid[y][x] = "L"
         return True
      if x == width - 1 and y == 0:
         grid[y][x] = "7"
         return True
      if x == width - 1 and y == height - 1:
         grid[y][x] = "J"
         return True

      toleft = False
      toright = False
      toup = False
      todown = False

      blockedleft = x == 0 or grid[y][x - 1] in "7J#|"
      blockedright = x == width - 1 or grid[y][x + 1] in "FL#|"
      blockedup = y == 0 or grid[y - 1][x] in "LJ#-"
      blockeddown = y == height - 1 or grid[y + 1][x] in "F7#-"

      if x > 0:
         toleft = grid[y][x - 1] in "FL-"

      if y > 0:
         toup = grid[y - 1 ][x] in "F7|"

      if x < width - 1:
         toright = grid[y][x + 1] in "-7J"

      if y < height - 1:
         todown = grid[y + 1][x] in "|LJ"

      if blockedleft and blockedup:
         grid[y][x] = "F"
         #print(f"Placed {grid[y][x]} at {x},{y}")
         return True

      if blockedright and blockedup:
         grid[y][x] = "7"
         #print(f"Placed {grid[y][x]} at {x},{y}")
         return True

      if blockedleft and blockeddown:
         grid[y][x] = "L"
         #print(f"Placed {grid[y][x]} at {x},{y}")
         return True

      if blockedright and blockeddown:
         grid[y][x] = "J"
         #print(f"Placed {grid[y][x]} at {x},{y}")
         return True

      if blockedright and blockedleft:
         grid[y][x] = "|"
         #print(f"Placed {grid[y][x]} at {x},{y}")
         return True

      if blockedup and blockeddown:
         grid[y][x] = "-"
         #print(f"Placed {grid[y][x]} at {x},{y}")
         return True

      if toup and toleft:
         grid[y][x] = "J"
         #print(f"Placed {grid[y][x]} at {x},{y}")
         return True

      if toup and toright:
         grid[y][x] = "L"
         #print(f"Placed {grid[y][x]} at {x},{y}")
         return True

      if todown and toleft:
         grid[y][x] = "7"
         #print(f"Placed {grid[y][x]} at {x},{y}")
         return True

      if todown and toright:
         grid[y][x] = "F"
         #print(f"Placed {grid[y][x]} at {x},{y}")
         return True

      if todown and toup:
         grid[y][x] = "|"
         #print(f"Placed {grid[y][x]} at {x},{y}")
         return True

      if toright and toleft:
         grid[y][x] = "-"
         #print(f"Placed {grid[y][x]} at {x},{y}")
         return True

      return False

   def PartA(self):
      self.StartPartA()

      data = self.ParseInput()
      grid = [list(line) for line in data]

      while True:
         found = False
         for y, row in enumerate(grid):
            for x, trace in enumerate(row):
               if trace == ".":
                  found = found or self.TrySolve(x, y, grid)
                  if found:
                     break
         if not found:
            break         

      #for row in grid:
      #   print("".join(row))

      answer = self.CalcTime(grid)
      self.ShowAnswer(answer)

      # Attempt 1: 3806878124 is too low
      # Attempt 2: 7942478303 is correct !

   def PartB(self):
      self.StartPartB()

      data = self.ParseInput()
      answer = None

      # Add solution here

      self.ShowAnswer(answer)


if __name__ == "__main__":
   solution = Day9Solution()
   if len(sys.argv) >= 2 and sys.argv[1] == "test":
      solution.Test()
   else:
      solution.Run()

# Template Version 1.5

