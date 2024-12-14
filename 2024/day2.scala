package day2

import scala.io.Source
import scala.util.Using
import scala.math._

def readInput(inputPath: String): List[List[Int]] =
  Using.resource(Source.fromFile(inputPath)) { source =>
    source
      .getLines()
      .map { line => line.split(" ").map(_.toInt).toList }
      .toList
  }

def isReportSafe(report: Seq[Int]): Boolean = {
  val isIncreasing = report.sliding(2).forall { case Seq(a, b) => b - a >= 1 && b - a <= 3 }
  val isDecreasing = report.sliding(2).forall { case Seq(a, b) => a - b >= 1 && a - b <= 3 }
  isIncreasing || isDecreasing
}

def part1(reports: List[List[Int]]): Int =
  reports.foldLeft(0) { (acc, report) =>
    if (isReportSafe(report)) acc + 1 else acc
  }

def part2(reports: List[List[Int]]): Int =
  reports.foldLeft(0) { (acc, report) =>
    if report.indices
        .map(report.patch(_, Nil, 1))
        .exists(isReportSafe)
    then acc + 1
    else acc
  }

@main
def day2(): Unit =
  val inputPath = "./day2.input"
  val reports = readInput(inputPath)

  println(s"Count: ${part1(reports)}")
  println(s"Count: ${part2(reports)}")
