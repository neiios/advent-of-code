import scala.io.Source
import scala.util.Using

def readInput(inputPath: String) =
  Using.resource(Source.fromFile(inputPath)) { source =>
    val pairs = source
      .getLines()
      .map { line =>
        val Array(num1, num2) = line.split("   ").map(_.toInt)
        (num1, num2)
      }
      .toList

    pairs.unzip
  }

def part1(left: List[Int], right: List[Int]) =
  val sortedLeft = left.sorted
  val sortedRight = right.sorted
  val zipped = sortedLeft zip sortedRight

  val result = zipped map { case (a, b) =>
    (a - b).abs
  }

  result.sum

def part2(left: List[Int], right: List[Int]) =
  left.map { l => l * right.filter(r => r == l).size }.sum

@main
def hello(): Unit =
  val inputPath = "./day1.input"

  val (left, right) = readInput(inputPath)

  println(part1(left, right))
  println(part2(left, right))
