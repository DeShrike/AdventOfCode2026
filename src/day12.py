from aoc import Aoc
import itertools
import math
import re
import sys

# Day 12
# https://adventofcode.com/2026

class Room():
   def __init__(self, name: str, rec, mun) -> None:
      self.name = name
      self.recursive = rec
      self.mundane = mun


class Day12Solution(Aoc):

   def Run(self):
      self.StartDay(12, "Unfathomable Workshop")
      self.ReadInput()
      self.PartA()

   def Test(self):
      self.StartDay(12)

      goal = self.TestDataA()
      self.PartA()
      self.Assert(self.GetAnswerA(), goal)

   def TestDataA(self):
      self.inputdata.clear()
      testdata = \
      """
      Room "T":

      92tt9
      2929t
      TTt2T
      ttt29
      99t9t

      ##.##
      ##..#
      ..#..
      #...#
      ##.##


      Room "t":

      t9tt9
      9t2tt
      t9t9t
      tt22t
      9tt29

      ##.##
      ##..#
      ..#..
      #..##
      ##.##


      Room "9":

      92229
      ttt9t
      t2ttt
      t9t29
      9tt9t

      ##.##
      ###.#
      ..#..
      #.###
      ##.##


      Room "2":

      92299
      222t2
      222t2
      9t222
      29229

      ##.##
      #..##
      ..#..
      ##..#
      ##.##

      """
      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return 19472200

   def ParseInput(self):
      # rx = re.compile("^(?P<from>[A-Z0-9]{3}) = \((?P<left>[A-Z0-9]{3}), (?P<right>[A-Z0-9]{3})\)$")
      # match = rx.search(line)
      # pos = match["from"]

      rooms = {}
      name = None
      recursive = []
      mundane = []
      inmundane = False
      inrecursive = False
      for line in self.inputdata:
         if line == "":
            if inmundane:
               r = Room(name, recursive, mundane)
               rooms[name] = r
               name = None
               recursive = []
               mundane = []
               inmundane = False
               inrecursive = False
            elif inrecursive and len(recursive) > 0:
               inmundane = True
            else:
               inrecursive = True
         elif line[0:4] == "Room":
            name = line[6]
         else:
            if inmundane:
               mundane.append(line)
            elif inrecursive:
               recursive.append(line)
            else:
               print("Bad")

      if name is not None:
         r = Room(name, recursive, mundane)
         rooms[name] = r
         
      return rooms


   def PartA(self):
      self.StartPartA()

      rooms = self.ParseInput()
      answer = None
      for name, room in rooms.items():
         print(f"Room {room.name} - Recursive: {len(room.recursive)} - Mundane: {len(room.mundane)}")
      # Add solution here

      self.ShowAnswer(answer)


if __name__ == "__main__":
   solution = Day12Solution()
   if len(sys.argv) >= 2 and sys.argv[1] == "test":
      solution.Test()
   else:
      solution.Run()

# Template Version 1.5

