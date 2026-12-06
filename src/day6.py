from aoc import Aoc
from typing import List, Dict, Tuple
from utilities import dirange
import itertools
import math
import re
import sys

# Day 6
# https://adventofcode.com/2026

class Node():
   def __init__(self, line: str) -> None:
      p = line.split("-")
      e = p[1].split(",")
      self.id = int(p[0])
      self.edgeids = [int(ee) for ee in e]

   def __str__(self) -> str:
      return f"{self.id} -> {self.edgeids}"

class Day6Solution(Aoc):

   def Run(self):
      self.StartDay(6, "Obscured Airfield")
      self.ReadInput()
      self.PartA()

      self.coords = {
         1: (47, 30),
         2: (29, 59),
         3: (56, 35)
      }
      self.find = 2026

      self.PartB()

   def Test(self):
      self.StartDay(6)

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
      7-8
      6-9,8
      1-4,6
      5-7,6,2
      9-2,4
      3-1
      8-3
      """

      testdata = \
      """
      10-34,43
      34-49,44
      49-8,15
      15-33,26
      26-2,11
      11-19,20
      20-7
      43-44,35
      44-1,8
      8-36,33
      33-25,2
      2-39,19
      19-27,7
      7-18
      35-1,9
      1-21,36
      36-31,25
      25-42,39
      39-16,27
      27-41,18
      18-13
      9-45,21
      21-12,31
      31-29,42
      42-17,16
      16-32,41
      41-3,13
      13-28
      45-48,12
      12-24,29
      29-4,17
      17-22,32
      32-38,3
      3-6,28
      28-37
      48-24,30
      24-14,4
      4-46,22
      22-47,38
      38-23,6
      6-5,37
      37-40
      30-14
      14-46
      46-47
      47-23
      23-5
      5-40
      """

      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return 42

   def TestDataB(self):
      self.inputdata.clear()
      self.TestDataA()    # If test data is same as test data for part A

      ox = 5
      oy = 5
      self.coords = {
         1: (1 + ox, 2 + oy),
         2: (4 + ox, 1 + oy),
         3: (5 + ox, 4 + oy)
      }
      self.find = 4

      return f"{2 + ox},{5 + oy}"

   def ParseInput(self):
      data = []
      for line in self.inputdata:
         data.append(line)

      return data

   def BuildGraph(self, data) -> Dict[int,Node]:
      nodes = {}
      for line in data:
         n = Node(line)
         nodes[n.id] = n

      while True:
         added = False
         for id, node in nodes.items():
            for e in node.edgeids:
               if e not in nodes:
                  nodes[e] = Node(f"{e}-{id}")
                  added = True
                  break
               en = nodes[e]
               if id not in en.edgeids:
                  en.edgeids.append(id)
            if added:
               break
         if not added:
            break

      return nodes

   def Search(self, c: Node) -> None:
      path = [c.id]
      seen = []
      edges = c.edgeids[:]

      def search(e1: int, e2: int) -> Node:
         #print(f"Searching for {e1} and {e2}", end="")
         for id, node in self.nodes.items():
            if node.id not in seen and len(node.edgeids) == 4 and \
               e1 in node.edgeids and e2 in node.edgeids:
               seen.append(node.id)
               #print(f"  -> {node.id}")
               return node
         return None

      #print(f"Target Dia : {self.targetdia}")
      while len(path) < self.targetdia:
         e1, e2 = edges
         n = search(e1, e2)
         if n is None:
            print("ERROR !!!!!!!!!!!!!!")
            break
         path.append(n.id)
         edges = n.edgeids[:]
         edges.remove(e1)
         edges.remove(e2)

      self.dests[c.id] = path[:]

   def PartA(self):
      self.StartPartA()

      data = self.ParseInput()
      answer = None
      nodes = self.BuildGraph(data)

      corners = []
      borders = 0
      for id, node in nodes.items():
         if len(node.edgeids) == 2:
            corners.append(node)
         if len(node.edgeids) == 3:
            borders += 1

      #print(f"Corners: {len(corners)}")
      #print(f"Borders: {borders}  {borders / 4}")

      size = int(math.sqrt(len(nodes)))

      self.targetlength = size
      self.targetdia = size // 2 + 1
      self.nodes = nodes
      self.dests = {}

      for corner in corners:
         self.Search(corner)
      
      center = None
      for c, d in self.dests.items():
         if center is None:
            center = set(d)
         else:
            center = set(d).intersection(center)

      answer = list(center)[0]

      self.ShowAnswer(answer)

   def PrintGrid(self, grid) -> None:
      for row in grid:
         for cell in row:
            print(f"{cell:2}", end=" ")
         print("")
      print("")

   def PartB(self):
      self.StartPartB()

      data = self.ParseInput()
      answer = None
      nodes = self.BuildGraph(data)

      corners = []
      borders = []
      for id, node in nodes.items():
         if len(node.edgeids) == 2:
            corners.append(node)
         if len(node.edgeids) == 3:
            borders.append(node)

      size = int(math.sqrt(len(nodes)))
      # print(f"Size: {size}x{size}")
      grid = [[0 for _ in range(size)] for _ in range(size)]
      grid[0][0] = corners[0].id
      grid[0][1] = corners[0].edgeids[0]
      grid[1][0] = corners[0].edgeids[1]
      seen = [grid[0][1]]

      def findborder(ids: List[int]) -> int:
         #print(f"Find : {ids} ", end="")
         for b in borders:
            for i in ids:
               if i in seen:
                  continue
               if i in b.edgeids and len(self.nodes[i].edgeids) == 3:
                  #print(f" -> {b.id}  > {i}")
                  return i
         print("NONE")
         return None

      def findmiddle(id1: int, id2: int) -> int:
         #print(f"Find Middle: {id1}  {id2} ", end="")
         for ii, node in self.nodes.items():
            if node.id in seen:
               continue
            if len(node.edgeids) != 4:
               continue
            if id1 in node.edgeids and id2 in node.edgeids:
               #print(f" -> {node.id}")
               return node.id
         print("NONE M")
         return None

      def findtarget(grid, ox: int, oy: int) -> str:
         for y in range(size):
            for x in range(size):
               if grid[y][x] == self.find:
                  return f"{x - ox},{y - oy}"
         return None

      def findid(grid, id: int) -> Tuple[int,int]:
         for y in range(size):
            for x in range(size):
               if grid[y][x] == id:
                  return (x, y)
         return None

      def isdone(grid) -> bool:
         size = len(grid)
         coords1 = findid(grid, 1)
         ox = coords1[0] - self.coords[1][0]
         oy = coords1[1] - self.coords[1][1]

         for id, coord in self.coords.items():
            #print(id, coord)
            if coord[1] + oy >= size:
               return False, None, None
            if coord[0] + ox >= size:
               return False, None, None
            if grid[coord[1] + oy][coord[0] + ox] != id:
               return False, None, None
         return True, ox, oy

      for x in dirange(2, size - 2):
         n = self.nodes[grid[0][x - 1]]
         b = findborder(n.edgeids)
         grid[0][x] = b
         seen.append(b)

      for y in dirange(2, size - 2):
         n2 = self.nodes[grid[y - 1][0]]
         b = findborder(n2.edgeids)
         grid[y][0] = b
         seen.append(b)

      for y in dirange(1, size - 2):
         for x in dirange(1, size - 2):
            n2 = self.nodes[grid[y - 1][x]]
            n1 = self.nodes[grid[y][x - 1]]
            m = findmiddle(n1.id, n2.id)
            grid[y][x] = m
            seen.append(m)

      # self.PrintGrid(grid)

      ox = 0
      oy = 0
      for _ in range(4):
         grid = list(zip(*grid[::-1]))
         done, ox, oy = isdone(grid)
         if done:
            break

         grid = grid[::-1]
         done, ox, oy = isdone(grid)
         if done:
            break

         grid = [row[::-1] for row in grid]
         done, ox, oy = isdone(grid)
         if done:
            break

      answer = findtarget(grid, ox, oy)

      self.ShowAnswer(answer)


if __name__ == "__main__":
   solution = Day6Solution()
   if len(sys.argv) >= 2 and sys.argv[1] == "test":
      solution.Test()
   else:
      solution.Run()

# Template Version 1.5

