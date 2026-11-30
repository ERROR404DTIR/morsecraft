import subprocess, sys, unittest
class CommandLineTests(unittest.TestCase):
    def test_self_test(self):
        result=subprocess.run([sys.executable,"main.py","--self-test"],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
        self.assertIn("self-test: OK",result.stdout)
if __name__=="__main__": unittest.main()
