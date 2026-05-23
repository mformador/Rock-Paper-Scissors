from hstest.stage_test import *
from hstest.test_case import TestCase
from typing import List
from hstest.check_result import CheckResult


class RPSTest(StageTest):
    def generate(self) -> List[TestCase]:
        cases = ["rock", "paper", "scissors"]
        return [TestCase(stdin=cases[case],
                         attach=[cases[case], (cases + cases)[case + 1]])
                for case in range(len(cases))]

    def check(self, reply: str, attach) -> CheckResult:
        correct_output = "Sorry, but the computer chose {}".format(attach[1].strip())
        if ''.join(e for e in correct_output.lower() if e.isalnum()) != \
                ''.join(e for e in reply.strip().lower() if e.isalnum()):
            return CheckResult.wrong(f"Your answer on \"{attach[0]}\" was \"{reply.strip()}\". "
                                     f"This is a wrong output. The correct output is \"{correct_output}\"")
        return CheckResult.correct()


if __name__ == '__main__':
    RPSTest().run_tests()
