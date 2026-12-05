from aoc import Aoc
from typing import List
from enum import Enum
from utilities import dirange
import itertools
import math
import re
import sys

# Day 5
# https://adventofcode.com/2026

class Kind(Enum):
   NONE = 0
   SET = 1
   MULT = 2
   DIV = 3
   BKSP = 4
   OCT = 5
   REPL = 6


class Instruct():
   def __init__(self, part: str) -> None:
      self.kind = Kind.NONE
      self.num = 0
      self.num2 = 0

      rx = re.compile("^\[(?P<num>[0-9]+)\]$")
      match = rx.search(part)
      if match:
         self.num = int(match["num"])
         self.kind = Kind.SET
         return

      rx = re.compile("^\[\*(?P<num>[0-9]+)\]$")
      match = rx.search(part)
      if match:
         self.num = int(match["num"])
         self.kind = Kind.MULT
         return

      rx = re.compile("^\[/(?P<num>[0-9]+)\]$")
      match = rx.search(part)
      if match:
         self.num = int(match["num"])
         self.kind = Kind.DIV
         return

      rx = re.compile("^\[(?P<num>[0-9]+)->(?P<num2>[0-9]+)\]$")
      match = rx.search(part)
      if match:
         self.snum = match["num"]
         self.snum2 = match["num2"]
         self.num = int(match["num"])
         self.num2 = int(match["num2"])
         self.kind = Kind.REPL
         return

      if part == "[oct]":
         self.kind = Kind.OCT
         return

      if part == "[bksp]":
         self.kind = Kind.BKSP
         return

   def execute(self, value: int) -> int:
      v = self._execute(value)
      if v <= 9999:
         return v
      return value

   def _execute(self, value: int) -> int:
      if self.kind == Kind.SET:
         return value * 10 + self.num
      if self.kind == Kind.DIV:
         return value // self.num
      if self.kind == Kind.MULT:
         return value * self.num
      if self.kind == Kind.OCT:
         return int(oct(value)[2:])
      if self.kind == Kind.REPL:
         return int(str(value).replace(self.snum, self.snum2))
      if self.kind == Kind.BKSP:
         return value // 10
      
   def __repr__(self) -> str:
      return str(self)

   def __str__(self) -> str:
      if self.kind == Kind.SET:
         return f"[{self.num}]"
      if self.kind == Kind.MULT:
         return f"[*{self.num}]"
      if self.kind == Kind.DIV:
         return f"[/{self.num}]"
      if self.kind == Kind.BKSP:
         return f"[bksp]"
      if self.kind == Kind.OCT:
         return f"[oct]"
      if self.kind == Kind.REPL:
         return f"[{self.num}->{self.num2}]"
      return "NONE"


class Day5Solution(Aoc):

   def Run(self):
      self.StartDay(5, "Rhythmic Factory")
      self.ReadInput()
      self.PartA()
      self.PartB()

   def Test(self):
      self.StartDay(5)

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
      [9] [*9] [/2] [1->9] [oct] [bksp]
      """
      self.inputdata = [line.strip() for line in testdata.strip().split("\n")]
      return 4268

   def TestDataB(self):
      self.inputdata.clear()
      self.TestDataA()
      return 35332647

   def ParseInput(self):
      data = []
      for line in self.inputdata:
         data.append(line)

      return data

   def Execute(self, instructions: List[Instruct]) -> int:
      value = 0
      for i in instructions:
         value = i.execute(value)

      return value

   def PartA(self):
      self.StartPartA()

      data = self.ParseInput()
      instructions = [Instruct(part) for part in data[0].split(" ")]

      answers = set()
      for ii in itertools.permutations(instructions * 3, 3):
         a = self.Execute(ii)         
         answers.add(a)

      answer = sum(list(answers))
      self.ShowAnswer(answer)

   def PartB(self):
      self.StartPartB()

      data = self.ParseInput()
      instructions = [Instruct(part) for part in data[0].split(" ")]

      answers = set()
      for i in instructions:
         answers.add(i.execute(0))

      while True:
         oldcount = len(answers)
         newanswers = set()
         for value in answers:
            for i in instructions:
               newanswers.add(i.execute(value))
         answers = answers.union(newanswers)
         if oldcount == len(answers):
            break

      answer = sum(list(answers))
      self.ShowAnswer(answer)


if __name__ == "__main__":
   solution = Day5Solution()
   if len(sys.argv) >= 2 and sys.argv[1] == "test":
      solution.Test()
   else:
      solution.Run()

# Template Version 1.5

