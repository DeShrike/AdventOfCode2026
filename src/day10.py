from aoc import Aoc
from dijkstra10 import BuildGraph, Dijkstra, BackPedal
import itertools
import math
import re
import sys

# Day 10
# https://adventofcode.com/2026

class Day10Solution(Aoc):

   def Run(self):
      self.StartDay(10, "Icy Expanse")
      self.ReadInput()
      self.PartA()
      self.PartB()

   def Test(self):
      self.StartDay(10)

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
      ###################
      #@#...#@....#@....#
      #.#.#.#.###.#.#####
      #...#.#.#.#.#.#...#
      #.#####.#.#.#.#.#.#
      #....S#...#S#...#S#
      ###################

      #########################
      #@..#.#@....#@..#.#@....#
      #.###.#.#####.#.#.#####.#
      #.....#.#...#.#.#.#.#...#
      #####.#.#.###.###.#.#.###
      #....S#....S#....S#....S#
      #########################

      #########################
      #@..#...#@....#.#@......#
      #.#.#.#.#.#####.#.#.#####
      #.#...#.#.#.....#.#.....#
      #.#######.#.###.#.#####.#
      #...#...#.#...#.#.#...#.#
      #.#.#.###.###.#.#.###.#.#
      #.#....S#.....#S#...#..S#
      #########################
      """
      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return 48384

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

      grids = []
      group = []
      for line in self.inputdata:
         if line == "":
            grids.append(group)
            group = []
         else:
            group.append(line)
      grids.append(group)

      return grids

   def SolveGrid(self, grid) -> int:
      steps = 0
      robots = []
      shelters = []
      for y, row in enumerate(grid):
         for x, cell in enumerate(row):
            if cell == "@":
               robots.append((x, y))
            elif cell == "S":
               shelters.append((x, y))

      for robot, shelter in zip(robots, shelters):
         #print(robot, shelter)
         #print("Building Graph")
         graph, costs, parents = BuildGraph(grid)
         costs[robot] = 0
         #print("Searching")
         result = Dijkstra(robot, shelter, graph, costs, parents)
         #print("BackPedaling")
         path = BackPedal(robot, shelter, result)
         #print(len(path), path)
         steps += (len(path) - 1)
      return steps

   def PartA(self):
      self.StartPartA()

      grids = self.ParseInput()
      #print(f"There are {len(grids)} grids")
      answer = 1
      for grid in grids:
         instruction_count = self.SolveGrid(grid)
         answer *= instruction_count

      self.ShowAnswer(answer)

   def PartB(self):
      self.StartPartB()

      data = self.ParseInput()
      answer = None

      # Add solution here

      self.ShowAnswer(answer)


if __name__ == "__main__":
   solution = Day10Solution()
   if len(sys.argv) >= 2 and sys.argv[1] == "test":
      solution.Test()
   else:
      solution.Run()

# Template Version 1.5

