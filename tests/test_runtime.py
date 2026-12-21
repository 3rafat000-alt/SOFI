import tempfile,unittest
from pathlib import Path
from sofi.db import Registry
from sofi.routing import classify
from sofi.learning import LearningEngine
class Tests(unittest.TestCase):
 def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.db=Registry(Path(self.tmp.name)/"state.db")
 def tearDown(self):self.tmp.cleanup()
 def test_routing(self):self.assertEqual(classify("أصلح واجهة React"),"frontend");self.assertEqual(classify("اختبار الجودة"),"qa");self.assertEqual(classify("طلب عام"),"architect")
 def test_persistent_task(self):t=self.db.create("اختبار","qa");self.assertEqual(self.db.task(t["id"])["status"],"queued")
 def test_learning_evidence(self):e=LearningEngine(self.db)
 # evidence gate
 def test_proposal(self):self.assertRaises(ValueError,LearningEngine(self.db).propose,"qa","قاعدة",[],.8)
if __name__=="__main__":unittest.main()
