import scala.util.matching.Regex
import scala.io.Source

val regex: Regex = raw"mul\((\d{1,3}),(\d{1,3})\)".r
val input = Source.fromFile("day3.input").mkString

val resultPart1 = regex
  .findAllMatchIn(input)
  .map { m => m.group(1).toInt * m.group(2).toInt }
  .sum

println(resultPart1)

val splitRegex: Regex = raw"((?=do\(\))|(?<=don't\(\)))".r

val resultPart2 = splitRegex
  .split("do()" + input)
  .filter { line => line.startsWith("do()") }
  .flatMap { line =>
    regex
      .findAllMatchIn(line)
      .map { m => m.group(1).toInt * m.group(2).toInt }
  }
  .sum

println(resultPart2)
