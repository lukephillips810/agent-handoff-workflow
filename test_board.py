import copy
import unittest
from check_board import check
BOARD={'lanes':[{'id':'api','owns':['src/api'],'status':'accepted','depends_on':[],'evidence':['synthetic-api-test.txt']},{'id':'ui','owns':['src/ui'],'status':'building','depends_on':['api']}]}
class BoardTests(unittest.TestCase):
 def test_valid(self):self.assertEqual(check(BOARD),[])
 def test_overlap(self):
  b=copy.deepcopy(BOARD);b['lanes'][1]['owns']=['src/api/client'];self.assertTrue(check(b))
 def test_cycle(self):
  b=copy.deepcopy(BOARD);b['lanes'][0]['depends_on']=['ui'];self.assertIn('Dependency cycle',check(b))
 def test_missing_evidence(self):
  b=copy.deepcopy(BOARD);b['lanes'][0]['evidence']=[];self.assertTrue(check(b))
 def test_dependency_gate(self):
  b=copy.deepcopy(BOARD);b['lanes'][0]['status']='review';self.assertTrue(check(b))
 def test_invalid_paths_and_input(self):
  self.assertTrue(check(None))
  for path in ['../private','src/*','/absolute','src//api']:
   b=copy.deepcopy(BOARD);b['lanes'][0]['owns']=[path];self.assertTrue(check(b))
if __name__=='__main__':unittest.main()
